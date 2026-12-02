# The onboarding factory

Agents take a diocese from nothing to seeded parishes, with a person in the loop only to
merge PRs and answer GitHub issues. Each piece of work is a **job**, small enough for one
agent and run by a fresh worker. Code decides what runs next.

Each diocese goes through two Runs. A **map Run** finds every parish's bulletin and
promotes the diocese, so its parishes' bulletins are fetched (not yet shown). A **seed Run** starts once
those parishes have bulletins in the database, and seeds them. An agent reviewer answers
every open seed question and approves the seeds; the PR lists each decision so you can
change any before merging.

The code is `src/pdf_extract/factory/` (its `__init__.py` lists the modules); stage specs,
prompts, the queue and settings are in `factory/`. How quota is measured is in
[factory-quota.md](factory-quota.md).

## Vocabulary

| Term | Meaning |
|---|---|
| **Run** | One pass of one diocese through the pipeline, map or seed: one branch, one checkout, one PR. |
| **Stage** | A kind of work (`survey`, `map`, `seed`...), defined by its stage spec `factory/stages/<stage>.yaml` and prompt `factory/prompts/<stage>.md`. |
| **Job** | One run of a stage on one input ("map batch 3", "seed St. Paul"), named `<seq>-<stage>` in its Run (`wilmington-map-1/004-map`). |
| **Attempt** | One worker session on a job: the first, or a send-back, resume, continue, answer or (seeds) opinion. |
| **Worker** | A fresh Agent SDK session that runs one attempt and ends. It can't start other agents, commit or push. |
| **Gate** | A check the dispatcher runs after an attempt. The worker's own report is never enough. |
| **Handoff** | The JSON a worker writes at the end of its job (`handoff.py` has the schema). |
| **Flag** | A request for a decision, **blocking** (becomes an issue) or **advisory** (listed in the PR). |
| **Parked** | A parish set aside by a blocking flag while the rest of its Run carries on. |
| **Reviewer** | A stage that judges another's work without editing it (`survey-review`, `seed-review`). |
| **Playbook** | The sections of `diocese.md` later map jobs read: publishers, rules settled, new lessons. |
| **Precedent** | A seed question `seed-review` settled by judgment, kept in `diocese.md` so the rest of the diocese is decided alike. |
| **Dispatcher** | The long-running Python process that picks jobs, starts workers, runs gates and records everything in the ledger. |
| **Ledger** | `data/factory/factory.db` (SQLite): Runs, jobs, attempts, steps, gates, flags, readings, second opinions. |
| **Second opinion** | gpt-6-luna's blind reading of a parish's newest bulletins, which the dispatcher compares with its seed ([seed-second-opinion-plan.md](seed-second-opinion-plan.md)). |
| **Foreman** | The `foreman` skill you run by hand to review a job, a stage or a Run. |

## The pipeline

```
map Run   survey ─▶ survey-review ─▶ map × each batch ─▶ reconcile ─▶ promote ─▶ pr ─▶ you merge
                                    integrate when New lessons passes lessons_before_integrate,
                                    and once more before reconcile if any wait
seed Run  seed × each parish, a batch at a time ─▶ seed-review of a chunk ─▶ … ─▶ pr ─▶ you merge
          after the first batch, then once the chunk holds seed_review_questions open
          questions, at once after a redraft, and after the last batch
```

- **One job at a time.** When nothing runs, the dispatcher picks the active Run's next
  job; else a blocked Run whose issues are all answered; else a ready seed Run; else a
  map Run for the next diocese in `factory/queue.json`. Dioceses finish before new ones
  start. The stage order is code (`plan.py`), computed from the ledger and the Run's
  files, not queued ahead.
- **Jobs share work only through files and git**: records, seeds, `diocese.md`,
  `batches.json`, handoffs. A lead in a handoff goes to the job input of the batch it
  names. A lesson is appended to *New lessons* in `diocese.md`; `integrate` folds them
  into the playbook, keeps it near its target sizes, and lists each rule it merged or
  reworded, which the PR shows. Fixes across batches are advisory flags for `reconcile`.
- **Promote and pr are code**: promote runs `factory/stages/promote.yaml`'s commands;
  pr pushes, opens the PR and writes its summary from the ledger. A summary past GitHub's
  65,536-character limit continues in PR comments.
- **Seed Runs** use the map Run's batches: a parish's batch is the first one holding one
  of its churches' roster refs. Parishes are drafted a batch at a time, in plan order.
  At the end of a batch, `seed-review` takes every parish drafted and not reviewed since
  its last job (a chunk of one batch or a few in a row) when: the batch is the first (so
  the diocese has precedents early); the chunk's seeds hold `seed_review_questions` open
  questions together (`pnpm seed status`'s count; a ready seed adds none but is still
  reviewed); one of them is a redraft after a send-back; or nothing is left to draft.
  A review's fixed cost buys few answers from one small batch, and a whole diocese is
  too many questions for one session. Each drafter's input carries the diocese's
  *Seeding precedents* so far, to lean on and cite. A parish is ready once the database has
  `seed_ready_bulletins` of its bulletins (counted daily after `pnpm data:pull`);
  `no_bulletin` and `unsupported` parishes and any with a `fetch_gap` aren't counted. The
  first seed Run starts once `seed_first_run_share` of the diocese is ready, or
  `seed_follow_up_weeks` after the map Run merged with whatever is ready. A follow-up
  seeds the rest when they are all ready or at that deadline, and each parish still not
  ready then gets an issue.
- **The second opinion.** When a seed Run starts, the dispatcher asks gpt-6-luna to read
  each parish's newest `opinion_max_bulletins` bulletins blind, in the background
  (`opinion_workers` calls at once; `opinions.py`). Replies wait in the ledger, which
  workers can't see. When a seed job's gates pass, the dispatcher waits for its parish's
  (up to `opinion_timeout_minutes`), asking again on the drafter's own bulletins if it
  read a newer one, writes it into the seed file as `second_opinion` and compares. No
  differences: the job commits. Differences: the same session gets an `opinion` prompt
  (not a send-back) to change, ask or keep each with a cited page (R4), and `seed check`
  fails until each is resolved. seed-review checks every kept one against its page. If
  luna can't be reached, the seed goes on without and the PR says so; a seed is never
  blocked on it. Seed workers hold no model keys: the dispatcher makes the call, with
  the `.env`'s `OPENAI_API_KEY`.
- **After the PR opens** the Run doesn't change. A parked parish answered later goes to a
  small follow-up Run of the same kind (`map → promote → pr` or `seed → seed-review →
  pr`) once the PR is merged.

## A job

1. **Merge main.** At the start of each stage, if `origin/main` has moved, the dispatcher
   merges it into the Run branch, then loads the stage spec, so a job always runs with
   the spec and prompt of one commit. A job taking up the owner's answer merges main
   too, even mid-stage, since an answer often rests on a fix just merged (unless the
   job's checkout has uncommitted work). A conflict blocks the Run, except in
   `parishes.csv` and `churches.csv`, where main's side wins and promote runs again.
2. **Choose an account** under its caps (below).
3. **Start the worker** on the Run's checkout, on the host or in a sandbox (below). The stage prompt is appended to Claude
   Code's system prompt; the first message is built in code (`render.py`): the folders,
   write boundaries, gates, the files in `reads:`, the handoff path and schema, then the
   stage's input. `pnpm factory prompt <stage>` previews it with sizes. Claude Code's
   memory, commit attribution and `AGENTS.md` are off for workers (`WORKER_SETTINGS`).
4. **Gate it**: the handoff exists and parses; every changed path matches the spec's
   `writes` (out-of-scope changes are reverted, and a sandboxed worker's changes that
   weren't brought back fail it the same way); HEAD didn't move; then the spec's gates.
5. **Then:**
   - all pass: commit with a `Factory-Job` trailer, push, act on the handoff (leads,
     lessons, verdicts, flags), and the next job follows. A seed job first gets its
     second opinion revealed and compared (above), which may give its session an
     `opinion` attempt;
   - a gate fails or a reviewer sends it back: the same session gets the problems, up to
     `max_send_backs`; then a seed parks its parish and anything else blocks the Run;
   - a usage limit: the job waits for the reset and resumes its session;
   - a crash: it resumes, or a fresh worker gets the files and what it was told; the
     Run blocks after `max_crashes`;
   - a session ending early (turns, minutes): "continue" `max_continues` times, then a
     seed parks its parish and anything else blocks the Run;
   - the sandbox failing to start it (`sandbox`): no worker ran, so it isn't a crash; the
     job tries again every `sandbox_retry_minutes`, and the Run blocks after
     `max_sandbox_failures` in a row.

   Each step after the gates is recorded as it completes, so a restarted dispatcher
   doesn't commit or append twice. At startup it removes any worker container left
   behind, and a job still `running` counts as a crash.

Reviewers write only their handoff; the dispatcher acts on it. `survey-review`'s accepted
rules go into *Rules settled*. `seed-review` answers every open question by a rule, a
precedent or its own judgment, and the dispatcher runs `pnpm seed approve` with those
answers; judgment answers become precedents. It sends a seed back only for an error an
answer can't fix.

## What needs you

- **Issues.** A blocking flag becomes an issue labelled `factory`, `run:<diocese>` and
  `stage:<stage>`. Answer by commenting and closing it: your last comment is the answer,
  `/accept` takes the issue's suggestion (text after it is added), and closing without a
  comment reopens it. Only your login's comments count. Issues are polled every
  `issue_poll_minutes`.
- **PRs.** A map Run's PR lists coverage, open records, fetch gaps, advisory and settled
  flags, parked parishes, the playbook's sizes and every rule `integrate` changed. A seed
  Run's lists every decision `seed-review` made, answers against the drafter's lean
  first, then the second opinion: a table (parishes, differences, changed, asked, kept,
  cost), each difference the drafter kept against luna, and the seeds that had none. Fix what's wrong, then **merge with a merge commit** so main keeps the Run's
  history. Merged Runs are noticed after the next fetch, and their checkouts and sandbox
  workspaces removed.
- **Rules stay yours.** The factory never edits `rules.md`; turning a precedent or a
  decision into a rule is your own PR.
- **Reviews.** The `foreman` skill starts from `pnpm factory inspect <job>` and suggests
  changes to the stage spec; it changes nothing unless you ask.

## Workers and the sandbox

The design, and what was verified live, are in
[factory-sandbox-plan.md](factory-sandbox-plan.md) and
[factory-sandbox-validation.md](factory-sandbox-validation.md).

- **Checkouts.** The dispatcher works in its own clone, and each Run in a standalone
  clone on its branch with its own database copy and `.venv`. None shares git metadata
  with your checkout or with each other.
- **The boundary is the CLI.** The Agent SDK stays in the dispatcher and starts
  `factory/sandbox/claude-in-box` as its CLI, which starts the real CLI on the host or in
  a container and keeps only the environment the dispatcher names. The dispatcher's
  `ClaudeAgentOptions` must never set `hooks`, `can_use_tool` or in-process MCP servers,
  which would run tools outside the sandbox; a test checks it.
- **Environment.** A worker gets no `.env` keys but its stage's `secrets:`, no GitHub,
  Cloudflare or SSH, and its own Xvfb. `pnpm factory` reads `.env` into a dict, not its
  own environment; gate commands, and the dispatcher's `seed approve`, get its
  environment without secrets plus the stage's `gate_secrets:`.
- **Timezone.** The dispatcher sets `TZ` to `timezone` in `factory/config.yaml`
  (default `America/New_York`) for itself, its gates and setup commands, and passes the
  same `TZ` to every worker, host or sandboxed. A container would otherwise be in UTC,
  so after 7 p.m. Eastern a worker's "today" was its gates' tomorrow and dated evidence
  failed validation as "in the future".
- **`worker_backend: sandbox`** runs each attempt in a fresh rootless Podman container: no
  capabilities, a read-only root, memory, CPU and process limits, and an internal network
  whose only way out is an egress proxy (smokescreen) that refuses private, host and
  metadata addresses. The worker edits a private copy of the Run's files
  (`data/factory/sandbox/<run>/work`, no `.git`), its tools read-only. Afterwards the
  dispatcher copies back only ordinary files inside `writes`; links, `.git` paths, files
  over 50 MB and more than 2,000 files are refused and recorded on the attempt. Sessions
  are per Run, in `data/factory/sessions/<run>/`. The image is built from `origin/main`'s
  `factory/sandbox/Containerfile` and lockfiles, so a Run can't change what its workers
  run in. Its build fails if any tool in the Containerfile's `REQUIRED_TOOLS` (`jq`,
  `file`, poppler, `pnpm`, `claude`, `uv` and the rest) or the zone data is missing;
  add a tool a worker needs there and to the `apt-get install` line. If Podman, the image or the proxy fails, the attempt ends as `sandbox`; it
  never runs on the host instead. The container has no DNS of its own: anything that
  looks a host up itself fails for every host. `probe url` (and `audit --fetch`) ask the
  proxy instead, and call a site `DEAD-DNS` only when the proxy's resolver says the name
  doesn't exist; a destination the proxy refuses is `PROXY-REFUSED`, a sandbox limit.
  `factory/sandbox/smoke-worker.py` checks both.
- **`grep` in Bash.** Claude Code replaces Bash's `grep` with its bundled ugrep unless
  the Grep or Glob tool is on the launch list, and ugrep refuses common patterns such as
  `.{0,100}bulletin.{0,100}` ("exceeds complexity limits"). So every stage with `Bash`
  also lists `Grep` (a test enforces it), and Bash's `grep` is GNU grep.
  `validate-live.py` checks it in a real worker.
- **`worker_backend: host`** (the default until the live checks pass) runs the CLI on the
  host. `pnpm factory status` says so.
- **Login and permissions.** Host workers use the account's config folder and auto mode.
  Sandboxed workers use the account's `claude setup-token` token (`worker_token_file:`),
  which never refreshes, so a worker can't rotate the login the dispatcher reads usage
  with; they bypass permission checks, since the container, proxy, deny rules and the
  copy-back enforce their boundaries.

## Usage and accounts

Each account is a Claude Code config directory signed in with `claude /login`; workers
use that subscription, not an API key. Before each attempt the dispatcher reads every
account's usage from the endpoint Claude Code uses. An account can take a job only if its
usage plus what the job is expected to use stays below `five_hour_cap` and below the paced
weekly cap, `weekly_cap × (days into the week + 1) ÷ 7`.

What a job is expected to use is its stage's `job_usage` in `factory/config.yaml`, points
of each window set from past jobs, so a survey needs much more room than a map batch.
Jobs already running on the account add their own `job_usage`, so jobs in parallel don't
count the same room twice. A job expected to use the whole cap or more starts only from
an unused window. The estimate only decides when a job starts: one that runs past the
cap is not stopped.

The job goes to the eligible account whose weekly window resets soonest, and stays on
it, since its session can only be resumed there. With none eligible, it waits for the
soonest one, looking again 15 seconds after a window's reset (the endpoint's reset times
move by a second or so). A failing usage check (an expired login that `claude auth status` can't
refresh, say) pauses the factory: fix it, then `pnpm factory resume`.

Every reading, the usage check's and the quota readings', goes through one poller
(`usage.Poller`). It asks an account's endpoint at most once per
`usage_min_interval_seconds` (60) and hands a reading that recent to whoever asks next,
unless one of its windows has reset since,
so a tick's periodic, settled and select readings, or one attempt's after reading and the
next one's before, are one request. A 429 cools down only the account it came from, for
as long as its `Retry-After` says (at least the interval), or `usage_cooldown_minutes`
without one; meanwhile the other accounts keep taking jobs, and a job pinned to the
cooling account, or with no other account, waits for the cooldown to end. `status` shows
each account's cooldown and its next try, and `resume` clears them all. `pnpm factory resume --override-caps` ignores
the caps until the next pause or resume; a worker's rate-limit error still makes its job
wait.

## Where a change goes, and when it takes effect

| You want to change… | It goes in | Takes effect |
|---|---|---|
| What one stage is told to do | `factory/prompts/<s>.md` | next stage start after merge to main |
| Model, effort, tools, limits, write scope, required reads, denied commands | `factory/stages/<s>.yaml` | same |
| How to research a diocese or seed a parish (shared with your sessions) | the skill | same |
| Record formats and field rules | `data/dioceses/README.md` | same |
| The queue | `factory/queue.json` | next fetch after merge |
| A number: caps, retries, send-backs, lesson threshold, cooldowns | `factory/config.yaml` | pull `~/carlo-factory`, restart |
| What a stage's first message or resume prompts say | `render.py` | pull, restart |
| What happens to a stage's output | `engine.py` (or the stage's module, once it has one) | pull, restart |
| The stage order, or a new stage | `plan.py` (+ spec, prompt) | pull, restart |
| Retry, crash, gate or resume mechanics | `engine.py`, `attempts.py` | pull, restart |
| How quota and tokens are measured | `metrics/` | pull, restart |

The first four reach a Run when it merges main, the queue is read from `origin/main`
after each fetch, and the rest take effect when the dispatcher restarts.
Every change lands mid-Run, so:

- **Deploying Python:** `pnpm factory pause`, wait for the running job, merge, pull
  `~/carlo-factory`, restart the service, `pnpm factory resume`. Pausing first matters
  when a PR changes both Python and `factory/` files.
- **A new stage spec key** is added to `StageSpec` (defaulting to today's behaviour) in
  an earlier PR, deployed, than the first spec that uses it: a Run merges main before
  the dispatcher restarts, and an unknown key stops its stages loading.
- **No `factory/` file moves**: a Run worktree that hasn't merged the move would fail.

## Running it

1. Make the dispatcher its own clone: `git clone <origin url> ~/carlo-factory`, and run
   `pnpm factory` from there. Its ledger, transcripts and Run checkouts live in its
   `data/factory/` (gitignored, on the Linux filesystem). A checkout made earlier as a
   linked worktree: stop the dispatcher, then `pnpm factory clones --apply` turns it and
   its Run worktrees into standalone clones in place.
2. `uv sync --group dev --group factory`, `pnpm data:pull`, R2 keys that can write in
   `.env` for the nightly ledger backup (which leaves out second opinions not yet
   revealed), and `OPENAI_API_KEY` for the second opinions.
3. Sign each account in: `CLAUDE_CONFIG_DIR=<dir> claude /login`. List them, your GitHub
   login and any paths in `data/factory/local.yaml` (`factory/local.example.yaml`). `gh`
   must be signed in.
4. Try it without usage: `pnpm factory run --stub scenario.json` plays canned workers
   with its own ledger, worktrees, issues and PRs under `data/factory/stub/`, branches
   `factory-stub/<run>`, and no pushes. `--stub` on the other commands reads that ledger.
5. To sandbox workers: `sudo apt install podman` (rootless; check `podman info` as
   yourself). For each account, `CLAUDE_CONFIG_DIR=<dir> claude setup-token`, save the
   token to a file only you can read (`chmod 600`) and name it as that account's
   `worker_token_file:`. Then set `worker_backend: sandbox`. The first attempt builds the
   worker image and starts the egress proxy.
6. Start it: `pnpm factory run`, or the systemd unit `factory/carlo-factory.service`.

```
pnpm factory status                      Runs, the running job, usage, what waits on you
pnpm factory queue                       dioceses waiting for a map Run
pnpm factory pause [REASON] | resume     stop or start taking jobs
pnpm factory retry <job>                 run a blocked or failed job again
pnpm factory inspect <job> [--prompt]    everything about a job, for a foreman review
pnpm factory inspect --stage S --last N  a stage's recent jobs with their quota
pnpm factory prompt <stage> [--run R]    what the stage's next job would be given
pnpm factory quota [--by K] [--windows]  quota points per unit of work (factory-quota.md)
pnpm factory cost [--stage]              API-price dollars by Run or stage: a diagnostic
pnpm factory backup                      back the ledger up to R2 now
pnpm factory clones [--apply]            linked worktrees to turn into standalone clones
```

## Not built yet

- A dashboard; until then, `pnpm factory status`.
- Feeding the second opinion's readings anywhere else (update mode, the labeler), and
  dropping a bulletin to stay under the long-context price.
- Sandbox next steps: make `sandbox` the default once the live checks pass, and refuse
  `host` for real Runs unless `allow_host_workers: true`; a scoped read-only R2 token for
  seed stages (they hold no model keys); gVisor or a microVM if host-kernel exploits
  become a concern.
- Several Runs or workers at once.
- An agent that tries to settle a blocking flag before it becomes an issue.
- Recording your corrections to reviewer decisions, and auto-merge once they're rare.
- Replay evals, to show a spec change helped.
