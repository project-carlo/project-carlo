"""The onboarding factory's dispatcher, end to end with stub workers (docs/factory.md).

Each test builds a git repo with a bare `origin`, so worktrees, commits, pushes and
merges are real. Workers are stubs, GitHub is files (`LocalForge`), and the commands a
gate runs are faked.
"""

from __future__ import annotations

import json
import re
import shutil
import sqlite3
import subprocess
import threading
import time
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from email.message import Message
from pathlib import Path
from typing import Any

import pytest

from pdf_extract.blobstore import BlobStoreError
from pdf_extract.factory import forge as forge_mod
from pdf_extract.factory import git as git_mod
from pdf_extract.factory import playbook, readiness, render, report
from pdf_extract.factory import usage as usage_mod
from pdf_extract.factory.config import Account, Config, FactoryError, JobUsage, load_config
from pdf_extract.factory.dispatcher import Dispatcher
from pdf_extract.factory.engine import unreachable
from pdf_extract.factory.forge import LocalForge
from pdf_extract.factory.handoff import read_handoff
from pdf_extract.factory.ledger import (
    ACTIVE,
    BLOCKED,
    DONE,
    IN_REVIEW,
    MAP,
    MERGED,
    PENDING,
    QUEUED,
    RUNNING,
    SEED,
    WAITING_USAGE,
    Ledger,
)
from pdf_extract.factory.metrics import readings as readings_mod
from pdf_extract.factory.metrics import report as metrics
from pdf_extract.factory.metrics.attempt_meta import account_plan
from pdf_extract.factory.metrics.quota import MISSING, SETTLED, SHARED, Measure
from pdf_extract.factory.spec import in_scope, load_stage
from pdf_extract.factory.usage import (
    RESET_GRACE,
    Poller,
    Standing,
    Usage,
    UsageError,
    choose,
    parse_usage,
    standing,
    standings,
)
from pdf_extract.factory.workers import (
    CRASH,
    OK,
    SANDBOX,
    USAGE,
    StubAction,
    StubWorker,
    WorkerRequest,
    WorkerResult,
)

ROOT = Path(__file__).resolve().parents[1]
D = "testd"

META = """\
---
name: Diocese of Testd
state: DE
status: exploring
---
The test diocese.

## Sources

### Bulletin publishers here

- Parishes Online prints most bulletins.

## Rules settled for this diocese

## Log
"""
ROSTER = {"name": "directory", "title": "Directory", "fetched": "2026-10-01", "entries": [
    {"id": "1", "name": "St. Ann", "city": "Dover"},
    {"id": "2", "name": "St. Bede", "city": "Dover"},
    {"id": "3", "name": "St. Clare", "city": "Lewes"},
]}
BATCHES = {"version": 1, "diocese": D, "first_batch": "b2", "batches": [
    {"id": "b1", "name": "Dover", "why": "one town", "entries": ["directory:1", "directory:2"]},
    {"id": "b2", "name": "Lewes", "why": "typical", "entries": ["directory:3"]},
], "excluded": []}


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True,
                          text=True).stdout


def survey_files() -> dict[str, str]:
    return {
        "data/dioceses/{diocese}/diocese.md": META,
        "data/dioceses/{diocese}/rosters/directory.json": json.dumps(ROSTER),
        "data/dioceses/{diocese}/batches.json": json.dumps(BATCHES),
    }


def parish_record() -> str:
    """A parish record as the map Run writes it: no `roster`, which its churches carry."""
    return "---\nname: Parish\nbulletin_provider: parishes_online\nprovider_id: x\n---\nNotes.\n"


def church_record(parish: str, *roster: str, kind: str = "church") -> str:
    """A church (or an `excluded` or `open` record) of `parish`, with its roster refs."""
    refs = ", ".join(f"'{r}'" for r in roster)
    return f"---\nparish: {parish}\nname: Church\nroster: [{refs}]\n---\nNotes ({kind}).\n"


def seed_file(parish: str, status: str = "needs_review") -> str:
    entry = {"church": "c", "day": "sunday", "start": "09:00"}
    return json.dumps({"parish_slug": parish, "status": status, "slots": [{
        "id": "s1", "status": "needs_human", "question": "Is the 9:00 Mass weekly?",
        "options": [{"label": "Include", "entry": entry, "leaning": True},
                    {"label": "Leave out", "entry": None, "leaning": False}]}]})


def done(summary: str = "ok", **extra: Any) -> dict[str, Any]:
    return {"status": "done", "summary": summary, **extra}


class Env:
    def __init__(self, tmp: Path) -> None:
        self.tmp = tmp
        self.remote = tmp / "remote.git"
        self.repo = tmp / "repo"
        self.forge = LocalForge(tmp / "forge")
        self.ledger = Ledger(tmp / "ledger.db")
        self.config = Config(worktrees_dir=tmp / "wt", setup=[], owner="owner")
        self.now = datetime(2026, 11, 2, 12, tzinfo=UTC)
        self.commands_run: list[str] = []
        self.failing: dict[str, int] = {}  # command substring -> failures left
        self.command_secrets: dict[str, dict[str, str]] = {}

    def clock(self) -> datetime:
        return self.now

    def commands(self, command: str, cwd: Path,
                 secrets: dict[str, str] | None = None) -> tuple[bool, str]:
        self.commands_run.append(command)
        self.command_secrets[command] = secrets or {}
        for needle, left in list(self.failing.items()):
            if needle in command and left > 0:
                self.failing[needle] = left - 1
                return False, f"{needle} failed on purpose"
        if command.startswith("pnpm seed approve"):
            parts = command.split()
            parish, reviewer = parts[3], parts[parts.index("--reviewer") + 1]
            path = cwd / "data" / "seeds" / f"{parish}.json"
            seed = json.loads(path.read_text())
            if seed["status"] == "approved":  # as `seed approve` refuses
                return False, f"Already approved by {seed['reviewer']}"
            seed |= {"status": "approved", "reviewer": reviewer}
            path.write_text(json.dumps(seed))
        if "diocese coverage" in command:
            return True, json.dumps({"diocese": D, "rosters": [
                {"roster": "directory", "title": "Directory", "accounted_for": "3/3 (100%)",
                 "modelled": "3/3"}]})
        return True, "ok"

    def dispatcher(self, script: Callable[[WorkerRequest, int], StubAction], **kw: Any):
        self.worker = StubWorker(script)
        return Dispatcher(self.ledger, self.config, repo=self.repo, worker=self.worker,
                          forge=self.forge, clock=self.clock, commands=self.commands,
                          db_path=self.tmp / "parish_events.db", runs_dir=self.tmp / "runs",
                          queue_path=self.repo / "factory" / "queue.json", **kw)

    def answer(self, number: int, body: str | None, author: str = "owner") -> None:
        path = self.forge.folder / "issues" / f"{number}.json"
        data = json.loads(path.read_text())
        data["state"] = "CLOSED"
        if body is not None:
            data["comments"].append({"author": author, "body": body})
        path.write_text(json.dumps(data))

    def commit_main(self, files: dict[str, str], message: str) -> None:
        for rel, content in files.items():
            path = self.repo / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", message)
        git(self.repo, "push", "-q", "origin", "main")


@pytest.fixture
def env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Env:
    e = Env(tmp_path)
    git(tmp_path, "init", "-q", "--bare", "-b", "main", str(e.remote))
    e.repo.mkdir()
    git(e.repo, "init", "-q", "-b", "main")
    git(e.repo, "config", "user.email", "factory@example.com")
    git(e.repo, "config", "user.name", "Factory")
    shutil.copytree(ROOT / "factory", e.repo / "factory")
    for rel in _read_files():  # what the stage specs' `reads:` name
        (e.repo / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, e.repo / rel)
    (e.repo / "factory" / "queue.json").write_text(json.dumps([{"diocese": D, "notes": "Test"}]))
    (e.repo / ".gitignore").write_text("scratch/\ndata/factory/\n")
    (e.repo / "data").mkdir(exist_ok=True)
    (e.repo / "data" / "parishes.csv").write_text("slug\n")
    git(e.repo, "add", "-A")
    git(e.repo, "commit", "-qm", "init")
    git(e.repo, "remote", "add", "origin", str(e.remote))
    git(e.repo, "push", "-q", "-u", "origin", "main")
    for wt in (e.tmp / "wt",):
        wt.mkdir()
    monkeypatch.setenv("GIT_AUTHOR_NAME", "Factory")
    monkeypatch.setenv("GIT_AUTHOR_EMAIL", "factory@example.com")
    monkeypatch.setenv("GIT_COMMITTER_NAME", "Factory")
    monkeypatch.setenv("GIT_COMMITTER_EMAIL", "factory@example.com")
    monkeypatch.chdir(e.repo)
    return e


def _read_files() -> set[str]:
    from pdf_extract.factory.spec import STAGES, load_stage

    return {entry.partition("#")[0] for stage in STAGES
            for entry in load_stage(stage, ROOT).reads}


def drive(d: Dispatcher, limit: int = 60) -> list[str]:
    """Tick until the dispatcher has nothing to do; the outcomes, in order."""
    seen = []
    for _ in range(limit):
        outcome = d.tick()
        seen.append(f"{outcome.action}: {outcome.detail}")
        if outcome.action in ("idle", "waiting", "paused"):
            return seen
    raise AssertionError("the dispatcher never went idle:\n" + "\n".join(seen[-10:]))


def map_script(**overrides: Callable[[WorkerRequest, int], StubAction]):
    """A map Run where every stage succeeds; `overrides` replace a stage's behaviour."""
    def script(req: WorkerRequest, attempt: int) -> StubAction:
        if req.stage in overrides:
            return overrides[req.stage](req, attempt)
        if req.stage == "survey":
            return StubAction(files=survey_files(), handoff=done("surveyed"))
        if req.stage == "survey-review":
            return StubAction(handoff=done(verdict="approve",
                                           rules=["Campus Masses are left out."]))
        if req.stage == "map":
            return StubAction(
                files={"data/dioceses/{diocese}/parishes/p-{job}.md": parish_record()},
                handoff=done(lessons=[f"Lesson from {req.job_name}"],
                             leads=[{"touches": "b1", "note": "St. Ann may share St. Bede's"}]))
        return StubAction(handoff=done())
    return script


def map_run(env: Env) -> Any:
    return next(r for r in env.ledger.runs() if r["kind"] == MAP)


# ── A map Run end to end ─────────────────────────────────────────────────────
def test_map_run_end_to_end(env: Env) -> None:
    d = env.dispatcher(map_script())
    drive(d)
    run = map_run(env)
    assert run["status"] == IN_REVIEW
    stages = [j["stage"] for j in env.ledger.jobs(run["id"])]
    # Under the threshold, the lessons still get a last integrate before reconcile.
    assert stages == ["survey", "survey-review", "map", "map", "integrate", "reconcile",
                      "promote", "pr"]
    # first_batch first, then the file's order.
    maps = [json.loads(j["input"])["batch"] for j in env.ledger.jobs(run["id"], "map")]
    assert maps == ["b2", "b1"]
    # Every job committed and pushed with its trailer.
    log = git(env.remote, "log", run["branch"], "--format=%B")
    assert f"Factory-Job: {run['id']}/001-survey" in log
    assert f"Factory-Job: {run['id']}/003-map" in log
    meta = Path(run["worktree"]) / "data" / "dioceses" / D / "diocese.md"
    rules = playbook.bullets(meta, playbook.RULES)
    assert rules and rules[0].startswith("Campus Masses are left out.")
    assert playbook.bullets(meta, playbook.NEW_LESSONS) == [
        "Lesson from 003-map", "Lesson from 004-map"]
    # The first batch's lead about b1 reached b1's job input.
    b1 = env.ledger.jobs(run["id"], "map")[1]
    assert "St. Ann may share" in env.ledger.all(
        "SELECT prompt FROM attempt WHERE job_id = ?", b1["id"])[0]["prompt"]
    assert any("diocese promote testd" in c for c in env.commands_run)
    pr = next((env.forge.folder / "prs").glob("*.md")).read_text()
    assert "Directory: 3/3 (100%) accounted for" in pr
    assert "## Playbook" in pr and "2 new lessons not folded in" in pr  # the stub kept them
    assert run["pr_url"] and run["head_sha"] == git(Path(run["worktree"]), "rev-parse",
                                                    "HEAD").strip()


def _lead_owners(env: Env) -> dict[str, int | None]:
    return {r["note"]: r["used_by"] for r in env.ledger.all("SELECT * FROM lead ORDER BY id")}


def test_a_fresh_attempt_gets_the_leads_its_first_attempt_claimed_and_newer_ones(
        env: Env) -> None:
    base = map_script()
    seen: list[str] = []

    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        if req.job_name != "004-map":
            return base(req, attempt)
        seen.append(req.prompt)
        if attempt == 1:
            # Claimed when the first attempt started, so b1's lead is this job's now.
            assert set(_lead_owners(env).values()) == {req.job_id}
            return StubAction(outcome=CRASH)
        if attempt == 2:  # a resume that can't start: the next attempt is a fresh worker
            env.ledger.run_sql("INSERT INTO lead (run_id, touches, note) VALUES (?,?,?)",
                               req.run_id, "directory:2", "St. Bede moved its site")
            return StubAction(outcome=CRASH)
        return StubAction(handoff=done())

    d = env.dispatcher(map_script(map=mapping))
    drive(d)
    b1 = env.ledger.jobs(map_run(env)["id"], "map")[1]
    kinds = [a["kind"] for a in env.ledger.all(
        "SELECT kind FROM attempt WHERE job_id = ? ORDER BY n", b1["id"])]
    assert kinds == ["start", "resume", "fresh"]
    assert "St. Ann may share" in seen[0] and "St. Bede moved" not in seen[0]
    assert "St. Ann may share" in seen[2] and "St. Bede moved" in seen[2]
    assert _lead_owners(env) == {"St. Ann may share St. Bede's": b1["id"],
                                 "St. Bede moved its site": b1["id"]}


def test_a_job_that_fails_before_its_first_attempt_claims_no_leads(
        env: Env, monkeypatch: pytest.MonkeyPatch) -> None:
    d = env.dispatcher(map_script())
    for _ in range(20):  # until the first map job is done; b1's job is next
        d.tick()
        if env.ledger.one("SELECT 1 FROM job WHERE stage = 'map' AND status = ?", DONE):
            break
    real, armed = git_mod.head, [True]

    def head(cwd: Path) -> str:  # git fails once, between the input and the attempt
        if armed:
            armed.clear()
            raise FactoryError("git rev-parse HEAD: failed on purpose")
        return real(cwd)

    monkeypatch.setattr(git_mod, "head", head)
    assert d.tick().action == "waiting"
    b1 = env.ledger.jobs(map_run(env)["id"], "map")[1]
    assert not env.ledger.all("SELECT * FROM attempt WHERE job_id = ?", b1["id"])
    assert _lead_owners(env) == {"St. Ann may share St. Bede's": None}
    env.now += timedelta(hours=1)
    drive(d)
    first = env.ledger.one("SELECT * FROM lead ORDER BY id LIMIT 1")
    assert (first["job_id"], first["used_by"]) == (env.ledger.jobs(
        map_run(env)["id"], "map")[0]["id"], b1["id"])


def _dump(ledger: Ledger) -> list[str]:
    return list(ledger.conn.iterdump())


def test_prompt_previews_the_next_job_without_changing_the_ledger(env: Env) -> None:
    env.commit_main({".claude/skills/explore-diocese/SKILL.md": "# Explore\n\nThe method.\n"},
                    "a skill")
    d = env.dispatcher(map_script())
    for _ in range(20):  # until the first map job is done: b1's job is next, not yet added
        d.tick()
        if env.ledger.one("SELECT 1 FROM job WHERE stage = 'map' AND status = ?", DONE):
            break
    run = map_run(env)
    before = _dump(env.ledger)
    ro = Ledger(env.ledger.path, read_only=True)
    with pytest.raises(sqlite3.OperationalError):
        ro.set("paused", {"reason": "a preview mustn't write"})
    preview = report.preview(ro, "map", None, repo=env.repo, lessons_before_integrate=8,
                             seed_review_questions=20)
    assert (preview["job"], preview["kind"], preview["existing"]) == ("004-map", "start", False)
    assert preview["input"] == {"batch": "b1"}
    assert "St. Ann may share" in preview["first_message"]  # shown, but not claimed
    assert preview["system_prompt"].startswith(
        (Path(run["worktree"]) / "factory" / "prompts" / "map.md").read_text().strip()[:200])
    parts = {(p["part"], p["source"]): p for p in preview["parts"]}
    assert not parts[("system prompt", "factory/prompts/map.md")]["missing"]
    assert parts[("skill", ".claude/skills/explore-diocese/SKILL.md")]["tokens"] > 0
    assert parts[("skill", ".claude/skills/parish-site-access/SKILL.md")]["missing"]
    assert preview["tokens"] == sum(p["tokens"] for p in preview["parts"])
    assert "## First message" in report.text_preview(preview)
    # Even integrate due first, the map preview shows the next batch.
    assert report.preview(ro, "map", run["id"], repo=env.repo,
                          lessons_before_integrate=0,
                          seed_review_questions=20)["input"] == {"batch": "b1"}
    assert _dump(env.ledger) == before

    drive(d)
    b1 = env.ledger.jobs(run["id"], "map")[1]
    first = env.ledger.one("SELECT prompt FROM attempt WHERE job_id = ? AND n = 1", b1["id"])
    assert first["prompt"] == preview["first_message"]  # what the job then got


def test_inspect_prompt_sizes_what_an_attempt_was_given(env: Env) -> None:
    d = env.dispatcher(map_script())
    drive(d)
    run = map_run(env)
    job = env.ledger.jobs(run["id"], "map")[0]
    worktree = Path(run["worktree"])

    def text_at(sha: str, path: str) -> str | None:
        try:
            return git(worktree, "show", f"{sha}:{path}")
        except subprocess.CalledProcessError:
            return None

    r = report.attempt_prompt(env.ledger, job, 1, text_at)
    first = env.ledger.one("SELECT * FROM attempt WHERE job_id = ? AND n = 1", job["id"])
    assert (r["kind"], r["commit"], r["prompt"]) == ("start", first["commit_sha"],
                                                     first["prompt"])
    assert [(p["part"], p["source"]) for p in r["parts"]] == [
        ("system prompt", "factory/prompts/map.md"), ("first message", None),
        ("skill", ".claude/skills/explore-diocese/SKILL.md"),
        ("skill", ".claude/skills/parish-site-access/SKILL.md"),
        *[("read", e) for e in load_stage("map", ROOT).reads]]
    assert not any(p["missing"] for p in r["parts"] if p["part"] == "read")
    assert r["parts"][1]["chars"] == len(first["prompt"])
    text = report.text_attempt_prompt(r)
    assert "first message" in text and text.endswith(first["prompt"])
    assert report.attempt_prompt(env.ledger, job, 9, text_at)["prompt"] is None


def test_integrate_runs_when_new_lessons_pass_the_threshold(env: Env) -> None:
    env.config.lessons_before_integrate = 1

    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        return StubAction(handoff=done(lessons=[f"{req.job_name} one", f"{req.job_name} two"]))

    def integrating(req: WorkerRequest, attempt: int) -> StubAction:
        meta = req.worktree / "data" / "dioceses" / D / "diocese.md"
        text = meta.read_text()
        kept = "\n".join(line for line in text.splitlines() if not line.startswith("- 0"))
        return StubAction(files={"data/dioceses/{diocese}/diocese.md": kept + "\n"},
                          handoff=done())

    d = env.dispatcher(map_script(map=mapping, integrate=integrating))
    drive(d)
    stages = [j["stage"] for j in env.ledger.jobs(map_run(env)["id"])]
    assert stages == ["survey", "survey-review", "map", "integrate", "map", "integrate",
                      "reconcile", "promote", "pr"]


def test_no_last_integrate_without_new_lessons(env: Env) -> None:
    quiet = map_script()

    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        action = quiet(req, attempt)
        action.handoff["lessons"] = []
        return action

    drive(env.dispatcher(map_script(map=mapping)))
    assert [j["stage"] for j in env.ledger.jobs(map_run(env)["id"])] == [
        "survey", "survey-review", "map", "map", "reconcile", "promote", "pr"]


def test_integrate_lists_every_rule_it_reworded(env: Env) -> None:
    def integrating(req: WorkerRequest, attempt: int) -> StubAction:
        # As the job started: a send-back finds its first attempt's edits on disk.
        text = git(req.worktree, "show", f"HEAD:data/dioceses/{D}/diocese.md")
        rule = playbook.items(playbook.section_of(text, playbook.RULES))[0]
        reworded = rule.replace("left out.", "left out, wherever they are held.")
        text = text.replace(rule, reworded)
        text = "\n".join(line for line in text.splitlines() if not line.startswith("- Lesson"))
        # The first attempt doesn't list the change; the second does.
        changed = [{"was": [rule], "now": reworded}] if attempt > 1 else []
        return StubAction(files={"data/dioceses/{diocese}/diocese.md": text + "\n"},
                          handoff=done("15 lessons", rules_changed=changed))

    drive(env.dispatcher(map_script(integrate=integrating)))
    run = map_run(env)
    job = env.ledger.jobs(run["id"], "integrate")[0]
    assert job["status"] == "done" and job["send_backs"] == 1
    sent = env.ledger.one("SELECT prompt FROM attempt WHERE job_id = ? AND n = 2", job["id"])
    assert "rules_changed: this rule is gone from *Rules settled*" in sent["prompt"]
    sizes = env.ledger.action_result(job["id"], "playbook")
    assert (sizes["before"]["lessons"], sizes["after"]["lessons"]) == (2, 0)
    assert sizes["after"]["rules"] > sizes["before"]["rules"]
    pr = next((env.forge.folder / "prs").glob("*.md")).read_text()
    assert f"- `{job['name']}`, 2 lessons: publishers" in pr
    assert "### Rules integrate merged or reworded" in pr
    assert f"- **Now** (`{job['name']}`): Campus Masses are left out, wherever they are held." in pr
    assert "  - was: Campus Masses are left out. (accepted by survey-review" in pr


def test_integrate_quotes_rules_as_they_stood(env: Env) -> None:
    def integrating(req: WorkerRequest, attempt: int) -> StubAction:
        changed = [{"was": ["A rule nobody wrote"], "now": "Nor this one"}]
        return StubAction(handoff=done(rules_changed=changed if attempt == 1 else []))

    drive(env.dispatcher(map_script(integrate=integrating)))
    job = env.ledger.jobs(map_run(env)["id"], "integrate")[0]
    sent = env.ledger.one("SELECT prompt FROM attempt WHERE job_id = ? AND n = 2", job["id"])
    assert "this matches none: A rule nobody wrote" in sent["prompt"]
    assert "this `now` isn't a rule in *Rules settled*" in sent["prompt"]


def test_playbook_items_are_whole_bullets() -> None:
    body = ("Decisions that apply to more than one record.\n\n"
            "- **One** rule,\n  wrapped. (survey-review)\n"
            "- Two, with a lazy\ncontinuation.\n\n"
            "  And a second paragraph.\n"
            "- Three\n  - a sub-bullet\n\n"
            "A closing paragraph.\n")
    assert playbook.items(body) == ["**One** rule, wrapped. (survey-review)",
                                    "Two, with a lazy continuation. And a second paragraph.",
                                    "Three - a sub-bullet"]
    assert playbook.rule_key("**One** rule,\n wrapped.") == "One rule, wrapped."
    text = "# D\n\n### Bulletin publishers here\n\n- é\n\n## New lessons\n\n- a\n- b\n"
    assert playbook.sizes(text) == {"publishers": 4, "rules": 0, "lessons": 2}


# ── Send-backs, scope, retries ───────────────────────────────────────────────
def test_a_failing_gate_sends_the_job_back_to_its_session(env: Env) -> None:
    env.failing["diocese validate"] = 1  # the survey's validate passes the second time
    d = env.dispatcher(map_script())
    drive(d)
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    assert survey["send_backs"] == 1
    attempts = env.ledger.all("SELECT * FROM attempt WHERE job_id = ? ORDER BY n", survey["id"])
    assert [a["kind"] for a in attempts] == ["start", "send_back"]
    assert "failed on purpose" in attempts[1]["prompt"]
    resumed = [r for r in env.worker.calls if r.job_id == survey["id"]][1]
    assert resumed.session_id == f"stub-{survey['id']}"


def test_out_of_scope_changes_are_reverted_and_sent_back(env: Env) -> None:
    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        files = {"data/dioceses/{diocese}/parishes/p.md": parish_record()}
        if attempt == 1:
            files["data/parishes.csv"] = "slug\nsneaky\n"
        return StubAction(files=files, handoff=done())

    d = env.dispatcher(map_script(map=mapping))
    drive(d)
    run = map_run(env)
    first = env.ledger.jobs(run["id"], "map")[0]
    assert first["send_backs"] == 1
    gate = env.ledger.one("SELECT * FROM gate WHERE job_id = ? AND name = 'diff-scope' "
                          "ORDER BY id LIMIT 1", first["id"])
    assert not gate["passed"] and "data/parishes.csv" in gate["output"]
    assert (Path(run["worktree"]) / "data" / "parishes.csv").read_text() == "slug\n"


def test_changes_a_sandbox_refused_are_recorded_and_sent_back(env: Env) -> None:
    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        refused = ["data/parishes.csv (outside your write boundaries)"] if attempt == 1 else []
        return StubAction(files={"data/dioceses/{diocese}/parishes/p.md": parish_record()},
                          handoff=done(), refused=refused)

    d = env.dispatcher(map_script(map=mapping))
    drive(d)
    first = env.ledger.jobs(map_run(env)["id"], "map")[0]
    assert first["send_backs"] == 1
    attempt = env.ledger.one("SELECT * FROM attempt WHERE job_id = ? ORDER BY n LIMIT 1",
                             first["id"])
    assert json.loads(attempt["refused"]) == ["data/parishes.csv (outside your write boundaries)"]
    gate = env.ledger.one("SELECT * FROM gate WHERE job_id = ? AND name = 'diff-scope' "
                          "ORDER BY id LIMIT 1", first["id"])
    assert not gate["passed"] and "data/parishes.csv" in gate["output"]
    prompt = env.ledger.one("SELECT prompt FROM attempt WHERE job_id = ? AND n = 2",
                            first["id"])["prompt"]
    assert "were not kept" in prompt


def test_past_its_send_backs_a_job_blocks_the_run(env: Env) -> None:
    env.failing["diocese batches validate"] = 99
    d = env.dispatcher(map_script())
    out = drive(d)
    run = map_run(env)
    assert run["status"] == BLOCKED
    assert out[-1].startswith("idle")
    flag = env.ledger.flags(run["id"])[0]
    assert flag["scope"] == "run" and flag["issue_number"] == 1
    issue = json.loads((env.forge.folder / "issues" / "1.json").read_text())
    assert "factory" in issue["labels"] and f"run:{D}" in issue["labels"]
    assert "stage:survey" in issue["labels"]


def test_a_missing_handoff_is_sent_back(env: Env) -> None:
    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        return StubAction(files=survey_files(), handoff=None if attempt == 1 else done())

    d = env.dispatcher(map_script(survey=surveying))
    drive(d)
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    assert survey["send_backs"] == 1 and survey["status"] == DONE


def test_partial_is_continued_once(env: Env) -> None:
    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        status = "partial" if attempt == 1 else "done"
        return StubAction(files=survey_files(), handoff={"status": status, "summary": "s"})

    d = env.dispatcher(map_script(survey=surveying))
    drive(d)
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    kinds = [a["kind"] for a in env.ledger.all(
        "SELECT kind FROM attempt WHERE job_id = ? ORDER BY n", survey["id"])]
    assert kinds == ["start", "continue"] and survey["continues"] == 1


def test_the_number_of_continues_is_a_setting(env: Env) -> None:
    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        status = "partial" if attempt < 3 else "done"
        return StubAction(files=survey_files(), handoff={"status": status, "summary": "s"})

    env.config.max_continues = 2
    d = env.dispatcher(map_script(survey=surveying))
    drive(d)
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    assert survey["continues"] == 2 and survey["status"] == DONE


def test_a_crash_resumes_the_session_and_a_restart_resumes_a_running_job(env: Env) -> None:
    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt == 1:
            return StubAction(outcome="crash")
        return StubAction(files=survey_files(), handoff=done())

    d = env.dispatcher(map_script(survey=surveying))
    d.tick()
    d.tick()
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    assert [a["kind"] for a in env.ledger.all(
        "SELECT kind FROM attempt WHERE job_id = ?", survey["id"])] == ["start", "resume"]
    # A dispatcher killed mid-job leaves it `running`; the next one resumes it.
    review = env.ledger.add_job(survey["run_id"], "survey-review", {"survey_job": survey["id"]})
    env.ledger.set_job(review, status=RUNNING, session_id="lost-session")
    d2 = env.dispatcher(map_script())
    d2.attempts.recover()
    drive(d2)
    assert env.ledger.job(review)["status"] == DONE
    assert env.worker.calls[0].session_id == "lost-session"


def test_usage_limit_waits_then_resumes_the_same_session(env: Env) -> None:
    resets = env.now + timedelta(hours=1)

    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt == 1:
            return StubAction(outcome=USAGE, resets_at=resets)
        return StubAction(files=survey_files(), handoff=done())

    d = env.dispatcher(map_script(survey=surveying))
    out = drive(d)
    assert out[-1].startswith("waiting")
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    assert survey["status"] == WAITING_USAGE
    assert d.tick().action == "waiting"
    env.now = resets + timedelta(minutes=1)
    drive(d)
    assert env.ledger.job(survey["id"])["status"] == DONE
    assert env.worker.calls[1].session_id == f"stub-{survey['id']}"


def test_a_resumed_attempt_counts_only_its_own_cost_and_tokens(env: Env) -> None:
    """A resumed session's ResultMessage reports the whole session (newark 023-map's 4-turn
    send-back recorded $2.00 and 32,681 output tokens; its own were $0.14 and 1,981)."""
    def line(mid: str, out: int) -> str:
        return json.dumps({"type": "assistant", "timestamp": env.now.isoformat(),
                           "message": {"id": mid, "model": "claude-opus-5-5",
                                       "usage": {"input_tokens": 1, "output_tokens": out}}})

    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        env.now += timedelta(minutes=1)
        if attempt == 1:
            return StubAction(outcome=USAGE, resets_at=env.now, cost_usd=1.5,
                              usage={"output_tokens": 300}, transcript=[line("m1", 300)])
        return StubAction(files=survey_files(), handoff=done(), cost_usd=1.75,
                          usage={"output_tokens": 320}, transcript=[line("m2", 20)])

    d = env.dispatcher(map_script(survey=surveying))
    drive(d)
    env.now += timedelta(minutes=5)
    drive(d)
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    assert survey["status"] == DONE
    costs = [a["cost_usd"] for a in env.ledger.all(
        "SELECT cost_usd FROM attempt WHERE job_id = ? ORDER BY n", survey["id"])]
    assert costs == pytest.approx([1.5, 0.25])
    assert env.ledger.job(survey["id"])["cost_usd"] == pytest.approx(1.75)
    ids = [a["id"] for a in env.ledger.all(
        "SELECT id FROM attempt WHERE job_id = ? ORDER BY n", survey["id"])]
    first, second = (metrics.attempt_meta(env.ledger, i) for i in ids)
    assert (first["source"], first["output_tokens"]) == ("live", 300)
    assert (second["source"], second["output_tokens"]) == ("transcript", 20)
    assert second["resumed_from"] == ids[0]


def test_survey_review_send_back_resumes_the_survey(env: Env) -> None:
    def reviewing(req: WorkerRequest, attempt: int) -> StubAction:
        if req.job_name == "002-survey-review":
            return StubAction(handoff=done(verdict="send_back", problems=["Split b1"]))
        return StubAction(handoff=done(verdict="approve"))

    d = env.dispatcher(map_script(**{"survey-review": reviewing}))
    drive(d)
    run = map_run(env)
    stages = [j["stage"] for j in env.ledger.jobs(run["id"])][:3]
    assert stages == ["survey", "survey-review", "survey-review"]
    survey = env.ledger.jobs(run["id"], "survey")[0]
    assert survey["send_backs"] == 1
    prompts = [a["prompt"] for a in env.ledger.all(
        "SELECT prompt FROM attempt WHERE job_id = ? ORDER BY n", survey["id"])]
    assert "Split b1" in prompts[1]
    second_review = env.ledger.jobs(run["id"], "survey-review")[1]
    first_prompt = env.ledger.one("SELECT prompt FROM attempt WHERE job_id = ?",
                                  second_review["id"])["prompt"]
    assert "Split b1" in first_prompt  # the re-review sees what the first one asked for


# ── Flags, issues and answers ────────────────────────────────────────────────
def parking_map(req: WorkerRequest, attempt: int) -> StubAction:
    data = req.values
    if req.job_name == "003-map":
        return StubAction(handoff=done(flags=[{
            "severity": "blocking", "scope": "parish", "subject": "directory:3",
            "question": "Is St. Clare closed?", "evidence": ["https://x 2026-10-01"],
            "suggestion": "Exclude it as closed."}]))
    return StubAction(handoff=done(summary=f"mapped {data['job']}"))


def test_a_parked_parish_is_resumed_with_the_owners_answer(env: Env) -> None:
    d = env.dispatcher(map_script(map=parking_map))
    drive(d)
    run = map_run(env)
    assert run["status"] == IN_REVIEW  # the rest of the Run carried on
    flag = env.ledger.flags(run["id"])[0]
    assert flag["status"] == "open" and flag["issue_number"] == 1
    assert "Parked parishes" in next((env.forge.folder / "prs").glob("*.md")).read_text()


def test_answers_while_the_run_is_active_requeue_the_job(env: Env) -> None:
    d = env.dispatcher(map_script(map=parking_map))
    for _ in range(4):  # survey, survey-review, map b2 (parks directory:3), map b1
        d.tick()
    run = map_run(env)
    env.answer(1, None)  # closed with no answer: reopened, nothing changes
    d.answers.poll_issues()
    issue = env.forge.issue(1)
    assert issue.state == "OPEN" and "without an answer" in issue.comments[-1].body
    env.answer(1, "/accept")
    d.answers.poll_issues()
    requeued = env.ledger.jobs(run["id"], "map")[-1]
    data = json.loads(requeued["input"])
    assert data["answer"] == "Exclude it as closed." and data["entries"] == ["directory:3"]
    drive(d)
    attempt = env.ledger.one("SELECT * FROM attempt WHERE job_id = ?", requeued["id"])
    assert attempt["kind"] == "answer" and "Exclude it as closed." in attempt["prompt"]
    first = env.ledger.jobs(run["id"], "map")[0]
    call = next(c for c in env.worker.calls if c.job_id == requeued["id"])
    assert call.session_id == f"stub-{first['id']}"  # it resumed the parking job's session
    # It ran before reconcile.
    stages = [j["stage"] for j in env.ledger.jobs(run["id"])]
    assert stages.index("reconcile") > stages.index("map", 4)


def test_an_answered_parish_merges_main_mid_stage(env: Env) -> None:
    # The owner's answer may rest on a fix just merged, so the requeued job merges main
    # though the job before it was of the same stage.
    seen: dict[int, bool] = {}

    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        seen[req.job_id] = (req.worktree / "docs" / "fix.md").exists()
        return parking_map(req, attempt)

    d = env.dispatcher(map_script(map=mapping))
    for _ in range(4):  # survey, survey-review, map b2 (parks directory:3), map b1
        d.tick()
    run = map_run(env)
    env.commit_main({"docs/fix.md": "the fix\n"}, "the fix the answer rests on")
    env.answer(1, "/accept")
    d.answers.poll_issues()
    requeued = env.ledger.jobs(run["id"], "map")[-1]
    d.tick()
    assert seen[requeued["id"]]


def test_only_the_owners_comments_answer(env: Env) -> None:
    issue = forge_mod.Issue(1, "CLOSED", [
        forge_mod.Comment("owner", "Keep it open"),
        forge_mod.Comment("owner", f"{forge_mod.MARKER}\nreopened"),
        forge_mod.Comment("someone", "Exclude it"),
    ])
    assert forge_mod.answer(issue, "owner", "sugg") == "Keep it open"
    issue.comments.append(forge_mod.Comment("Owner", "/accept and date it 2024"))
    assert forge_mod.answer(issue, "owner", "sugg") == "sugg\n\nand date it 2024"
    assert forge_mod.answer(forge_mod.Issue(2, "CLOSED"), "owner", "s") is None


def test_answers_after_the_pr_opened_go_to_a_follow_up_run(env: Env) -> None:
    d = env.dispatcher(map_script(map=parking_map))
    drive(d)
    run = map_run(env)
    env.answer(1, "It is open; map it.")
    d.answers.poll_issues()
    follow = next(r for r in env.ledger.runs() if r["follow_up_of"] == run["id"])
    assert follow["status"] == PENDING and follow["id"] == f"{D}-map-2"
    assert drive(d)[-1].startswith("idle")  # waits for the first PR to merge
    git(Path(run["worktree"]), "push", "-q", "origin", "HEAD:main")
    git(env.repo, "fetch", "-q", "origin")
    d.housekeeping.check_merged()
    assert env.ledger.run(run["id"])["status"] == MERGED
    # Its worktree and local branch are gone; its scratch was kept for foreman reviews.
    assert not Path(run["worktree"]).exists()
    assert not git(env.repo, "branch", "--list", run["branch"]).strip()
    assert (env.tmp / "runs" / run["id"] / "scratch" / "001-survey" / "handoff.json").exists()
    drive(d)
    follow = env.ledger.run(follow["id"])
    assert [j["stage"] for j in env.ledger.jobs(follow["id"])] == ["map", "promote", "pr"]
    assert follow["status"] == IN_REVIEW
    first = env.ledger.one("SELECT * FROM attempt a JOIN job j ON j.id = a.job_id "
                           "WHERE j.run_id = ?", follow["id"])
    # Another worktree can't resume the old session: a fresh worker gets the answer.
    assert first["kind"] == "start" and "It is open; map it." in first["prompt"]


def test_a_pr_body_past_githubs_limit_continues_in_comments() -> None:
    decisions = [f"- `parish-{i}` s{i}: a question? Chose: yes. " + "why " * 40
                 for i in range(300)]
    body = "\n".join(["Opened by the factory.", "", "## Decisions", "", "### By judgment", "",
                      *decisions, "", "## Parked parishes", "", "- none"])
    parts = forge_mod.split_body(body, limit=5_000)
    assert len(parts) > 2 and all(len(p) <= 5_200 for p in parts)
    assert "continued in" in parts[0]
    assert parts[1].startswith("<!-- factory part 1 -->")
    assert "### By judgment (continued)" in parts[1]
    joined = "\n".join(parts)
    assert all(line in joined for line in body.split("\n"))
    assert forge_mod.split_body("short") == ["short"]


def test_gh_forge_posts_only_the_parts_a_retry_is_missing(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    calls: list[tuple[str, ...]] = []
    comments: list[str] = []
    prs: list[str] = []

    def gh(*args: str, cwd: Path | None = None, input: str | None = None) -> str:
        calls.append(args)
        if args[:2] == ("pr", "list"):
            return json.dumps([{"url": u} for u in prs])
        if args[:2] == ("pr", "create"):
            assert input is not None and len(input) <= forge_mod.PART_LIMIT + 200
            prs.append("https://github.com/o/r/pull/1")
            return prs[0] + "\n"
        if args[:2] == ("pr", "view"):
            return "\n".join(comments)
        if args[:2] == ("pr", "comment"):
            assert input is not None
            if len(comments) == 1 and not calls_failed:
                calls_failed.append(True)
                raise FactoryError("gh pr comment: network down")
            comments.append(input)
            return ""
        raise AssertionError(args)

    calls_failed: list[bool] = []
    monkeypatch.setattr(forge_mod, "_gh", gh)
    body = "## Decisions\n\n" + "\n".join("- " + "x" * 1_000 for _ in range(150))
    gh_forge = forge_mod.GhForge(tmp_path)
    with pytest.raises(FactoryError):
        gh_forge.open_pr(tmp_path, "factory/r", "main", "title", body)
    assert len(comments) == 1
    url = gh_forge.open_pr(tmp_path, "factory/r", "main", "title", body)
    assert url == "https://github.com/o/r/pull/1"
    assert sum(1 for c in calls if c[:2] == ("pr", "create")) == 1
    assert len(comments) == len(forge_mod.split_body(body)) - 1 == 2
    assert [c.split("\n")[0] for c in comments] == ["<!-- factory part 1 -->",
                                                    "<!-- factory part 2 -->"]


def test_a_squash_merged_pr_counts_as_merged(env: Env) -> None:
    d = env.dispatcher(map_script())
    drive(d)
    run = map_run(env)
    d.housekeeping.check_merged()
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW
    env.forge.merge_pr(run["pr_url"])  # squashed: the Run's commits aren't in main
    d.housekeeping.check_merged()
    assert env.ledger.run(run["id"])["status"] == MERGED


def test_github_failing_partway_waits_and_tries_again(env: Env) -> None:
    open_pr = env.forge.open_pr
    calls = []

    def flaky(*args: Any) -> str:
        calls.append(args)
        if len(calls) == 1:
            raise FactoryError("gh pr create: connection reset")
        return open_pr(*args)

    env.forge.open_pr = flaky  # type: ignore[method-assign]
    d = env.dispatcher(map_script())
    out = drive(d)
    assert out[-1].startswith("waiting") and "connection reset" in out[-1]
    drive(d)
    run = map_run(env)
    assert run["status"] == IN_REVIEW and len(calls) == 2


def test_github_failing_again_and_again_blocks_the_run(env: Env) -> None:
    open_pr = env.forge.open_pr

    def down(*args: Any) -> str:
        raise FactoryError("gh pr create: HTTP 422: Validation Failed")

    env.forge.open_pr = down  # type: ignore[method-assign]
    d = env.dispatcher(map_script())
    drive(d)
    assert d.tick().action == "waiting"
    out = d.tick()
    assert out.action == "blocked" and "failed 3 times" in out.detail
    assert map_run(env)["status"] == BLOCKED
    # Once it's fixed and the issue closed, the job carries on where it stopped.
    env.forge.open_pr = open_pr  # type: ignore[method-assign]
    env.answer(1, "Signed in to gh again.")
    d.answers.poll_issues()
    drive(d)
    assert map_run(env)["status"] == IN_REVIEW
    assert len(env.ledger.jobs(map_run(env)["id"], "pr")) == 1


@pytest.mark.parametrize("error", [
    "git push --quiet -u origin HEAD:refs/heads/factory/x: fatal: could not read Username "
    "for 'https://github.com': terminal prompts disabled",
    "gh pr create: HTTP 401: Requires authentication (https://api.github.com/graphql)",
    "gh pr create: HTTP 502: Bad Gateway",
    "git push: fatal: unable to access 'https://github.com/o/r.git/': Could not resolve host",
])
def test_github_out_of_reach_is_waited_out_without_blocking(env: Env, error: str) -> None:
    open_pr = env.forge.open_pr

    def down(*args: Any) -> str:
        raise FactoryError(error)

    env.forge.open_pr = down  # type: ignore[method-assign]
    d = env.dispatcher(map_script())
    out = drive(d)
    assert "can't reach GitHub" in out[-1] and "in 5 minutes" in out[-1]
    waits = []
    for _ in range(8):
        outcome = d.tick()
        assert outcome.action == "waiting", outcome
        assert outcome.wait_until is not None
        waits.append(round((outcome.wait_until - env.now).total_seconds() / 60))
    assert waits == [10, 20, 30, 30, 30, 30, 30, 30]  # doubling, up to the cap
    assert map_run(env)["status"] != BLOCKED
    assert not list((env.forge.folder / "issues").glob("*.json"))
    # GitHub back: the job carries on where it stopped.
    env.forge.open_pr = open_pr  # type: ignore[method-assign]
    drive(d)
    assert map_run(env)["status"] == IN_REVIEW
    assert env.ledger.get(f"unreachable:{env.ledger.jobs(map_run(env)['id'], 'pr')[0]['id']}") == 0


def test_unreachable_tells_github_outages_from_real_failures() -> None:
    assert unreachable("fatal: could not read Username for 'https://github.com'")
    assert unreachable("gh issue view: HTTP 401: Requires authentication")
    assert unreachable("gh api: HTTP 503: Service Unavailable")
    assert unreachable("gh: API rate limit exceeded for user ID 1")
    assert unreachable("fatal: unable to access 'https://github.com/x': Failed to connect")
    assert not unreachable("gh pr create: HTTP 422: Validation Failed")
    assert not unreachable("! [rejected] HEAD -> factory/x (non-fast-forward)")
    assert not unreachable("factory/stages/map.yaml reads: missing file docs/x.md")


def test_a_parish_flag_from_a_stage_that_cant_park_is_sent_back(tmp_path: Path) -> None:
    path = tmp_path / "h.json"
    path.write_text(json.dumps({"status": "done", "summary": "s", "verdict": "approve",
                                "flags": [{"severity": "blocking", "scope": "parish",
                                           "subject": "directory:3", "question": "q"}]}))
    assert "only map and seed" in read_handoff(path, "survey-review")[1][0]
    data = json.loads(path.read_text())
    del data["verdict"]
    path.write_text(json.dumps(data))
    assert not read_handoff(path, "map")[1]  # a map job parks the parish


OPEN_RECORD = ("---\nname: Chapel\nrevisit: Ask the parish office\nrevisit_after: 2027-01-31\n"
               "roster: []\nevidence: []\n---\nNotes.\n")
GAP = ("fetch_gap:\n  kind: solutio-file-403\n  seen: 2026-10-21\n"
       "  note: \"Solutio /file links\\n  answer 403.\"\n")


def test_reconcile_settles_earlier_flags_and_the_pr_lists_the_rest(env: Env) -> None:
    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        parish = parish_record()
        if req.job_name == "003-map":
            parish = parish.replace("---\nNotes", GAP + "---\nNotes")
        return StubAction(
            files={"data/dioceses/{diocese}/parishes/p-{job}.md": parish,
                   "data/dioceses/{diocese}/open/chapel-{job}.md": OPEN_RECORD},
            handoff=done(flags=[{"severity": "advisory", "scope": "parish",
                                 "subject": f"p-{req.job_name}",
                                 "question": f"Merge p-{req.job_name} into St. Ann?"}]))

    shown: list[int] = []

    def reconciling(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt == 1:
            listed = (req.worktree / render.flags_rel(req.run_id, req.job_name)).read_text()
            assert render.flags_rel(req.run_id, req.job_name) in req.prompt
            shown.extend(int(i) for i in re.findall(r"\[#(\d+)\]", listed))
            return StubAction(handoff=done(settled=[{"flag": 999, "how": "?"}]))
        return StubAction(handoff=done(
            settled=[{"flag": shown[0], "how": "Merged;\none masthead."}],
            flags=[{"severity": "advisory", "scope": "parish", "subject": "p-004-map",
                    "question": "Kept apart: two mastheads."}]))

    d = env.dispatcher(map_script(map=mapping, reconcile=reconciling))
    drive(d)
    run = map_run(env)
    first, second, own = env.ledger.flags(run["id"])
    assert shown == [first["id"], second["id"]]
    reconcile = env.ledger.jobs(run["id"], "reconcile")[0]
    assert reconcile["send_backs"] == 1  # flag 999 isn't one of its Run's
    assert (first["status"], first["answer"], first["settled_by"]) == (
        "settled", "Merged;\none masthead.", reconcile["id"])
    assert second["status"] == "listed"
    # A fresh input (after a resume or a retry) leaves out the flags it raised itself,
    # which it can't settle.
    again = "".join(render.input_files(env.ledger, run, reconcile).values())
    assert f"[#{second['id']}]" in again and f"[#{own['id']}]" not in again

    pr = next((env.forge.folder / "prs").glob("*.md")).read_text()
    open_section = pr.split("## Left open")[1].split("##")[0]
    assert "- `chapel-003-map` Chapel: Ask the parish office (after 2027-01-31)" in open_section
    assert "`solutio-file-403` (1): `p-003-map` (live as parishes_online). Solutio /file links answer 403." in pr
    flags = pr.split("## Advisory flags")[1].split("## Parked")[0]
    listed, collapsed = flags.split("<details>")
    assert "Merge p-004-map into St. Ann?" in listed and "p-003-map" not in listed
    assert ("Merge p-003-map into St. Ann? **Settled by 005-reconcile:** Merged; one "
            "masthead.") in collapsed


def test_a_run_level_flag_blocks_until_answered(env: Env) -> None:
    def reconciling(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt == 1:
            return StubAction(handoff={"status": "blocked", "summary": "s", "flags": [{
                "severity": "blocking", "scope": "run", "subject": "testd-map-1",
                "question": "Two batches claim St. Bede"}]})
        return StubAction(handoff=done())

    d = env.dispatcher(map_script(reconcile=reconciling))
    drive(d)
    run = map_run(env)
    assert run["status"] == BLOCKED
    env.answer(1, "St. Bede belongs to b1.")
    d.answers.poll_issues()
    drive(d)
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW
    reconcile = env.ledger.jobs(run["id"], "reconcile")[0]
    kinds = [a["kind"] for a in env.ledger.all(
        "SELECT kind FROM attempt WHERE job_id = ? ORDER BY n", reconcile["id"])]
    assert kinds == ["start", "answer"]


def test_a_job_resumed_with_an_answer_merges_main(env: Env) -> None:
    seen: list[bool] = []

    def reconciling(req: WorkerRequest, attempt: int) -> StubAction:
        seen.append((req.worktree / "docs" / "fix.md").exists())
        if attempt == 1:
            return StubAction(handoff={"status": "blocked", "summary": "s", "flags": [{
                "severity": "blocking", "scope": "run", "subject": "testd-map-1",
                "question": "Two batches claim St. Bede"}]})
        return StubAction(handoff=done())

    d = env.dispatcher(map_script(reconcile=reconciling))
    drive(d)
    run = map_run(env)
    env.commit_main({"docs/fix.md": "the fix\n"}, "the fix the answer rests on")
    env.answer(1, "Fixed on main; St. Bede belongs to b1.")
    d.answers.poll_issues()
    drive(d)
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW
    assert seen == [False, True]


def test_every_answer_to_a_jobs_run_level_flags_reaches_it(env: Env) -> None:
    def reconciling(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt == 1:
            return StubAction(handoff={"status": "blocked", "summary": "s", "flags": [
                {"severity": "blocking", "scope": "run", "subject": "testd-map-1",
                 "question": "Two batches claim St. Bede"},
                {"severity": "blocking", "scope": "run", "subject": "testd-map-1",
                 "question": "Is the roster's St. Clare the Lewes one?"}]})
        return StubAction(handoff=done())

    d = env.dispatcher(map_script(reconcile=reconciling))
    drive(d)
    run = map_run(env)
    env.answer(1, "St. Bede belongs to b1.")
    d.answers.poll_issues()
    assert env.ledger.run(run["id"])["status"] == BLOCKED  # the other issue is still open
    env.answer(2, "Yes, Lewes.")
    d.answers.poll_issues()
    drive(d)
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW
    reconcile = env.ledger.jobs(run["id"], "reconcile")[0]
    answer = env.ledger.one("SELECT prompt FROM attempt WHERE job_id = ? AND kind = 'answer'",
                            reconcile["id"])["prompt"]
    assert "St. Bede belongs to b1." in answer and "Yes, Lewes." in answer


def test_a_run_level_flag_raised_again_after_its_answer_is_asked_again(env: Env) -> None:
    flag = {"severity": "blocking", "scope": "run", "subject": "testd-map-1",
            "question": "Two batches claim St. Bede"}

    def reconciling(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt <= 2:
            return StubAction(handoff={"status": "blocked", "summary": "s", "flags": [flag]})
        return StubAction(handoff=done())

    d = env.dispatcher(map_script(reconcile=reconciling))
    drive(d)
    run = map_run(env)
    env.answer(1, "St. Bede belongs to b1.")
    d.answers.poll_issues()
    drive(d)
    # The same question again is a new issue, not a Run blocked with nothing to answer.
    assert env.ledger.run(run["id"])["status"] == BLOCKED
    assert [f["issue_number"] for f in env.ledger.flags(run["id"], "open")] == [2]
    env.answer(2, "Still b1.")
    d.answers.poll_issues()
    drive(d)
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW
    assert len(env.ledger.jobs(run["id"], "reconcile")) == 1


def test_an_answered_job_needs_a_new_handoff(env: Env) -> None:
    def reconciling(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt == 1:
            return StubAction(handoff={"status": "blocked", "summary": "s", "flags": [{
                "severity": "blocking", "scope": "run", "subject": "testd-map-1",
                "question": "Two batches claim St. Bede"}]})
        if attempt == 2:
            return StubAction()  # ends without writing a handoff
        return StubAction(handoff=done())

    d = env.dispatcher(map_script(reconcile=reconciling))
    drive(d)
    run = map_run(env)
    env.answer(1, "St. Bede belongs to b1.")
    d.answers.poll_issues()
    drive(d)
    reconcile = env.ledger.jobs(run["id"], "reconcile")[0]
    assert reconcile["send_backs"] == 1  # the first handoff didn't count again
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW


def test_an_issue_github_refused_is_opened_on_a_later_poll(env: Env) -> None:
    opened = env.forge.open_issue
    refusals = [1]

    def flaky(title: str, body: str, labels: list[str]) -> int:
        if refusals and refusals.pop():
            raise FactoryError("gh issue: HTTP 502")
        return opened(title, body, labels)

    env.forge.open_issue = flaky  # type: ignore[method-assign]
    env.failing["batches validate"] = 99
    d = env.dispatcher(map_script())
    drive(d)
    run = map_run(env)
    assert run["status"] == BLOCKED
    flag = env.ledger.flags(run["id"], "open")[0]
    assert flag["issue_number"] is None
    d.answers.poll_issues()
    assert env.ledger.flags(run["id"], "open")[0]["issue_number"] == 1


def test_crashes_count_again_once_the_owner_unblocks_the_job(env: Env) -> None:
    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt <= 4:
            return StubAction(outcome="crash")
        return StubAction(files=survey_files(), handoff=done())

    d = env.dispatcher(map_script(survey=surveying))
    drive(d)
    run = map_run(env)
    assert run["status"] == BLOCKED and "crashed 3 times" in run["blocked_reason"]
    env.answer(1, "The SDK is fixed; go again.")
    d.answers.poll_issues()
    drive(d)
    survey = env.ledger.jobs(run["id"], "survey")[0]
    assert survey["status"] == DONE
    attempts = env.ledger.all("SELECT kind, prompt FROM attempt WHERE job_id = ? ORDER BY n",
                              survey["id"])
    assert [a["kind"] for a in attempts] == ["start", "resume", "fresh", "answer", "fresh"]
    # The answer's session couldn't be resumed: the fresh worker gets the whole job input.
    assert attempts[-1]["prompt"].startswith("# Factory job")
    assert "The SDK is fixed" in attempts[-1]["prompt"]


def test_a_failed_worktree_setup_runs_again(env: Env) -> None:
    env.config.setup = ["uv sync"]
    env.failing["uv sync"] = 1
    d = env.dispatcher(map_script())
    drive(d)
    run = map_run(env)
    assert run["status"] == BLOCKED
    env.answer(1, "Fixed the lockfile.")
    d.answers.poll_issues()
    drive(d)
    assert env.commands_run.count("uv sync") == 2
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW


def test_a_failing_backup_does_not_stop_the_dispatcher(env: Env) -> None:
    def backup() -> str:
        raise BlobStoreError("R2 unreachable")

    env.config.backup_hour = 0
    d = env.dispatcher(map_script(), backup=backup)
    drive(d)
    assert env.ledger.run(map_run(env)["id"])["status"] == IN_REVIEW
    assert env.ledger.get("backed_up")  # tried again tomorrow, not every tick


# ── Merging main ─────────────────────────────────────────────────────────────
def test_main_is_merged_at_the_start_of_each_stage(env: Env) -> None:
    d = env.dispatcher(map_script())
    d.tick()  # survey
    env.commit_main({"README.md": "new spec\n"}, "spec change")
    d.tick()  # survey-review: a new stage, so main is merged first
    run = map_run(env)
    assert (Path(run["worktree"]) / "README.md").read_text() == "new spec\n"


def test_a_stage_runs_with_the_spec_main_had_when_it_started(env: Env) -> None:
    d = env.dispatcher(map_script())
    d.tick()  # survey
    spec = env.repo / "factory" / "stages" / "survey-review.yaml"
    text = spec.read_text().replace("max_turns: 80", "max_turns: 7")
    env.commit_main({"factory/stages/survey-review.yaml": text + "deny: [Bash(x:*)]\n"},
                    "spec change")
    d.tick()  # survey-review: main is merged before its spec is read
    request = env.worker.calls[-1]
    assert request.stage == "survey-review"
    assert request.spec.max_turns == 7 and request.spec.deny == ["Bash(x:*)"]


def test_a_job_finds_the_sections_it_reads_in_its_scratch_folder(env: Env) -> None:
    seen: dict[str, str] = {}

    def mapping(req: WorkerRequest, attempt: int) -> StubAction:
        rel = render.reads_rel(req.run_id, req.job_name, "data/dioceses/README.md")
        seen.setdefault("prompt", req.prompt)
        seen.setdefault("copy", (req.worktree / rel).read_text())
        return map_script()(req, attempt)

    drive(env.dispatcher(map_script(map=mapping)))
    run = map_run(env)
    rel = render.reads_rel(run["id"], "003-map", "data/dioceses/README.md")
    assert f"`{rel}`: *The model*, *Fields*" in seen["prompt"]
    copy = seen["copy"]
    assert copy.startswith("## The model\n") and "### Fields" in copy and "## Traps" in copy
    assert "## Method" not in copy and "## Commands" not in copy
    # Each section in full: an example record's `## Publisher` doesn't end *Fields*.
    assert render.read_entry(render.worktree_text(ROOT), "data/dioceses/README.md#Fields") in copy


def test_a_missing_read_fails_the_job_before_its_worker_starts(env: Env) -> None:
    meter, _ = metered(env)
    d = env.dispatcher(map_script(), fetch_usage=meter)
    d.tick()  # survey
    spec = env.repo / "factory" / "stages" / "survey-review.yaml"
    good = spec.read_text()
    env.commit_main({"factory/stages/survey-review.yaml": good.replace(
        "README.md#Sources", "README.md#No such heading")}, "a bad read")
    readings = len(env.ledger.all("SELECT * FROM usage"))
    outcome = d.tick()
    assert outcome.action == "waiting" and "no heading 'No such heading'" in outcome.detail
    review = env.ledger.jobs(map_run(env)["id"], "survey-review")[0]
    assert review["status"] == QUEUED
    assert not env.ledger.all("SELECT * FROM attempt WHERE job_id = ?", review["id"])
    assert len(env.ledger.all("SELECT * FROM usage")) == readings  # no usage check spent
    env.commit_main({"factory/stages/survey-review.yaml": good}, "fix the read")
    env.now += timedelta(hours=1)
    d.tick()  # merges main again, since the job never started
    assert env.worker.calls[-1].stage == "survey-review"


def test_a_merge_conflict_blocks_the_run(env: Env) -> None:
    d = env.dispatcher(map_script())
    d.tick()  # the survey writes diocese.md
    env.commit_main({f"data/dioceses/{D}/diocese.md": "conflicting\n"}, "conflict")
    out = d.tick()
    assert out.action == "blocked" and "conflicts in" in out.detail
    assert map_run(env)["status"] == BLOCKED


def test_csv_conflicts_take_mains_version_and_promote_again(env: Env) -> None:
    def promote_then_conflict(req: WorkerRequest, attempt: int) -> StubAction:
        return StubAction(handoff=done())

    d = env.dispatcher(map_script())
    for _ in range(5):  # survey .. reconcile
        d.tick()
    run = map_run(env)
    (Path(run["worktree"]) / "data" / "parishes.csv").write_text("slug\nours\n")
    git(Path(run["worktree"]), "commit", "-qam", "promoted")
    env.commit_main({"data/parishes.csv": "slug\ntheirs\n"}, "another diocese")
    d.tick()  # promote: merges main, conflict in parishes.csv
    assert "diocese promote testd" in " ".join(env.commands_run)
    assert map_run(env)["status"] in (ACTIVE, IN_REVIEW)
    assert "theirs" in (Path(run["worktree"]) / "data" / "parishes.csv").read_text()


# ── Seed Runs ────────────────────────────────────────────────────────────────
def seed_env(env: Env, extra: dict[str, str] | None = None) -> Any:
    extra = extra or {}
    env.commit_main({
        f"data/dioceses/{D}/diocese.md": META,
        f"data/dioceses/{D}/batches.json": json.dumps(BATCHES),
        f"data/dioceses/{D}/rosters/directory.json": json.dumps(ROSTER),
        f"data/dioceses/{D}/parishes/st-ann.md": parish_record(),
        f"data/dioceses/{D}/parishes/st-clare.md": parish_record(),
        f"data/dioceses/{D}/churches/st-ann.md": church_record("st-ann", "directory:1"),
        f"data/dioceses/{D}/churches/st-clare.md": church_record("st-clare", "directory:3"),
        **extra,
    }, "mapped")
    (env.repo / "factory" / "queue.json").write_text("[]")
    run_id = env.ledger.add_run(diocese=D, kind=SEED, worktrees_dir=env.config.worktrees_dir,
                                parishes=["st-ann", "st-clare"])
    return env.ledger.run(run_id)


def seed_script(req: WorkerRequest, attempt: int) -> StubAction:
    if req.stage == "seed":
        return StubAction(files={"data/seeds/{parish}.json": seed_file(req.values["parish"])},
                          handoff=done(lessons=["Seed lesson"]))
    if req.stage == "seed-review":
        seeds = []
        for parish in req.values["parishes"].split():
            if parish == "st-ann" and req.job_name == "004-seed-review":
                seeds.append({"parish": parish, "verdict": "send_back",
                              "problems": ["R12 covers s1: settle it"]})
            else:
                seeds.append({"parish": parish, "verdict": "approve", "answers": [{
                    "slot": "s1", "question": "Is the 9:00 Mass weekly?", "choice": 1,
                    "basis": "judgment", "why": "Only printed once."}]})
        return StubAction(handoff=done(seeds=seeds))
    return StubAction(handoff=done())


def test_seed_run_reviews_approves_and_records_decisions(env: Env) -> None:
    run = seed_env(env)
    d = env.dispatcher(seed_script)
    drive(d)
    run = env.ledger.run(run["id"])
    stages = [(j["stage"], json.loads(j["input"]).get("parish") or
               json.loads(j["input"]).get("parishes")) for j in env.ledger.jobs(run["id"])]
    # b2 (st-clare) first, then b1 (st-ann), whose seed is sent back once and re-reviewed.
    assert stages == [("seed", "st-clare"), ("seed-review", ["st-clare"]), ("seed", "st-ann"),
                      ("seed-review", ["st-ann"]), ("seed-review", ["st-ann"]), ("pr", None)]
    wt = Path(run["worktree"])
    for parish in ("st-ann", "st-clare"):
        seed = json.loads((wt / "data" / "seeds" / f"{parish}.json").read_text())
        assert seed["status"] == "approved"
        assert seed["reviewer"].startswith("agent:seed-review@")
    ann = env.ledger.jobs(run["id"], "seed")[1]
    assert ann["send_backs"] == 1
    assert "R12 covers s1" in env.ledger.all(
        "SELECT prompt FROM attempt WHERE job_id = ? ORDER BY n", ann["id"])[1]["prompt"]
    rereview = env.ledger.jobs(run["id"], "seed-review")[-1]
    assert "sent back for: R12 covers s1" in env.ledger.one(
        "SELECT prompt FROM attempt WHERE job_id = ?", rereview["id"])["prompt"]
    decisions = env.ledger.all("SELECT * FROM decision WHERE run_id = ?", run["id"])
    assert {d["parish"] for d in decisions} == {"st-ann", "st-clare"}
    assert all(d["against_lean"] == 1 and d["lean"] == "Include" for d in decisions)
    precedents = playbook.bullets(wt / "data" / "dioceses" / D / "diocese.md",
                                  playbook.PRECEDENTS)
    assert len(precedents) == 2 and "Leave out" in precedents[0]
    # A drafter is shown the precedents earlier reviews in the diocese set.
    clare, ann_first = (env.ledger.all("SELECT prompt FROM attempt WHERE job_id = ? ORDER BY n",
                                       j["id"])[0]["prompt"]
                        for j in env.ledger.jobs(run["id"], "seed"))
    assert "*Seeding precedents*):\n(none yet)" in clare
    assert precedents[0].removeprefix("- ") in ann_first
    # Seed lessons stay in the ledger, out of diocese.md.
    assert not playbook.bullets(wt / "data" / "dioceses" / D / "diocese.md",
                                playbook.NEW_LESSONS)
    pr = next((env.forge.folder / "prs").glob("*.md")).read_text()
    assert "**against the lean**" in pr and "**approved** (2)" in pr
    approve = [c for c in env.commands_run if c.startswith("pnpm seed approve st-ann")][0]
    answers = json.loads((wt / approve.split("--answers ")[1]).read_text())
    assert answers[0]["slot"] == "s1" and answers[0]["choice"] == 1


def test_seed_batches_follow_the_roster_refs_of_each_parishs_churches(tmp_path: Path) -> None:
    from pdf_extract.factory import plan

    folder = tmp_path / "data" / "dioceses" / D
    files = {
        "batches.json": json.dumps(BATCHES),
        # Real parish records carry no roster: their churches do.
        "parishes/st-ann.md": parish_record(),
        "churches/st-ann.md": church_record("st-ann", "directory:1"),
        # An open record in b2 (planned first) loses to the parish's own church in b1.
        "open/st-ann-chapel.md": church_record("st-ann", "directory:3", kind="open"),
        "parishes/st-bede.md": parish_record(),
        "churches/st-bede.md": church_record("st-bede", "gcatholic:9"),
        # A parish whose churches are in no batch falls back to its excluded records.
        "excluded/old-st-bede.md": church_record("st-bede", "directory:2", kind="excluded"),
        "parishes/st-clare.md": parish_record(),
        "churches/st-clare-a.md": church_record("st-clare", "gcatholic:3"),
        "churches/st-clare-b.md": church_record("st-clare", "directory:3"),
        # A roster on the parish record itself still counts.
        "parishes/st-dom.md": parish_record().replace("---\nNotes", "roster: ['directory:2']\n"
                                                                     "---\nNotes"),
        "parishes/st-eve.md": parish_record(),
        "churches/st-eve.md": church_record("st-eve", "gcatholic:7"),
    }
    for name, text in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text)
    parishes = ["st-eve", "st-dom", "st-clare", "st-bede", "st-ann"]
    assert plan.seed_batches(tmp_path, D, parishes) == [
        ("b2", ["st-clare"]), ("b1", ["st-dom", "st-bede", "st-ann"]),
        (plan.OTHER_BATCH, ["st-eve"])]
    assert plan.seed_batches(tmp_path, D, ["st-ann"]) == [("b1", ["st-ann"])]


def test_seeds_drafted_under_no_batch_are_reviewed_per_batch_and_not_reseeded(
        env: Env) -> None:
    """A Run whose seeds an older plan drafted as "(no batch)" picks up per batch."""
    run = seed_env(env, {"data/seeds/st-ann.json": seed_file("st-ann")})
    old = env.ledger.add_job(run["id"], "seed", {"parish": "st-ann", "batch": "(no batch)"})
    env.ledger.set_job(old, status=DONE, finished_at=env.now.isoformat())

    def approve_all(req: WorkerRequest, attempt: int) -> StubAction:
        if req.stage == "seed-review":
            return StubAction(handoff=done(seeds=[{"parish": p, "verdict": "approve"}
                                                  for p in req.values["parishes"].split()]))
        return seed_script(req, attempt)

    drive(env.dispatcher(approve_all))
    stages = [(j["stage"], json.loads(j["input"]).get("parish") or
               json.loads(j["input"]).get("parishes")) for j in env.ledger.jobs(run["id"])]
    assert stages == [("seed", "st-ann"), ("seed", "st-clare"), ("seed-review", ["st-clare"]),
                      ("seed-review", ["st-ann"]), ("pr", None)]
    reviews = [json.loads(j["input"])["batch"] for j in env.ledger.jobs(run["id"], "seed-review")]
    assert reviews == ["b2", "b1"]


# Five batches, b1 first, and each parish's open questions once drafted.
CHUNK_BATCHES = {"version": 1, "diocese": D, "first_batch": "b1", "batches": [
    {"id": f"b{n}", "name": f"Town {n}", "entries": [f"directory:{n}"]} for n in range(1, 6)]}
CHUNK_PARISHES = {"p1": (1, 3), "p2": (2, 8), "p3": (3, 8), "p4": (3, 0), "p5": (4, 6),
                  "p6": (5, 2)}  # slug: (batch, open questions)


def seed_with_questions(parish: str, questions: int) -> str:
    entry = {"church": "c", "day": "sunday", "start": "09:00"}
    slots = [{"id": f"s{n}", "status": "needs_human", "question": f"Is Mass {n} weekly?",
              "options": [{"label": "Include", "entry": entry, "leaning": True},
                          {"label": "Leave out", "entry": None, "leaning": False}]}
             for n in range(1, questions + 1)]
    return json.dumps({"parish_slug": parish, "status": "needs_review", "slots": slots})


def chunk_run(tmp_path: Path) -> tuple[Ledger, str]:
    ledger = Ledger(tmp_path / "ledger.db")
    run_id = ledger.add_run(diocese=D, kind=SEED, worktrees_dir=tmp_path / "wt",
                            parishes=list(CHUNK_PARISHES))
    folder = Path(ledger.run(run_id)["worktree"]) / "data" / "dioceses" / D
    (folder / "churches").mkdir(parents=True)
    (folder / "parishes").mkdir()
    (folder / "batches.json").write_text(json.dumps(CHUNK_BATCHES))
    for parish, (batch, _) in CHUNK_PARISHES.items():
        (folder / "parishes" / f"{parish}.md").write_text(parish_record())
        (folder / "churches" / f"{parish}.md").write_text(
            church_record(parish, f"directory:{batch}"))
    return ledger, run_id


def plan_seed_run(ledger: Ledger, run_id: str, *, send_back: tuple[str, ...] = (),
                  stop_after: int | None = None) -> list[tuple[str, Any]]:
    """Runs the seed plan to the end (or `stop_after` jobs), doing each job as the
    dispatcher would: a seed writes its file, a review approves (or sends back `send_back`
    once, and the seed is redrafted at once). Each step, a second read-only ledger on the
    same file, as after a restart, must plan the same job."""
    from pdf_extract.factory import plan

    worktree = Path(ledger.run(run_id)["worktree"])
    seeds = worktree / "data" / "seeds"
    seeds.mkdir(parents=True, exist_ok=True)
    tick = iter(range(1, 1000))
    clock = lambda: (datetime(2026, 11, 2, tzinfo=UTC)  # noqa: E731
                     + timedelta(minutes=next(tick))).isoformat()
    sent: set[str] = set()
    done: list[tuple[str, Any]] = []
    while stop_after is None or len(done) < stop_after:
        nxt = plan.next_job(ledger, ledger.run(run_id), lessons_before_integrate=15,
                            seed_review_questions=20)
        again = Ledger(ledger.path, read_only=True)
        assert plan.next_job(again, again.run(run_id), lessons_before_integrate=15,
                             seed_review_questions=20) == nxt
        again.close()
        if nxt is None:
            break
        job = ledger.add_job(run_id, nxt.stage, nxt.inputs)
        if nxt.stage == "seed":
            parish = nxt.inputs["parish"]
            (seeds / f"{parish}.json").write_text(
                seed_with_questions(parish, CHUNK_PARISHES[parish][1]))
            done.append(("seed", parish))
        elif nxt.stage == "seed-review":
            redraft = []
            for parish in nxt.inputs["parishes"]:
                seed_job = [j for j in ledger.jobs(run_id, "seed")
                            if json.loads(j["input"])["parish"] == parish][-1]
                verdict = "approve"
                if parish in send_back and parish not in sent:
                    sent.add(parish)
                    verdict = "send_back"
                    redraft.append(seed_job["id"])
                else:
                    path = seeds / f"{parish}.json"
                    path.write_text(json.dumps(json.loads(path.read_text())
                                               | {"status": "approved"}))
                ledger.run_sql("INSERT INTO verdict (job_id, reviewed_job, subject, verdict, "
                               "problems, at) VALUES (?,?,?,?,?,?)", job, seed_job["id"],
                               parish, verdict, "[]", clock())
            for seed_job in redraft:  # the drafter's session fixes it and finishes again
                ledger.set_job(seed_job, finished_at=clock())
            done.append(("seed-review", (nxt.inputs["batch"], nxt.inputs["parishes"],
                                         nxt.inputs["redrafted"])))
        else:
            done.append((nxt.stage, None))
        ledger.set_job(job, status=DONE, finished_at=clock())
    return done


def test_seed_reviews_take_the_first_batch_alone_then_chunks_of_questions(
        tmp_path: Path) -> None:
    ledger, run_id = chunk_run(tmp_path)
    assert plan_seed_run(ledger, run_id) == [
        ("seed", "p1"),
        ("seed-review", ("b1", ["p1"], [])),  # alone, though only 3 questions
        # 8, 16 (p4 is ready: 0, still reviewed), then 22 >= 20 at the end of b4.
        ("seed", "p2"), ("seed", "p3"), ("seed", "p4"), ("seed", "p5"),
        ("seed-review", ("b2 +2 more", ["p2", "p3", "p4", "p5"], [])),
        # The tail: nothing left to draft, so 2 questions are reviewed.
        ("seed", "p6"),
        ("seed-review", ("b5", ["p6"], [])),
        ("pr", None)]
    review = [j for j in ledger.jobs(run_id, "seed-review")][1]
    assert json.loads(review["input"])["batches"] == ["b2", "b3", "b4"]


def test_a_redrafted_seed_is_reviewed_again_without_waiting(tmp_path: Path) -> None:
    ledger, run_id = chunk_run(tmp_path)
    assert plan_seed_run(ledger, run_id, send_back=("p1", "p3")) == [
        ("seed", "p1"),
        ("seed-review", ("b1", ["p1"], [])),
        ("seed-review", ("b1", ["p1"], ["p1"])),
        ("seed", "p2"), ("seed", "p3"), ("seed", "p4"), ("seed", "p5"),
        ("seed-review", ("b2 +2 more", ["p2", "p3", "p4", "p5"], [])),
        # p3's 8 questions alone, before p6 is drafted.
        ("seed-review", ("b3", ["p3"], ["p3"])),
        ("seed", "p6"),
        ("seed-review", ("b5", ["p6"], [])),
        ("pr", None)]


def test_a_restarted_seed_plan_neither_reseeds_nor_rereviews(tmp_path: Path) -> None:
    ledger, run_id = chunk_run(tmp_path)
    first = plan_seed_run(ledger, run_id, stop_after=4)  # mid-chunk: p2 and p3 drafted
    assert first[-1] == ("seed", "p3")
    rest = plan_seed_run(Ledger(ledger.path), run_id)  # a new dispatcher on the same files
    jobs = first + rest
    assert [p for stage, p in jobs if stage == "seed"] == list(CHUNK_PARISHES)
    reviewed = [p for stage, r in jobs if stage == "seed-review" for p in r[1]]
    assert sorted(reviewed) == sorted(CHUNK_PARISHES)
    assert jobs == plan_seed_run(*chunk_run(tmp_path / "again"))


def test_each_stage_gets_only_the_secrets_its_spec_names(env: Env) -> None:
    secrets = {"R2_ACCESS_KEY_ID": "r2", "GEMINI_API_KEY": "g", "OPENAI_API_KEY": "o",
               "CLOUDFLARE_API_TOKEN": "cf", "GH_TOKEN": "gh", "OTHER": "x"}
    run = seed_env(env)
    d = env.dispatcher(seed_script, secrets=secrets)
    drive(d)
    seen = {r.stage: r.secrets for r in env.worker.calls}
    # No seed worker holds a model key: the dispatcher makes the second-opinion call.
    assert seen["seed"] == {"R2_ACCESS_KEY_ID": "r2"}
    assert seen["seed-review"] == {"R2_ACCESS_KEY_ID": "r2"}
    check = next(c for c in env.command_secrets if c.startswith("pnpm seed check"))
    assert env.command_secrets[check] == {"R2_ACCESS_KEY_ID": "r2"}
    approve = next(c for c in env.command_secrets if c.startswith("pnpm seed approve"))
    assert env.command_secrets[approve] == {"R2_ACCESS_KEY_ID": "r2"}
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW


def test_map_stages_get_no_secrets(env: Env) -> None:
    d = env.dispatcher(map_script(), secrets={"R2_ACCESS_KEY_ID": "r2", "OPENAI_API_KEY": "o"})
    drive(d)
    assert env.worker.calls and all(r.secrets == {} for r in env.worker.calls)
    assert all(not s for s in env.command_secrets.values())


def test_a_sandbox_failure_waits_then_blocks_the_run_without_counting_a_crash(
        env: Env) -> None:
    def broken(req: WorkerRequest, attempt: int) -> StubAction:
        return StubAction(outcome=SANDBOX)

    d = env.dispatcher(map_script(survey=broken))
    outcome = d.tick()
    assert outcome.action == "waiting" and "sandbox failed" in outcome.detail
    job = env.ledger.jobs(map_run(env)["id"])[0]
    assert job["status"] == "queued" and job["crashes"] == 0 and job["wait_until"]
    assert d.tick().action == "waiting" and len(env.worker.calls) == 1  # waits it out
    for _ in range(2):
        env.now += timedelta(minutes=11)
        outcome = d.tick()
    assert outcome.action == "blocked" and "sandbox failed 3 times" in outcome.detail
    assert map_run(env)["status"] == BLOCKED and len(env.worker.calls) == 3
    assert env.ledger.job(job["id"])["crashes"] == 0


def test_restart_removes_leftover_containers_before_resuming(env: Env) -> None:
    seen: list[str] = []
    d = env.dispatcher(map_script(), cleanup=lambda: seen.append("cleanup"))
    d.tick()
    env.ledger.set_job(env.ledger.jobs(map_run(env)["id"])[-1]["id"], status=RUNNING)
    d.attempts.recover()
    assert seen == ["cleanup"]
    assert env.ledger.jobs(map_run(env)["id"])[-1]["status"] == "queued"


def test_seed_verdicts_applied_again_keep_their_approvals(env: Env) -> None:
    run = seed_env(env)
    d = env.dispatcher(seed_script)
    drive(d)
    review = env.ledger.jobs(run["id"], "seed-review")[0]  # approved st-clare
    handoff, _ = read_handoff(Path(run["worktree"]) / "scratch" / run["id"] / review["name"]
                              / "handoff.json", "seed-review")
    approvals = len([c for c in env.commands_run if c.startswith("pnpm seed approve")])
    # A resumed review, a retry or a restart applies them again.
    assert d.engine._seed_verdicts(env.ledger.run(run["id"]), review, Path(run["worktree"]),
                            handoff) == ["st-clare"]
    assert len([c for c in env.commands_run if c.startswith("pnpm seed approve")]) == approvals
    clare = env.ledger.jobs(run["id"], "seed")[0]
    assert env.ledger.job(clare["id"])["status"] == DONE
    assert len(env.ledger.all("SELECT * FROM verdict WHERE job_id = ?", review["id"])) == 1
    assert len(env.ledger.all("SELECT * FROM decision WHERE job_id = ?", review["id"])) == 1


def test_seed_review_must_cover_every_parish(env: Env) -> None:
    run = seed_env(env)

    def script(req: WorkerRequest, attempt: int) -> StubAction:
        if req.stage == "seed-review" and attempt == 1:
            return StubAction(handoff=done(seeds=[]))
        return seed_script(req, attempt)

    d = env.dispatcher(script)
    drive(d)
    review = env.ledger.jobs(run["id"], "seed-review")[0]
    assert review["send_backs"] == 1
    gate = env.ledger.one("SELECT * FROM gate WHERE job_id = ? AND name = 'handoff'",
                          review["id"])
    assert gate is not None


def test_a_seed_past_its_send_backs_is_parked(env: Env) -> None:
    env.failing["pnpm seed check st-clare"] = 99
    run = seed_env(env)
    d = env.dispatcher(seed_script)
    drive(d)
    run = env.ledger.run(run["id"])
    parked = env.ledger.parked(run["id"])
    assert [f["subject"] for f in parked] == ["st-clare"]
    assert run["status"] == IN_REVIEW  # st-ann was still seeded and reviewed
    # The parked draft was committed as it stood, so st-ann's job wasn't blamed for it.
    ann = next(j for j in env.ledger.jobs(run["id"], "seed")
               if json.loads(j["input"])["parish"] == "st-ann")
    assert ann["send_backs"] == 0
    wt = Path(run["worktree"])
    assert "seed st-clare, parked" in git(wt, "log", "--format=%s")
    assert not git(wt, "status", "--porcelain")
    # Only approved seeds go to main: the PR leaves the parked draft out.
    assert git(wt, "ls-files", "data/seeds").split() == ["data/seeds/st-ann.json"]
    pr = next((env.forge.folder / "prs").glob("*.md")).read_text()
    assert "st-clare (not approved: left out of this PR)" in pr


def test_seed_review_decides_instead_of_flagging_and_lists_every_decision(env: Env) -> None:
    run = seed_env(env)

    def script(req: WorkerRequest, attempt: int) -> StubAction:
        if req.stage == "seed-review" and req.values["parishes"] == "st-clare" and attempt == 1:
            return StubAction(handoff=done(seeds=[], flags=[{
                "severity": "blocking", "scope": "parish", "subject": "st-clare",
                "question": "Is the 9:00 Mass weekly?"}]))
        if req.stage == "seed-review":
            seeds = [{"parish": p, "verdict": "approve", "answers": [{
                "slot": "s1", "question": "Is the 9:00 Mass weekly?", "choice": 0,
                "basis": "rule" if p == "st-ann" else "judgment",
                "why": "R12" if p == "st-ann" else "Printed every week."}]}
                for p in req.values["parishes"].split()]
            return StubAction(handoff=done(seeds=seeds))
        return seed_script(req, attempt)

    d = env.dispatcher(script)
    drive(d)
    review = env.ledger.jobs(run["id"], "seed-review")[0]
    assert review["send_backs"] == 1 and not env.ledger.parked(run["id"])
    gate = env.ledger.one("SELECT output FROM gate WHERE job_id = ? AND name = 'handoff' "
                          "AND passed = 0", review["id"])
    assert "decides every question" in gate["output"]
    assert not list((env.forge.folder / "issues").glob("*.json"))
    pr = next((env.forge.folder / "prs").glob("*.md")).read_text()
    assert "### By judgment" in pr and "### By a rule the drafter missed" in pr
    assert "`st-ann` s1" in pr and "R12" in pr
    # Only judgments become precedents.
    precedents = playbook.bullets(Path(run["worktree"]) / "data" / "dioceses" / D / "diocese.md",
                                  playbook.PRECEDENTS)
    assert len(precedents) == 1 and "st-clare" in precedents[0]


def test_a_seed_that_parks_itself_is_not_held_to_seed_check(env: Env) -> None:
    env.failing["pnpm seed check st-clare"] = 99  # an unfinished draft fails the check
    run = seed_env(env)

    def script(req: WorkerRequest, attempt: int) -> StubAction:
        if req.stage == "seed" and req.values["parish"] == "st-clare":
            return StubAction(
                files={"data/seeds/{parish}.json": seed_file("st-clare", "drafting")},
                handoff={"status": "blocked", "summary": "s", "flags": [{
                    "severity": "blocking", "scope": "parish", "subject": "st-clare",
                    "question": "The bulletin lists two 9:00 Masses; which church?"}]})
        return seed_script(req, attempt)

    d = env.dispatcher(script)
    drive(d)
    clare = env.ledger.jobs(run["id"], "seed")[0]
    assert clare["status"] == DONE and clare["send_backs"] == 0
    assert [f["subject"] for f in env.ledger.parked(run["id"])] == ["st-clare"]
    assert len(list((env.forge.folder / "issues").glob("*.json"))) == 1


def test_approvals_that_fail_their_check_are_kept_for_the_resumed_review(env: Env) -> None:
    run = seed_env(env)
    d = env.dispatcher(seed_script)
    d.tick()  # st-clare's seed
    env.failing["pnpm seed check st-clare"] = 1  # the approved seed fails its check once
    out = d.tick()  # its review approves it, then the check fails
    assert out.action == "blocked"
    wt = Path(run["worktree"])
    assert "approvals, check failing" in git(wt, "log", "-1", "--format=%s")
    assert not git(wt, "status", "--porcelain")
    env.answer(1, "Fixed the seed by hand.")
    d.answers.poll_issues()
    drive(d)
    review = env.ledger.jobs(run["id"], "seed-review")[0]
    assert env.ledger.job(review["id"])["send_backs"] == 0  # not blamed for the approvals
    assert not env.ledger.all("SELECT * FROM gate WHERE job_id = ? AND name = 'diff-scope' "
                              "AND passed = 0", review["id"])
    seed = json.loads((wt / "data" / "seeds" / "st-clare.json").read_text())
    assert seed["status"] == "approved"
    assert env.ledger.run(run["id"])["status"] == IN_REVIEW


def test_an_approved_seed_is_not_drafted_again(env: Env) -> None:
    env.commit_main({"data/seeds/st-clare.json": seed_file("st-clare", "approved")},
                    "st-clare approved")
    run = seed_env(env)
    d = env.dispatcher(seed_script)
    drive(d)
    parishes = {json.loads(j["input"]).get("parish") for j in env.ledger.jobs(run["id"], "seed")}
    assert parishes == {"st-ann"}


# ── Readiness ────────────────────────────────────────────────────────────────
def make_db(path: Path, counts: dict[str, int]) -> None:
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE parish (id INTEGER PRIMARY KEY, slug TEXT)")
    conn.execute("CREATE TABLE bulletin (id INTEGER PRIMARY KEY, parish_id INT, content_hash TEXT)")
    for i, (slug, n) in enumerate(counts.items(), 1):
        conn.execute("INSERT INTO parish VALUES (?, ?)", (i, slug))
        for k in range(n):
            conn.execute("INSERT INTO bulletin (parish_id, content_hash) VALUES (?, ?)",
                         (i, f"{slug}{k}"))
    conn.commit()
    conn.close()


def merged_map(env: Env, parishes: list[str], merged_at: datetime) -> None:
    """A merged map Run: its records are in main, and its worktree is gone."""
    run_id = env.ledger.add_run(diocese=D, kind=MAP, worktrees_dir=env.tmp / "wt", status=MERGED)
    folder = f"data/dioceses/{D}/parishes"
    env.commit_main({**{f"{folder}/{p}.md": parish_record() for p in parishes},
                     f"{folder}/gone.md": "---\nname: Gone\nbulletin_provider: no_bulletin\n---\n"},
                    "mapped")
    env.ledger.set_run(run_id, merged_at=merged_at.isoformat())


def test_readiness_starts_the_first_seed_run_at_80_percent(env: Env) -> None:
    parishes = [f"p{i}" for i in range(10)]
    merged_map(env, parishes, env.now)
    db = env.tmp / "db.sqlite"
    make_db(db, {p: (2 if i < 7 else 1) for i, p in enumerate(parishes)})
    r = readiness.assess(env.ledger, env.config, D, db, env.now, repo=env.repo)
    assert r is not None and r.start == [] and len(r.seedable) == 10  # 70%: not yet
    db.unlink()
    make_db(db, {p: (2 if i < 8 else 0) for i, p in enumerate(parishes)})
    r = readiness.assess(env.ledger, env.config, D, db, env.now, repo=env.repo)
    assert r.start == parishes[:8]


def test_follow_up_seed_run_waits_for_all_or_six_weeks(env: Env) -> None:
    parishes = ["a", "b", "c"]
    merged_map(env, parishes, env.now)
    env.ledger.add_run(diocese=D, kind=SEED, worktrees_dir=env.tmp / "wt", status=MERGED,
                       parishes=["a"])
    db = env.tmp / "db.sqlite"
    make_db(db, {"a": 3, "b": 2, "c": 0})
    r = readiness.assess(env.ledger, env.config, D, db, repo=env.repo,
                         at=env.now + timedelta(weeks=1))
    assert r.start == [] and r.not_ready == ["c"]
    r = readiness.assess(env.ledger, env.config, D, db, repo=env.repo,
                         at=env.now + timedelta(weeks=6, hours=1))
    assert r.start == ["b"] and r.overdue == ["c"]


def test_first_seed_run_starts_after_six_weeks_even_short_of_80_percent(env: Env) -> None:
    parishes = [f"p{i}" for i in range(10)]
    merged_map(env, parishes, env.now)
    db = env.tmp / "db.sqlite"
    make_db(db, {p: (2 if i < 5 else 0) for i, p in enumerate(parishes)})
    r = readiness.assess(env.ledger, env.config, D, db, repo=env.repo,
                         at=env.now + timedelta(weeks=5))
    assert r is not None and r.start == [] and r.overdue == []
    r = readiness.assess(env.ledger, env.config, D, db, repo=env.repo,
                         at=env.now + timedelta(weeks=6, hours=1))
    assert r.start == parishes[:5] and r.overdue == parishes[5:]


def test_check_readiness_creates_a_pending_seed_run_and_overdue_issues(env: Env) -> None:
    merged_map(env, ["a", "b"], env.now - timedelta(weeks=7))
    env.ledger.add_run(diocese=D, kind=SEED, worktrees_dir=env.tmp / "wt", status=MERGED,
                       parishes=[])
    make_db(env.tmp / "parish_events.db", {"a": 2, "b": 0})
    d = env.dispatcher(seed_script)
    d.housekeeping.check_readiness()
    d.housekeeping.check_readiness()
    seed_runs = [r for r in env.ledger.runs(PENDING) if r["kind"] == SEED]
    assert len(seed_runs) == 1 and json.loads(seed_runs[0]["parishes"]) == ["a"]
    assert len(list((env.forge.folder / "issues").glob("*.json"))) == 1


def test_unsupported_parishes_wait_on_a_collector_until_their_provider_is_set(
        tmp_path: Path) -> None:
    from pdf_extract.factory import plan

    folder = tmp_path / "data" / "dioceses" / D / "parishes"
    folder.mkdir(parents=True)
    (folder / "live.md").write_text(parish_record())
    (folder / "gap.md").write_text(parish_record().replace(
        "parishes_online", "unsupported").replace("---\nNotes", GAP + "---\nNotes"))
    # No fetch_gap (validate refuses that): still never seeded, still waiting.
    (folder / "bare.md").write_text(parish_record().replace(
        "parishes_online", "unsupported"))
    (folder / "none.md").write_text(parish_record().replace(
        "parishes_online", "no_bulletin"))
    # No bulletin to wait for: its source seed is drafted outside seed Runs.
    (folder / "sourced.md").write_text(parish_record().replace(
        "parishes_online", "website_schedule"))
    assert plan.seedable_parishes(tmp_path, D) == ["live"]
    assert plan.fetch_gap_parishes(tmp_path, D) == ["bare", "gap"]
    # Flipping the provider and clearing the gap seeds it like any other.
    (folder / "gap.md").write_text(parish_record())
    assert plan.seedable_parishes(tmp_path, D) == ["gap", "live"]


def test_the_pr_says_which_fetch_gap_rows_go_live(tmp_path: Path) -> None:
    folder = tmp_path / "data" / "dioceses" / D / "parishes"
    folder.mkdir(parents=True)
    (folder / "kept.md").write_text(parish_record().replace(
        "parishes_online", "unsupported").replace("---\nNotes", GAP + "---\nNotes"))
    (folder / "live.md").write_text(parish_record().replace(
        "---\nNotes", GAP + "---\nNotes"))
    (folder / "new.md").write_text(parish_record().replace(
        "bulletin_provider: parishes_online\n", "").replace("---\nNotes", GAP + "---\nNotes"))
    [line] = report._fetch_gaps(tmp_path, D)
    assert line.startswith("- `solutio-file-403` (3): `kept`, `live` (live as parishes_online), "
                           "`new` (no bulletin_provider yet).")


def test_a_parish_waiting_on_a_collector_isnt_seeded_until_its_gap_is_cleared(env: Env) -> None:
    merged_map(env, ["a", "b"], env.now - timedelta(weeks=7))
    path = f"data/dioceses/{D}/parishes/g.md"
    gap = parish_record().replace("---\nNotes", GAP + "---\nNotes")
    env.commit_main({path: gap}, "g waits on a collector")
    env.ledger.add_run(diocese=D, kind=SEED, worktrees_dir=env.tmp / "wt", status=MERGED,
                       parishes=[])
    make_db(env.tmp / "parish_events.db", {"a": 2, "b": 2, "g": 0})
    d = env.dispatcher(seed_script)
    d.housekeeping.check_readiness()
    run = next(r for r in env.ledger.runs(PENDING) if r["kind"] == SEED)
    assert json.loads(run["parishes"]) == ["a", "b"]
    assert "1 wait on a collector" in run["notes"]
    assert not list((env.forge.folder / "issues").glob("*.json"))  # g isn't overdue
    env.commit_main({path: parish_record()}, "collector landed")
    r = readiness.assess(env.ledger, env.config, D, env.tmp / "parish_events.db", env.now,
                         repo=env.repo)
    assert r is not None and "g" in r.seedable and r.fetch_gaps == []


# ── Units ────────────────────────────────────────────────────────────────────
def test_usage_caps_and_weekly_pacing() -> None:
    config = Config(five_hour_cap=75, weekly_cap=70)
    account = Account("a", Path("/x"))
    resets = datetime(2026, 11, 7, tzinfo=UTC)
    at = resets - timedelta(days=7) + timedelta(hours=1)  # day 0 of the week: cap 10%
    s = standing(account, Usage(10, at + timedelta(hours=2), 9, resets), config, at)
    assert s.eligible and s.weekly_allowed == pytest.approx(10)
    s = standing(account, Usage(10, at + timedelta(hours=2), 11, resets), config, at)
    assert not s.eligible and s.eligible_at == resets - timedelta(days=6)  # tomorrow
    s = standing(account, Usage(80, at + timedelta(hours=2), 1, resets), config, at)
    assert not s.eligible and s.eligible_at == at + timedelta(hours=2) + RESET_GRACE
    late = resets - timedelta(hours=1)  # day 6: the full cap
    s = standing(account, Usage(0, late, 71, resets), config, late)
    assert not s.eligible and s.eligible_at == resets + RESET_GRACE
    rows = [standing(Account(n, Path("/x")), Usage(u, late, 10, resets), config, late)
            for n, u in (("a", 50), ("b", 20))]
    assert choose(rows).account.name == "b"
    assert choose(rows, only="a").account.name == "a"


def test_choose_prefers_the_account_resetting_soonest() -> None:
    config = Config(five_hour_cap=75, weekly_cap=100)
    at = datetime(2026, 11, 5, tzinfo=UTC)

    def row(name: str, five: float, week: float, resets_in: timedelta) -> Standing:
        return standing(Account(name, Path("/x")), Usage(five, at + timedelta(hours=2), week,
                                                         at + resets_in), config, at)

    # "b" has less headroom but resets first: its unused allowance would be lost.
    rows = [row("a", 0, 10, timedelta(days=3)), row("b", 60, 50, timedelta(hours=6))]
    assert choose(rows).account.name == "b"
    # An account over its caps is skipped however soon it resets.
    rows = [row("a", 0, 10, timedelta(days=3)), row("b", 80, 50, timedelta(hours=6))]
    assert choose(rows).account.name == "a"
    assert choose(rows, only="b") is None


@pytest.mark.parametrize("source", ["defaults", "repository"])
@pytest.mark.parametrize("day", range(1, 8))
def test_full_weekly_budget_is_paced_across_all_seven_days(
    source: str, day: int, tmp_path: Path,
) -> None:
    config = Config() if source == "defaults" else load_config(local_path=tmp_path / "absent.yaml")
    account = Account("a", Path("/x"))
    resets = datetime(2026, 11, 7, 3, 30, tzinfo=UTC)
    start = resets - timedelta(days=7)
    at = start + timedelta(days=day - 1)
    allowed = 100 * day / 7

    s = standing(account, Usage(0, at + timedelta(hours=5), allowed - 0.01, resets), config, at)
    assert s.weekly_allowed == pytest.approx(allowed)
    assert s.eligible

    s = standing(account, Usage(0, at + timedelta(hours=5), allowed, resets), config, at)
    assert not s.eligible
    # The last day waits for the reset itself, a little past it (RESET_GRACE).
    assert s.eligible_at == start + timedelta(days=day) + (RESET_GRACE if day == 7
                                                          else timedelta(0))

    if day > 1:
        # The new allowance becomes available exactly at the account's day boundary.
        before = at - timedelta(microseconds=1)
        s = standing(account, Usage(0, at + timedelta(hours=5), allowed - 0.01, resets),
                     config, before)
        assert not s.eligible
        assert s.eligible_at == at


def test_an_unused_usage_window_has_no_reset_time() -> None:
    at = datetime(2026, 11, 2, tzinfo=UTC)
    usage = parse_usage({"five_hour": {"utilization": 0, "resets_at": None},
                         "seven_day": {"utilization": None, "resets_at": None}}, at)
    assert usage.five_hour == 0 and usage.five_hour_resets == at + timedelta(hours=5)
    assert usage.seven_day_resets == at + timedelta(days=7)
    assert standing(Account("a", Path("/x")), usage, Config(), at).eligible


def test_a_job_needs_room_for_what_its_stage_is_expected_to_use() -> None:
    config = Config(five_hour_cap=85, weekly_cap=70)
    account = Account("a", Path("/x"))
    resets = datetime(2026, 11, 7, tzinfo=UTC)
    at = resets - timedelta(days=7) + timedelta(hours=1)  # day 0 of the week: cap 10%
    five_resets = at + timedelta(hours=2)
    survey, mapping = JobUsage(40, 3), JobUsage(10, 1)

    def s(five: float, week: float, need: JobUsage, when: datetime = at) -> Standing:
        return standing(account, Usage(five, five_resets, week, resets), config, when, need)

    assert s(74, 1, mapping).eligible and not s(75, 1, mapping).eligible
    assert s(44, 1, survey).eligible
    assert not s(50, 1, survey).eligible and s(50, 1, survey).eligible_at == five_resets + RESET_GRACE
    # The paced weekly cap counts the need too: room again tomorrow.
    assert not s(10, 7.5, survey).eligible
    assert s(10, 7.5, survey).eligible_at == resets - timedelta(days=6)
    # On the last day, a need that doesn't fit under the full cap waits for the reset.
    late = resets - timedelta(hours=1)
    assert s(10, 68, survey, late).eligible_at == resets + RESET_GRACE
    # A job needing the whole cap or more starts only from an unused window.
    assert s(0, 1, JobUsage(200, 0)).eligible and not s(1, 1, JobUsage(200, 0)).eligible
    # Jobs already running on an account count against it.
    config.accounts = [account, Account("b", Path("/y"))]
    rows = standings(config, lambda a: Usage(30, five_resets, 1, resets), at, survey,
                     {"b": JobUsage(20, 1)})
    assert [r.eligible for r in rows] == [True, False]


def test_the_repository_config_sets_every_agent_stages_usage(tmp_path: Path) -> None:
    config = load_config(local_path=tmp_path / "absent.yaml")
    for stage in ("survey", "survey-review", "map", "integrate", "reconcile", "seed",
                  "seed-review"):
        assert config.job_usage_for(stage).five_hour > 0, stage
    assert config.job_usage_for("survey").five_hour > config.job_usage_for("map").five_hour
    assert config.job_usage_for("pr") == JobUsage()


def test_a_survey_waits_for_more_room_than_a_map_job_would(env: Env) -> None:
    env.config.accounts = [Account("a", Path("/x"))]
    env.config.five_hour_cap = 85
    env.config.job_usage = {"survey": JobUsage(40, 0), "map": JobUsage(10, 0)}
    week = env.now + timedelta(days=3)
    usage = {"five_hour": 60.0}  # room for a map job (below 75), not a survey (below 45)
    d = env.dispatcher(map_script(), fetch_usage=lambda a: Usage(
        usage["five_hour"], env.now + timedelta(hours=1), 1, week))
    out = d.tick()
    assert out.action == "waiting" and "survey" in out.detail
    assert out.wait_until == env.now + timedelta(hours=1) + RESET_GRACE
    usage["five_hour"] = 44.0
    env.now += timedelta(hours=2)
    assert d.tick().action == "ran"


def test_a_job_that_waited_on_usage_merges_main_first(env: Env) -> None:
    env.config.accounts = [Account("a", Path("/x"))]
    week = env.now + timedelta(days=3)
    usage = {"five_hour": 90.0}
    d = env.dispatcher(map_script(), fetch_usage=lambda a: Usage(
        usage["five_hour"], env.now + timedelta(hours=1), 1, week))
    assert d.tick().action == "waiting"  # the survey, before its first attempt
    env.commit_main({"README.md": "new spec\n"}, "spec change")
    usage["five_hour"] = 1.0
    env.now += timedelta(hours=2)
    assert d.tick().action == "ran"
    assert (Path(map_run(env)["worktree"]) / "README.md").read_text() == "new spec\n"


def test_a_usage_limit_without_a_session_keeps_what_the_job_was_told(env: Env) -> None:
    class NoSession(StubWorker):
        """A worker whose session never started (the CLI died before its first message)."""

        def run(self, request: WorkerRequest) -> WorkerResult:
            result = super().run(request)
            result.session_id = None
            return result

    def surveying(req: WorkerRequest, attempt: int) -> StubAction:
        if attempt == 2:
            return StubAction(outcome=USAGE, resets_at=env.now + timedelta(hours=1))
        return StubAction(files=survey_files(), handoff=done())

    env.failing["diocese validate"] = 1  # attempt 1 is sent back
    d = env.dispatcher(map_script(survey=surveying))
    d.attempts.worker = env.worker = NoSession(map_script(survey=surveying))
    drive(d)
    env.now += timedelta(hours=2)
    drive(d)
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    prompts = [a["prompt"] for a in env.ledger.all(
        "SELECT prompt FROM attempt WHERE job_id = ? ORDER BY n", survey["id"])]
    assert len(prompts) == 3 and "failed on purpose" in prompts[2]


def test_accounts_out_of_headroom_wait(env: Env) -> None:
    env.config.accounts = [Account("a", Path("/x"))]
    resets = env.now + timedelta(hours=3)
    d = env.dispatcher(map_script(),
                       fetch_usage=lambda a: Usage(90, resets, 1, env.now + timedelta(days=3)))
    out = d.tick()
    assert out.action == "waiting" and out.wait_until == resets + RESET_GRACE
    env.ledger.set("override_caps", True)
    assert d.tick().action == "ran"


def test_playbook_appends_once_under_its_heading(tmp_path: Path) -> None:
    meta = tmp_path / "diocese.md"
    meta.write_text(META)
    assert playbook.append(meta, playbook.NEW_LESSONS, ["A  lesson", "B"]) == ["A lesson", "B"]
    assert playbook.append(meta, playbook.NEW_LESSONS, ["B", "C"]) == ["C"]
    assert playbook.bullets(meta, playbook.NEW_LESSONS) == ["A lesson", "B", "C"]
    text = meta.read_text()
    assert text.index("## New lessons") < text.index("## Rules settled")
    playbook.append(meta, playbook.PRECEDENTS, ["P"])
    assert text.index("## Log") > 0 and meta.read_text().index("## Seeding precedents") \
        < meta.read_text().index("## Log")
    # Bulletin publishers' bullet stays put.
    assert playbook.bullets(meta, playbook.PUBLISHERS) == ["Parishes Online prints most bulletins."]


def test_playbook_sections_skip_fenced_code(tmp_path: Path) -> None:
    meta = tmp_path / "diocese.md"
    meta.write_text(META.replace(
        "- Parishes Online prints most bulletins.\n",
        "- Parishes Online prints most bulletins.\n\n```bash\n# caps reset at midnight\n"
        "## not a heading\n```\n\n- Discover Mass caps downloads.\n"))
    assert playbook.bullets(meta, playbook.PUBLISHERS) == [
        "Parishes Online prints most bulletins.", "Discover Mass caps downloads."]
    playbook.append(meta, playbook.PUBLISHERS, ["Solutio needs the parish page."])
    assert playbook.bullets(meta, playbook.PUBLISHERS)[-1] == "Solutio needs the parish page."


def test_handoff_validation(tmp_path: Path) -> None:
    path = tmp_path / "h.json"
    path.write_text(json.dumps({"status": "done", "summary": "s", "extra": 1}))
    assert read_handoff(path, "map")[1]
    path.write_text(json.dumps({"status": "blocked", "summary": "s"}))
    assert "blocking flag" in read_handoff(path, "map")[1][0]
    path.write_text(json.dumps({"status": "done", "summary": "s", "verdict": "send_back"}))
    assert "problems" in read_handoff(path, "survey-review")[1][0]
    path.write_text(json.dumps({"status": "done", "summary": "s", "seeds": [
        {"parish": "p", "verdict": "approve", "answers": [
            {"slot": "s1", "choice": "edited", "basis": "judgment", "why": "w"}]}]}))
    assert "edited needs an entry" in read_handoff(path, "seed-review")[1][0]
    path.write_text(json.dumps({"status": "done", "summary": "s", "seeds": [
        {"parish": "p", "verdict": "approve", "answers": [
            {"slot": "s1", "choice": 0, "basis": "rule", "why": "w"}]}]}))
    assert not read_handoff(path, "seed-review")[1]  # a rule-covered question is answered
    path.write_text(json.dumps({"status": "blocked", "summary": "s", "seeds": [], "flags": [{
        "severity": "blocking", "scope": "parish", "subject": "p", "question": "q"}]}))
    assert "decides every question" in read_handoff(path, "seed-review")[1][0]
    path.write_text(json.dumps({"status": "done", "summary": "s", "settled": [
        {"flag": 1, "how": "merged"}, {"flag": 1, "how": "again"}]}))
    assert "settle each flag once" in read_handoff(path, "reconcile")[1][0]
    path.write_text(json.dumps({"status": "done", "summary": "s", "settled": [
        {"flag": 1, "how": "merged"}]}))
    assert not read_handoff(path, "reconcile")[1]
    assert read_handoff(path, "map")[1]  # only reconcile settles flags


def test_runs_take_their_branch_prefix(tmp_path: Path) -> None:
    ledger = Ledger(tmp_path / "ledger.db")
    stub = ledger.add_run(diocese=D, kind=MAP, worktrees_dir=tmp_path,
                          branch_prefix="factory-stub/")
    assert ledger.run(stub)["branch"] == f"factory-stub/{D}-map-1"
    real = ledger.add_run(diocese=D, kind=SEED, worktrees_dir=tmp_path)
    assert ledger.run(real)["branch"] == f"factory/{D}-seed-1"


def test_write_globs() -> None:
    globs = ["data/dioceses/testd/**", "data/seeds/st-ann.json"]
    assert in_scope("data/dioceses/testd/parishes/a.md", globs)
    assert in_scope("data/seeds/st-ann.json", globs)
    assert not in_scope("data/seeds/st-bede.json", globs)
    assert not in_scope("data/dioceses/other/diocese.md", globs)
    assert not in_scope("data/parishes.csv", globs)


def test_stage_specs_load_and_cover_every_stage() -> None:
    from pdf_extract.factory.spec import STAGES, load_stage

    for stage in STAGES:
        spec = load_stage(stage, ROOT)
        if spec.is_agent:
            assert (ROOT / spec.prompt).exists(), spec.prompt
            assert spec.writes and spec.model


def test_every_stage_with_bash_lists_grep() -> None:
    """Claude Code replaces Bash's `grep` with its bundled ugrep unless the Grep (or Glob)
    tool is on the launch list, and ugrep refuses common patterns such as
    `.{0,100}bulletin.{0,100}` ("exceeds complexity limits"). Listing Grep keeps GNU grep
    in Bash and gives workers the Grep tool too."""
    from pdf_extract.factory.spec import STAGES, load_stage

    for stage in STAGES:
        spec = load_stage(stage, ROOT)
        if "Bash" in spec.tools:
            assert "Grep" in spec.tools, stage


def test_stage_specs_accept_reads_and_deny(tmp_path: Path) -> None:
    from pdf_extract.factory.spec import load_stage

    (tmp_path / "factory" / "stages").mkdir(parents=True)
    (tmp_path / "factory" / "stages" / "map.yaml").write_text(
        "stage: map\nkind: agent\nreads: [data/dioceses/README.md#Fields]\n"
        "deny: [Bash(pnpm seed extract:*)]\n")
    loaded = load_stage("map", tmp_path)
    assert loaded.reads == ["data/dioceses/README.md#Fields"]
    assert loaded.deny == ["Bash(pnpm seed extract:*)"]
    (tmp_path / "factory" / "stages" / "map.yaml").write_text("stage: map\nkind: agent\n")
    assert load_stage("map", tmp_path).reads == [] and load_stage("map", tmp_path).deny == []


def test_deny_reaches_the_sdk_and_the_seed_cli(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    import sys
    import types

    from pdf_extract.__main__ import main
    from pdf_extract.factory.workers import SEED_REFUSE_ENV, SdkWorker
    from pdf_extract.seeding.cli import REFUSE_ENV

    seen: dict[str, Any] = {}
    sdk = types.ModuleType("claude_agent_sdk")
    for name in ("AssistantMessage", "RateLimitEvent", "ResultMessage", "SystemMessage",
                 "TextBlock", "ToolUseBlock"):
        setattr(sdk, name, type(name, (), {}))
    sdk.ClaudeAgentOptions = lambda **kw: kw

    async def query(prompt: str, options: dict[str, Any]):
        seen.update(options)
        return
        yield

    sdk.query = query
    monkeypatch.setitem(sys.modules, "claude_agent_sdk", sdk)
    spec = load_stage("seed-review", ROOT)
    request = WorkerRequest(1, "r", "002-seed-review", "seed-review", spec, tmp_path, None,
                            "go", "", {})
    SdkWorker().run(request)  # through the launcher's environment, as a real attempt
    assert set(spec.deny) <= set(seen["disallowed_tools"])
    assert seen["env"][SEED_REFUSE_ENV] == "approve"
    assert REFUSE_ENV == SEED_REFUSE_ENV

    # However it is spelled, the CLI refuses a denied command before touching anything.
    monkeypatch.setenv(REFUSE_ENV, seen["env"][SEED_REFUSE_ENV])
    assert main(["seed", "approve", "x", "--reviewer", "agent:r@abc"]) == 1
    assert "`seed approve` is refused" in capsys.readouterr().err


def test_the_committed_config_is_the_defaults(tmp_path: Path) -> None:
    assert load_config(ROOT / "factory" / "config.yaml", tmp_path / "none.yaml") == Config()


def test_inspect_shows_attempts_gates_and_reviews(env: Env) -> None:
    env.failing["diocese validate"] = 1
    d = env.dispatcher(map_script())
    drive(d)
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    r = report.inspect(env.ledger, report.find_job(env.ledger, f"{D}-map-1/001-survey"),
                       env.tmp / "runs")
    assert r["job"] == survey["id"] and len(r["attempts"]) == 2
    assert any(not g["passed"] for g in r["gates"])
    assert r["reviewed_by"][0]["verdict"] == "approve"
    assert "send_back" in report.text_inspect(r)
    assert metrics.cost(env.ledger, by_stage=True)["rows"]
    assert "testd-map-1" in report.text_status(report.status(env.ledger))


def test_stub_worker_ok_constant() -> None:
    assert OK == "ok"


# ── Quota readings (attribution and tokens: test_factory_metrics.py) ─────────
T0 = datetime(2026, 11, 2, 12, tzinfo=UTC)
FIVE_RESETS = T0 + timedelta(hours=4)
WEEK_RESETS = T0 + timedelta(days=3)


def test_raw_usage_is_kept_without_credentials(tmp_path: Path) -> None:
    body = {"five_hour": {"utilization": 22, "resets_at": "2026-11-02T16:00:00Z"},
            "seven_day": {"utilization": 28, "resets_at": "2026-11-05T16:00:00Z"},
            "seven_day_opus": {"utilization": 3, "resets_at": None},
            "extra_usage": {"is_enabled": False, "access_token": "tok-123"},
            "Authorization": "Bearer abc", "note": "Bearer xyz"}
    usage = parse_usage(body)
    ledger = Ledger(tmp_path / "l.db")
    ledger.add_usage("a", T0.isoformat(), usage, "periodic")
    raw = ledger.one("SELECT raw FROM usage")["raw"]
    assert "seven_day_opus" in raw and "is_enabled" in raw
    assert "tok-123" not in raw and "abc" not in raw and "xyz" not in raw
    # The plan: the login's, else local.yaml's.
    login = tmp_path / "acct"
    login.mkdir()
    (login / ".credentials.json").write_text(json.dumps({"claudeAiOauth": {
        "accessToken": "secret", "subscriptionType": "pro", "rateLimitTier": "default_pro"}}))
    assert account_plan(Account("a", login)) == "pro/default_pro"
    assert account_plan(Account("b", tmp_path / "none", "max")) == "max"
    local = tmp_path / "local.yaml"
    local.write_text("accounts: [{name: a, config_dir: /x, plan: pro}]\n"
                     "calibration_gap_seconds: 200\n")
    config = load_config(tmp_path / "missing.yaml", local)
    assert config.accounts[0].plan == "pro" and config.calibration_gap_seconds == 200
    assert config.quota_settle_seconds == 150


def test_a_timezone_must_be_a_real_zone(tmp_path: Path) -> None:
    local = tmp_path / "local.yaml"
    local.write_text("timezone: America/Chicago\n")
    assert load_config(tmp_path / "none.yaml", local).timezone == "America/Chicago"
    local.write_text("timezone: Eastern\n")
    with pytest.raises(FactoryError, match="timezone"):
        load_config(tmp_path / "none.yaml", local)


def test_an_old_ledger_gains_the_quota_columns(tmp_path: Path) -> None:
    path = tmp_path / "old.db"
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE usage (id INTEGER PRIMARY KEY, account TEXT NOT NULL, at TEXT "
                 "NOT NULL, five_hour REAL, five_hour_resets TEXT, seven_day REAL, "
                 "seven_day_resets TEXT)")
    conn.execute("INSERT INTO usage (account, at, five_hour) VALUES ('a', 'x', 1)")
    conn.commit()
    conn.close()
    ledger = Ledger(path)
    row = ledger.one("SELECT * FROM usage")
    assert row["source"] == "select" and row["attempt_id"] is None and row["raw"] is None
    Ledger(path)  # opening it again changes nothing
    assert ledger.one("SELECT COUNT(*) AS n FROM attempt_meta")["n"] == 0


class Meter:
    """A fake usage endpoint whose meter the stub workers move."""

    def __init__(self) -> None:
        self.five, self.week, self.fail = 10.0, 20.0, 0
        self.status: int | None = None  # the HTTP status a failing call reports
        self.retry_after: float | None = None  # and its Retry-After
        self.calls = 0

    def __call__(self, account: Account) -> Usage:
        self.calls += 1
        if self.fail:
            self.fail -= 1
            raise UsageError("endpoint down", status=self.status, retry_after=self.retry_after)
        return Usage(self.five, FIVE_RESETS, self.week, WEEK_RESETS,
                     raw={"five_hour": {"utilization": self.five}})


def metered(env: Env, gap: int = 0) -> tuple[Meter, Callable[..., Any]]:
    env.config.accounts = [Account("a", env.tmp / "acct", "pro")]
    env.config.calibration_gap_seconds = gap
    meter = Meter()

    def spend(points: float, minutes: float, then: StubAction, fail: int = 0):
        def stage(req: WorkerRequest, attempt: int) -> StubAction:
            meter.five += points
            env.now += timedelta(minutes=minutes)
            meter.fail = fail
            return then
        return stage
    return meter, spend


def quota_of(env: Env, attempt_id: int, window: str = "five_hour") -> Measure:
    an, spans = metrics.analysis(env.ledger)
    return an.measure(spans[attempt_id], window)


def test_readings_before_after_and_settled_are_linked_to_attempts(env: Env) -> None:
    meter, spend = metered(env)
    survey = StubAction(files=survey_files(), handoff=done("surveyed"), rate_limits=[{
        "type": "five_hour", "status": "allowed_warning", "utilization": 0.81,
        "resets_at": FIVE_RESETS.isoformat(), "raw": {"surpassedThreshold": 0.8}}],
        usage={"output_tokens": 50, "output_tokens_details": {"thinking_tokens": 20}},
        model_usage={"claude-opus-5-5": {"inputTokens": 3, "outputTokens": 50}})
    review = StubAction(handoff=done(verdict="approve"))
    d = env.dispatcher(map_script(survey=spend(5, 10, survey),
                                  **{"survey-review": spend(3, 2, review)}), fetch_usage=meter)
    seen = drive(d)
    assert not any(s.startswith("waiting") for s in seen)  # no gap: nothing waits
    rows = env.ledger.all("SELECT * FROM usage WHERE attempt_id IS NOT NULL ORDER BY id")
    assert [(r["attempt_id"], r["source"]) for r in rows][:3] == [
        (1, "before"), (1, "after"), (2, "before")]
    assert rows[0]["five_hour"] == 10 and rows[1]["five_hour"] == 15
    assert rows[2]["at"] == rows[1]["at"]  # the next job started at once
    first, second = quota_of(env, 1), quota_of(env, 2)
    assert first.label == second.label == SHARED and 1 in first.group and 2 in first.group
    env.now += timedelta(seconds=200)
    d.tick()
    last = env.ledger.one("SELECT MAX(id) AS id FROM attempt")["id"]
    settled = env.ledger.all("SELECT * FROM usage WHERE source = 'settled'")
    assert [r["attempt_id"] for r in settled] == [last]
    d.tick()
    assert len(env.ledger.all("SELECT * FROM usage WHERE source = 'settled'")) == 1
    first = quota_of(env, 1)
    assert (first.group_low, first.group_high) == (7, 9) and first.low == 4
    meta = metrics.attempt_meta(env.ledger, 1)
    assert meta["requested_model"] and meta["effort"] and meta["config_hash"]
    assert (meta["output_tokens"], meta["thinking_tokens"], meta["plan"]) == (50, 20, "pro")
    assert meta["work_units"] == 1 and meta["source"] == "live"
    r = report.inspect(env.ledger, report.find_job(env.ledger, f"{D}-map-1/001-survey"),
                       env.tmp / "runs")
    a = r["attempts"][0]
    assert a["rate_limits"]["events"] == 1 and a["rate_limits"]["last_utilization"] == 0.81
    assert a["quota"]["five_hour"]["label"] == SHARED
    text = report.text_inspect(r)
    assert "shared" in text and "utilization 0.81" in text and "before #" in text
    maps = [m for m in env.ledger.jobs(map_run(env)["id"], "map")]
    units = [metrics.attempt_meta(env.ledger, env.ledger.one(
        "SELECT id FROM attempt WHERE job_id = ?", m["id"])["id"])["work_units"] for m in maps]
    assert units == [1, 2]  # b2 (first_batch) has one entry, b1 two
    q = metrics.quota(env.ledger)
    row = next(x for x in q["rows"] if x["key"] == "survey")
    assert row["five_hour"]["samples"] == 0 and row["five_hour"]["uncertain"]["jobs"] == 1
    assert "diagnostic" in metrics.text_quota(q)
    assert metrics.quota(env.ledger, by="model", tz="America/New_York")["rows"]
    assert "5h shared" in metrics.text_recent(metrics.recent(env.ledger, "survey", 5))
    w = metrics.windows(env.ledger)
    assert any(x["window"] == "five_hour" and x["shared"] == 8 for x in w["windows"])


def test_a_calibration_gap_holds_the_next_job_for_a_settled_reading(env: Env) -> None:
    meter, spend = metered(env, gap=200)
    survey = StubAction(files=survey_files(), handoff=done("surveyed"))
    d = env.dispatcher(map_script(survey=spend(5, 10, survey)), fetch_usage=meter)
    out = drive(d)
    assert out[-1].startswith("waiting: calibration gap")
    assert len(env.ledger.all("SELECT * FROM attempt")) == 1
    env.now += timedelta(seconds=100)
    assert d.tick().action == "waiting"
    env.now += timedelta(seconds=100)
    assert d.tick().action == "ran"  # the settled reading first, then the next job
    settled = env.ledger.one("SELECT * FROM usage WHERE source = 'settled'")
    assert settled["attempt_id"] == 1 and settled["five_hour"] == 15
    m = quota_of(env, 1)
    assert (m.label, m.low, m.high) == (SETTLED, 4, 6)
    q = metrics.quota(env.ledger)
    row = next(x for x in q["rows"] if x["key"] == "survey")
    assert row["five_hour"]["samples"] == 1 and row["five_hour"]["per_unit"]["median"] == 5


def test_a_reading_from_before_the_account_settled_is_never_the_next_before(
        env: Env) -> None:
    """A periodic reading taken while the account settles, shared with the next job's
    usage check, would leave the attempt unsettled and the next one with no idle before."""
    settle = timedelta(seconds=env.config.quota_settle_seconds)
    meter, spend = metered(env, gap=env.config.quota_settle_seconds)
    survey = StubAction(files=survey_files(), handoff=done("surveyed"))
    d = env.dispatcher(map_script(survey=spend(5, 10, survey)), fetch_usage=meter)
    slept: list[float] = []

    def sleep(seconds: float) -> None:
        slept.append(seconds)
        env.now += timedelta(seconds=seconds)
    d.usage.sleep = sleep
    assert drive(d)[-1].startswith("waiting: calibration gap")
    finished = datetime.fromisoformat(
        env.ledger.one("SELECT finished_at FROM attempt WHERE id = 1")["finished_at"])
    env.now = finished + settle - timedelta(seconds=30)
    env.ledger.set("quota_sampled", None)
    assert d.tick().action == "waiting"  # a periodic reading, still in the gap
    env.now = finished + settle
    assert d.tick().action == "ran"
    assert slept == [30]  # the interval since the periodic reading, then a new one
    before = env.ledger.one("SELECT at FROM usage WHERE source = 'before' AND "
                            "attempt_id = 2")
    assert datetime.fromisoformat(before["at"]) >= finished + settle
    assert quota_of(env, 1).label == SETTLED


def test_a_failed_after_reading_does_not_stop_the_job(env: Env) -> None:
    meter, spend = metered(env)
    survey = StubAction(files=survey_files(), handoff=done("surveyed"))
    d = env.dispatcher(map_script(survey=spend(5, 10, survey, fail=1)), fetch_usage=meter)
    assert d.tick().action == "ran"
    assert env.ledger.get("paused") is None
    assert env.ledger.jobs(map_run(env)["id"], "survey")[0]["status"] == DONE
    assert not env.ledger.all("SELECT * FROM usage WHERE source = 'after'")
    assert quota_of(env, 1).label in (SHARED, MISSING)


def failing_usage_check(env: Env, status: int, fail: int = 1) -> Meter:
    """An endpoint failing the next job's usage check (the periodic reading already taken)."""
    meter, _ = metered(env)
    meter.fail, meter.status = fail, status
    env.ledger.set("quota_sampled", env.now.isoformat())
    return meter


COOLDOWN = timedelta(minutes=Config().usage_cooldown_minutes)


def cooldown(env: Env, account: str = "a") -> dict[str, str] | None:
    return (env.ledger.get(usage_mod.COOLDOWNS) or {}).get(account)


def test_a_usage_check_429_cools_down_then_retries_and_resumes(env: Env) -> None:
    meter = failing_usage_check(env, 429, 2)
    d = env.dispatcher(map_script(), fetch_usage=meter)
    first = d.tick()
    assert first.action == "waiting" and "cooldown" in first.detail
    assert first.wait_until == env.now + COOLDOWN
    assert env.ledger.get("paused") is None
    since = cooldown(env)["since"]
    status = report.text_status(report.status(env.ledger))
    assert "USAGE CHECK COOLDOWN, account a: endpoint down" in status
    assert f"next retry {first.wait_until.isoformat()[:16]}" in status
    # Nothing reads the endpoint during the cooldown.
    calls = meter.calls
    env.now += timedelta(minutes=29)
    assert d.tick().action == "waiting"
    assert meter.calls == calls
    # After 30 minutes it tries again; another 429 waits another 30 minutes.
    env.now += timedelta(minutes=1)
    second = d.tick()
    assert second.action == "waiting" and meter.calls == calls + 1
    assert second.wait_until == env.now + COOLDOWN
    assert cooldown(env)["since"] == since
    assert env.ledger.jobs(map_run(env)["id"], "survey")[0]["status"] != DONE
    # The next check succeeds: the cooldown clears and queued work resumes.
    env.now = second.wait_until
    assert d.tick().action == "ran"
    assert cooldown(env) is None
    assert env.ledger.jobs(map_run(env)["id"], "survey")[0]["status"] == DONE
    assert "COOLDOWN" not in report.text_status(report.status(env.ledger))


def test_a_429_waits_what_its_retry_after_says(env: Env) -> None:
    meter = failing_usage_check(env, 429, 1)
    meter.retry_after = 300
    d = env.dispatcher(map_script(), fetch_usage=meter)
    out = d.tick()
    assert out.action == "waiting" and out.wait_until == env.now + timedelta(seconds=300)
    env.now += timedelta(seconds=300)
    assert d.tick().action == "ran" and cooldown(env) is None
    # A Retry-After of 0 still waits the minimum interval between requests.
    meter.fail, meter.retry_after = 1, 0
    env.now += timedelta(minutes=5)
    usage = Poller(env.ledger, env.config, meter, env.clock)
    with pytest.raises(usage_mod.Cooldown) as caught:
        usage.read(env.config.accounts[0])
    assert caught.value.until == env.now + timedelta(
        seconds=env.config.usage_min_interval_seconds)


def two_accounts(env: Env) -> tuple[Meter, Meter, Callable[[Account], Usage]]:
    env.config.accounts = [Account("a", env.tmp / "a", "pro"), Account("b", env.tmp / "b")]
    a, b = Meter(), Meter()
    a.week = 10  # a resets with b but has more room: chosen first
    return a, b, lambda account: (a if account.name == "a" else b)(account)


def test_a_429_cools_down_only_its_account_and_the_others_keep_working(env: Env) -> None:
    a, b, fetch = two_accounts(env)
    env.ledger.set("quota_sampled", env.now.isoformat())
    a.fail, a.status = 1, 429
    d = env.dispatcher(map_script(), fetch_usage=fetch)
    assert d.tick().action == "ran"
    attempt = env.ledger.one("SELECT account FROM attempt WHERE id = 1")
    assert attempt["account"] == "b" and env.ledger.get("paused") is None
    assert cooldown(env, "a") is not None and cooldown(env, "b") is None
    status = report.text_status(report.status(env.ledger))
    assert "COOLDOWN, account a" in status and "COOLDOWN, account b" not in status
    # While a cools down nothing asks it, and b keeps taking jobs.
    calls = a.calls
    env.now += timedelta(minutes=5)
    assert d.tick().action == "ran" and a.calls == calls


def test_a_429_on_the_after_reading_cools_down_that_account(env: Env) -> None:
    """The 2026-11-02 stall: an after reading's 429 stopped every account for 30 minutes."""
    a, b, fetch = two_accounts(env)
    env.ledger.set("quota_sampled", env.now.isoformat())

    def survey(req: WorkerRequest, attempt: int) -> StubAction:
        env.now += timedelta(minutes=10)
        a.fail, a.status = 1, 429  # the after reading
        return StubAction(files=survey_files(), handoff=done("surveyed"))
    d = env.dispatcher(map_script(survey=survey), fetch_usage=fetch)
    assert d.tick().action == "ran"
    assert env.ledger.one("SELECT account FROM attempt WHERE id = 1")["account"] == "a"
    assert cooldown(env, "a") is not None
    # The review that follows goes to b at once.
    assert d.tick().action == "ran"
    assert env.ledger.one("SELECT account FROM attempt WHERE id = 2")["account"] == "b"


def test_readings_within_the_interval_are_shared_and_requests_spaced(env: Env) -> None:
    meter, _ = metered(env)
    account = env.config.accounts[0]
    slept: list[float] = []
    usage = Poller(env.ledger, env.config, meter, env.clock, sleep=slept.append)
    first = usage.read(account)
    env.now += timedelta(seconds=30)
    assert usage.read(account) is first and meter.calls == 1  # shared
    # Newer than the last reading: a reading that doesn't wait is too soon...
    with pytest.raises(usage_mod.TooSoon):
        usage.read(account, since=env.now, wait=False)
    # ...and one that waits sleeps out the interval first.
    usage.read(account, since=env.now)
    assert slept == [30] and meter.calls == 2
    env.now += timedelta(seconds=61)
    usage.read(account)
    assert meter.calls == 3 and slept == [30]


def test_a_reading_is_not_shared_once_a_window_has_reset(env: Env) -> None:
    """2026-11-03 21:40: a reading taken a moment before the five-hour reset said 100%, and
    was handed out again for the next minute, one more usage row a tick."""
    meter, _ = metered(env)
    account = env.config.accounts[0]
    slept: list[float] = []
    usage = Poller(env.ledger, env.config, meter, env.clock, sleep=slept.append)
    env.now = FIVE_RESETS - timedelta(seconds=1)
    first = usage.read(account)
    env.now = FIVE_RESETS + RESET_GRACE
    assert usage.read(account) is not first and meter.calls == 2
    gap = (RESET_GRACE + timedelta(seconds=1)).total_seconds()
    assert slept == [env.config.usage_min_interval_seconds - gap]  # requests stay spaced


def test_a_tick_asks_each_account_at_most_once(env: Env) -> None:
    """The periodic, settled and select readings of one tick share one request."""
    meter, spend = metered(env)
    survey = StubAction(files=survey_files(), handoff=done("surveyed"))
    d = env.dispatcher(map_script(survey=spend(5, 10, survey)), fetch_usage=meter)
    assert d.tick().action == "ran"  # periodic, select, and after 10 minutes on
    assert meter.calls == 2
    env.now += timedelta(seconds=env.config.quota_settle_seconds)
    env.ledger.set("quota_sampled", None)  # periodic due again, with the settled reading
    calls = meter.calls
    d.tick()
    assert meter.calls == calls + 1
    sources = [r["source"] for r in env.ledger.all(
        "SELECT source FROM usage WHERE id > 2 ORDER BY id")]
    assert {"settled", "periodic"} <= set(sources)


def test_after_a_usage_check_cooldown_the_caps_still_hold(env: Env) -> None:
    meter = failing_usage_check(env, 429, 1)
    d = env.dispatcher(map_script(), fetch_usage=meter)
    assert d.tick().action == "waiting"
    meter.five = env.config.five_hour_cap + 5  # over the 5-hour cap once it answers
    env.now += COOLDOWN
    out = d.tick()
    assert out.action == "waiting" and "no account has room" in out.detail
    assert cooldown(env) is None
    survey = env.ledger.jobs(map_run(env)["id"], "survey")[0]
    assert survey["status"] == WAITING_USAGE and not env.ledger.all("SELECT * FROM attempt")


def test_a_cooldown_never_lifts_the_owners_pause(env: Env) -> None:
    meter = failing_usage_check(env, 429, 1)
    d = env.dispatcher(map_script(), fetch_usage=meter)
    assert d.tick().action == "waiting"
    env.ledger.set("paused", {"reason": "paused by the owner", "at": "now"})
    env.now += COOLDOWN * 3
    calls = meter.calls
    out = d.tick()
    assert (out.action, out.detail) == ("paused", "paused by the owner")
    assert meter.calls == calls
    assert env.ledger.get("paused")["reason"] == "paused by the owner"


def test_resume_retries_the_usage_check_at_once(env: Env,
                                               monkeypatch: pytest.MonkeyPatch) -> None:
    import argparse

    from pdf_extract.factory import cli

    meter = failing_usage_check(env, 429)
    d = env.dispatcher(map_script(), fetch_usage=meter)
    assert d.tick().action == "waiting"
    monkeypatch.setattr(cli, "_ledger", lambda args: env.ledger)
    cli._resume(argparse.Namespace(override_caps=False))
    assert cooldown(env) is None
    env.now += timedelta(seconds=env.config.usage_min_interval_seconds)
    assert d.tick().action == "ran"


def test_other_usage_check_failures_still_pause(env: Env) -> None:
    meter = failing_usage_check(env, 500, 1)
    d = env.dispatcher(map_script(), fetch_usage=meter)
    assert d.tick().action == "paused"
    env.now += COOLDOWN * 3
    assert d.tick().action == "paused"
    assert cooldown(env) is None
    assert "endpoint down" in env.ledger.get("paused")["reason"]


def test_retry_after_reads_seconds_or_a_date() -> None:
    at = datetime(2026, 11, 3, 0, 25, tzinfo=UTC)
    assert usage_mod.retry_after({"Retry-After": "120"}, at) == 120
    assert usage_mod.retry_after({"Retry-After": "Tue, 03 Nov 2026 00:30:00 GMT"}, at) == 300
    assert usage_mod.retry_after({"Retry-After": "Tue, 03 Nov 2026 00:20:00 GMT"}, at) == 0
    assert usage_mod.retry_after({"Retry-After": "soon"}, at) is None
    assert usage_mod.retry_after({}, at) is None
    # Nothing a datetime can't add: "inf" is unreadable, and a week is the longest wait.
    assert usage_mod.retry_after({"Retry-After": "inf"}, at) is None
    assert usage_mod.retry_after({"Retry-After": "nan"}, at) is None
    week = usage_mod.WEEK.total_seconds()
    assert usage_mod.retry_after({"Retry-After": "1e300"}, at) == week
    assert usage_mod.retry_after({"Retry-After": "Fri, 31 Dec 9999 23:59:59 GMT"}, at) == week


def test_a_huge_retry_after_cools_down_without_crashing_the_tick(env: Env) -> None:
    meter = failing_usage_check(env, 429, 1)
    meter.retry_after = usage_mod.retry_after({"Retry-After": "1e300"})
    d = env.dispatcher(map_script(), fetch_usage=meter)
    out = d.tick()
    assert out.action == "waiting" and out.wait_until == env.now + usage_mod.WEEK


def test_a_pinned_job_waits_for_its_own_accounts_cooldown_only(
        env: Env, monkeypatch: pytest.MonkeyPatch) -> None:
    """Another account's calibration gap doesn't end the wait of a job pinned to one
    cooling down."""
    a, b, fetch = two_accounts(env)
    a.fail, a.status = 1, 429
    d = env.dispatcher(map_script(), fetch_usage=fetch)
    with pytest.raises(usage_mod.Cooldown) as caught:
        d.usage.read(env.config.accounts[0])
    monkeypatch.setattr(d.accounts, "_calibration_holds",
                        lambda: {"b": env.now + timedelta(minutes=1)})
    _, _, out = d.accounts.pick({"id": 0, "account": "a", "stage": "survey"})
    assert out is not None and out.action == "waiting"
    assert out.wait_until == caught.value.until


def test_fetch_usage_reports_the_http_status(tmp_path: Path,
                                            monkeypatch: pytest.MonkeyPatch) -> None:
    import urllib.error

    headers = Message()
    headers["Retry-After"] = "90"

    def too_many(request: Any, timeout: int) -> Any:
        raise urllib.error.HTTPError(usage_mod.USAGE_URL, 429, "Too Many Requests", headers,
                                     None)

    monkeypatch.setattr(usage_mod, "_token", lambda account: "t")
    monkeypatch.setattr(usage_mod.urllib.request, "urlopen", too_many)
    with pytest.raises(UsageError) as caught:
        usage_mod.fetch_usage(Account("second", tmp_path, "pro"))
    assert caught.value.status == 429 and caught.value.retry_after == 90
    assert str(caught.value) == ("second: usage endpoint failed: HTTP Error 429: "
                                 "Too Many Requests")


def test_a_calibration_gap_ends_the_wait_when_the_other_account_is_over_its_caps(
        env: Env) -> None:
    meter, spend = metered(env, gap=200)
    env.config.accounts.append(Account("b", env.tmp / "acct-b"))

    def fetch(account: Account) -> Usage:
        return meter(account) if account.name == "a" else Usage(
            99, FIVE_RESETS, 20, WEEK_RESETS)
    survey = StubAction(files=survey_files(), handoff=done("surveyed"))
    d = env.dispatcher(map_script(survey=spend(5, 10, survey)), fetch_usage=fetch)
    assert drive(d)[-1].startswith("waiting")
    waiting = env.ledger.one("SELECT wait_until FROM job WHERE status = ?", WAITING_USAGE)
    finished = env.ledger.one("SELECT finished_at FROM attempt WHERE id = 1")["finished_at"]
    # Account a is free once its gap ends, long before b's five-hour window resets.
    assert datetime.fromisoformat(waiting["wait_until"]) == \
        datetime.fromisoformat(finished) + timedelta(seconds=200)


def test_rate_limit_events_are_scrubbed_and_never_stop_the_attempt(
        env: Env, monkeypatch: pytest.MonkeyPatch) -> None:
    meter, spend = metered(env)
    event = {"type": "five_hour", "status": "allowed_warning", "utilization": 0.9,
             "raw": {"access_token": "tok-123", "surpassedThreshold": 0.8}}
    survey = StubAction(files=survey_files(), handoff=done("surveyed"),
                        rate_limits=[event, event])
    d = env.dispatcher(map_script(survey=spend(5, 10, survey)), fetch_usage=meter)
    real = env.ledger.add_rate_limit_event
    calls = []

    def flaky(*args: Any, **kwargs: Any) -> None:
        calls.append(1)
        if len(calls) == 1:
            raise sqlite3.OperationalError("database is locked")
        real(*args, **kwargs)
    monkeypatch.setattr(env.ledger, "add_rate_limit_event", flaky)
    assert d.tick().action == "ran"
    assert env.ledger.one("SELECT outcome FROM attempt WHERE id = 1")["outcome"] == OK
    rows = env.ledger.all("SELECT raw FROM rate_limit_event")
    assert len(rows) == 1 and "tok-123" not in rows[0]["raw"]
    assert "surpassedThreshold" in rows[0]["raw"]


def test_a_slow_after_reading_does_not_hold_up_the_gates(
        env: Env, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(readings_mod, "AFTER_READING_WAIT", 0.2)
    meter, spend = metered(env)
    release = threading.Event()

    def slow(account: Account) -> Usage:
        if threading.current_thread() is not threading.main_thread():  # the after reading
            release.wait(5)
        return meter(account)
    survey = StubAction(files=survey_files(), handoff=done("surveyed"))
    d = env.dispatcher(map_script(survey=spend(5, 10, survey)), fetch_usage=slow)
    started = time.monotonic()
    assert d.tick().action == "ran"
    assert time.monotonic() - started < 3
    release.set()
    assert env.ledger.jobs(map_run(env)["id"], "survey")[0]["status"] == DONE
    assert not env.ledger.all("SELECT * FROM usage WHERE source = 'after'")
