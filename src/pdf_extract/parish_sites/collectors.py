"""Ways a bulletin page offers its PDFs, each a named collector.

A collector reads the bulletin page (or one page it links) and returns the
PDFs it finds there as candidates. The resolver runs them in COLLECTORS order,
handing each what the ones before it found; a collector returns nothing
unless it has something better, so each only matters on the sites the ones
before it could not read. A `final` collector's find ends the search. A
parish's fetch recipe can name the one collector its site needs.

To teach the resolver a new kind of site, add a collector here, rather than a
branch inside another one, and record the site for tests/test_fetch_replay.py.
"""

from __future__ import annotations

import logging
import re
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from datetime import date
from html.parser import HTMLParser
from typing import cast
from urllib.parse import urljoin, urlparse

from pdf_extract.browser import (
    PageLike,
    anchor_text,
    goto_with_retry,
    wait_for_selector_quietly,
)
from pdf_extract.parish_sites.choose import (
    FALLBACK_MAX_AGE_DAYS,
    Candidate,
    is_convincing,
    is_current,
)
from pdf_extract.parish_sites.dates import parse_date, parse_date_from_texts
from pdf_extract.parish_sites.links import (
    FLIPBOOK_HOSTS,
    GOOGLE_DRIVE_FILE_DOWNLOAD_URL_TEMPLATE,
    GOOGLE_DRIVE_FILE_VIEW_URL_TEMPLATE,
    HTML_PDF_URL_PATTERN,
    PDF_EMBEDDER_VIEWER_CLASS,
    decoded_base64_json,
    document_download_url,
    google_drive_folder_id,
    is_image_url,
    is_publisher_listing,
    unwrap_pdf_viewer_url,
)

LOGGER = logging.getLogger(__name__)


class NoBulletin(ValueError):
    """The page offers no bulletin a collector can read."""


@dataclass
class BulletinPage:
    """The bulletin page a resolver is reading, and the browser tab it is in.

    Collectors that open another page (a post, a flipbook) leave the tab
    there; `return_here` brings it back before the next collector reads.
    """

    page: PageLike
    requested_url: str
    reference_date: date
    matches: Callable[[str], bool] | None = None
    """An optional recipe constraint, applied before collection completeness checks."""
    url: str = field(init=False, default="")

    def load(self) -> None:
        goto_with_retry(page=self.page, page_url=self.requested_url)
        # A Drive folder is built by script; its collector waits for its rows.
        if google_drive_folder_id(self.requested_url) is None:
            wait_for_selector_quietly(
                page=self.page, selector="a[href]", state="attached",
                source_label=self.requested_url,
            )
        self.url = self.page.url or self.requested_url

    def return_here(self) -> None:
        if (self.page.url or self.requested_url) != self.url:
            goto_with_retry(page=self.page, page_url=self.requested_url)


@dataclass(frozen=True)
class Collector:
    name: str
    collect: Callable[[BulletinPage, list[Candidate]], list[Candidate]]
    """Candidates on the page, given those the collectors before it found."""
    final: bool = False
    """When it finds anything, no later collector runs."""
    automatic: bool = True
    """Tried on a site without a recipe. One that is not runs only when a
    parish's recipe names it: it reads what most sites have for other uses."""


# ── Shared reading ──────────────────────────────────────────────────────────

_BULLETIN_TITLE_RE = re.compile(
    r"(?:(?:this week'?s|weekly|current|latest|parish|sunday)\s+)?bulletin"
)
_CURRENT_BULLETIN_TITLE_RE = re.compile(r"(?:this week'?s|current|latest)\s+bulletin")


def page_pdf_candidates(
    *, page: PageLike, base_url: str, reference_date: date,
    matches: Callable[[str], bool] | None = None,
) -> list[Candidate]:
    """Every PDF the page in the tab offers: its links, else its markup."""
    base_url = document_base_url(_rendered_html(page), base_url)
    candidates: list[Candidate] = []
    for anchor in page.query_selector_all("a[href]"):
        href = anchor.get_attribute("href")
        if not isinstance(href, str):
            continue
        absolute_href = unwrap_pdf_viewer_url(urljoin(base_url, href))
        fetch_url: str | None = absolute_href
        if ".pdf" not in absolute_href.lower() or is_publisher_listing(absolute_href):
            fetch_url = document_download_url(absolute_href)
            if fetch_url is None:
                continue
        if matches is not None and not matches(absolute_href):
            continue
        text = anchor_text(anchor)
        candidates.append(
            Candidate(
                source_url=absolute_href,
                fetch_url=fetch_url,
                parsed_date=parse_date_from_texts([text, href, absolute_href], reference_date),
                labelled="bulletin" in f"{text} {absolute_href}".lower(),
                titled_bulletin=bool(_BULLETIN_TITLE_RE.fullmatch(text.strip().lower())),
                titled_current=bool(
                    _CURRENT_BULLETIN_TITLE_RE.fullmatch(text.strip().lower())
                ),
            )
        )
    if any(c.parsed_date is None for c in candidates):
        rendered = _rendered_html(page)
        candidates = _dated_by_card(rendered, base_url=base_url,
                                    reference_date=reference_date, candidates=candidates)
        candidates = _dated_by_image(rendered, base_url=base_url,
                                     reference_date=reference_date, candidates=candidates)
    if is_convincing(candidates, reference_date):
        return candidates

    # Some WordPress parish sites embed PDFs through script-based viewers (e.g.
    # the DFlip / 3D FlipBook plugin on elmiracatholic.org) which inject the
    # PDF URL as JSON inside a <script> tag rather than a plain <a href="..pdf">,
    # or link a whole block to it by script (Divi). Scan the rendered HTML when
    # the page's links are no bulletin, after those links.
    html = _rendered_html(page)
    linked = {c.source_url for c in candidates}
    candidates += [
        c for c in _pdf_candidates_in_html(html, base_url=base_url, reference_date=reference_date)
        if c.source_url not in linked and (matches is None or matches(c.source_url))
    ]
    # Cards a repeater rendered after its links were read (St. Joseph the
    # Worker, Frackville) date their PDFs from this later look at the page.
    candidates = _dated_by_card(
        html, base_url=base_url, reference_date=reference_date, candidates=candidates,
    )
    if candidates or PDF_EMBEDDER_VIEWER_CLASS not in html:
        return candidates

    # The PDF Embedder plugin replaces its <a href="...pdf"> with a viewer once
    # its script runs, leaving the PDF's address only in the page as served.
    try:
        source = page.request.get(page.url or base_url).text()
    except Exception as exc:
        LOGGER.info("Could not read the served page %s: %s", page.url or base_url, exc)
        return []
    return [c for c in _pdf_candidates_in_html(
        source, base_url=base_url, reference_date=reference_date,
    ) if matches is None or matches(c.source_url)]


class _ListItemReader(HTMLParser):
    """Each `role="listitem"` element's text pieces and the links inside it."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.items: list[tuple[list[str], list[str]]] = []
        self._open: list[tuple[int, int]] = []  # open listitems: (depth, index in items)
        self._depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in _VOID_TAGS:
            self.handle_startendtag(tag, attrs)
            return
        self._depth += 1
        values = dict(attrs)
        if values.get("role") == "listitem":
            self._open.append((self._depth, len(self.items)))
            self.items.append(([], []))
        if tag == "a" and self._open and values.get("href"):
            self.items[self._open[-1][1]][1].append(values["href"] or "")

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        return None

    def handle_endtag(self, tag: str) -> None:
        if tag in _VOID_TAGS:
            return
        if self._open and self._open[-1][0] == self._depth:
            self._open.pop()
        self._depth = max(0, self._depth - 1)

    def handle_data(self, data: str) -> None:
        if self._open and data.strip():
            self.items[self._open[-1][1]][0].append(data.strip())


_VOID_TAGS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
    "param", "source", "track", "wbr",
})


_BASE_HREF_RE = re.compile(r"""<base\b[^>]*?\bhref\s*=\s*["']([^"']+)["']""", re.IGNORECASE)


def document_base_url(html: str, page_url: str) -> str:
    """The URL a page's relative links resolve against: its `<base href>`, else the page.

    stjohneverettpa.org serves its bulletins at /Bulletins/ with links like
    `gallery/Bulletin October 18 2026.pdf` under `<base href="http://stjohneverettpa.org/">`,
    so the files are at /gallery/, not /Bulletins/gallery/.
    """
    match = _BASE_HREF_RE.search(html)
    return urljoin(page_url, match.group(1).strip()) if match else page_url


def _rendered_html(page: PageLike) -> str:
    try:
        return page.content()
    except Exception:
        return ""


def _dated_by_card(
    html: str, *, base_url: str, reference_date: date, candidates: list[Candidate],
) -> list[Candidate]:
    """Date undated PDF links by the one date written in their card.

    Wix repeaters list each issue as a card (`role="listitem"`): a date, the
    Sunday's name and a "View" button linking a hash-named PDF (St. Charles
    Borromeo, Ashland). The link alone is undated, so a header PDF listed first
    ("Coat of Arms") was picked. A card naming more than one date is left alone.
    """
    if 'role="listitem"' not in html or all(c.parsed_date for c in candidates):
        return candidates
    reader = _ListItemReader()
    reader.feed(html)
    reader.close()
    card_dates: dict[str, date] = {}
    for texts, hrefs in reader.items:
        dates = {d for d in (parse_date(t, reference_date) for t in texts) if d is not None}
        if len(dates) != 1:
            continue
        (card_date,) = dates
        for href in hrefs:
            card_dates.setdefault(unwrap_pdf_viewer_url(urljoin(base_url, href)), card_date)
    return [
        replace(c, parsed_date=card_dates[c.source_url])
        if c.parsed_date is None and c.source_url in card_dates else c
        for c in candidates
    ]


class _LinkedImageReader(HTMLParser):
    """The `alt` texts of the images inside each link, by the link's href."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.alts: dict[str, list[str]] = {}
        self._href: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "a":
            self._href = values.get("href")
        elif tag == "img" and self._href and values.get("alt"):
            self.alts.setdefault(self._href, []).append(values["alt"] or "")

    def handle_endtag(self, tag: str) -> None:
        if tag == "a":
            self._href = None


def _dated_by_image(
    html: str, *, base_url: str, reference_date: date, candidates: list[Candidate],
) -> list[Candidate]:
    """Date undated PDF links by the one date in the `alt` of the images they wrap.

    Church of the Resurrection, Sunnyvale (Wix) links each issue's cover picture,
    "Bulletin Cover 12-20-2026.jpg", to a hash-named PDF, with the date in a
    paragraph outside the link, so the menu's "Financial Reports" was picked.
    """
    if all(c.parsed_date for c in candidates):
        return candidates
    reader = _LinkedImageReader()
    reader.feed(html)
    reader.close()
    image_dates: dict[str, set[date]] = {}
    for href, alts in reader.alts.items():
        url = unwrap_pdf_viewer_url(urljoin(base_url, href))
        for alt in alts:
            parsed = parse_date(alt, reference_date)
            if parsed is not None:
                image_dates.setdefault(url, set()).add(parsed)
    return [
        replace(c, parsed_date=next(iter(dates)))
        if c.parsed_date is None and len(dates := image_dates.get(c.source_url, set())) == 1
        else c
        for c in candidates
    ]


def _pdf_candidates_in_html(
    html: str, *, base_url: str, reference_date: date,
) -> list[Candidate]:
    if not html:
        return []
    # Unescape JSON-escaped slashes so URLs like "https:\/\/site\/file.pdf"
    # (as embedded by flipbook/PDF-viewer plugins) match a plain URL regex. A
    # viewer's settings can be base64 JSON; their PDFs come after the page's own.
    normalized = "\n".join([html, *decoded_base64_json(html)]).replace("\\/", "/")
    candidates: list[Candidate] = []
    seen: set[str] = set()
    for raw in HTML_PDF_URL_PATTERN.findall(normalized):
        absolute_url = unwrap_pdf_viewer_url(urljoin(base_url, raw))
        if absolute_url in seen or is_publisher_listing(absolute_url):
            continue
        seen.add(absolute_url)
        candidates.append(
            Candidate(
                source_url=absolute_url,
                fetch_url=absolute_url,
                parsed_date=parse_date_from_texts([absolute_url], reference_date),
                labelled="bulletin" in absolute_url.lower(),
            )
        )
    return candidates


def _candidates_on(site: BulletinPage, url: str) -> list[Candidate]:
    """Open `url` in the tab and read its PDFs."""
    goto_with_retry(page=site.page, page_url=url)
    wait_for_selector_quietly(page=site.page, selector="a[href]", state="attached", source_label=url)
    return page_pdf_candidates(
        page=site.page, base_url=site.page.url or url, reference_date=site.reference_date,
        matches=site.matches,
    )


# ── Collectors ──────────────────────────────────────────────────────────────

# How long a bulletin page whose first read found no bulletin gets for its
# scripts to finish building it before it is read again.
LATE_CONTENT_WAIT_MS = 3000

# Each file in a shared folder's listing is a row carrying the file's id.
GOOGLE_DRIVE_ITEM_SELECTOR = "[data-id]"
_GOOGLE_DRIVE_PDF_NAME = re.compile(r"[^\n]*?\.pdf", flags=re.IGNORECASE)


def collect_drive_folder(site: BulletinPage, found: list[Candidate]) -> list[Candidate]:
    """The PDFs a public Drive folder lists, dated by their file names.

    Parishes that keep their bulletins in a shared folder name each file after
    its Sunday ("2026-09-27 Bulletin.pdf"). The folder page is built by script,
    so the files are read from its rendered rows, and each is fetched through
    Drive's direct-download link.
    """
    folder_id = google_drive_folder_id(site.requested_url)
    if folder_id is None:
        return []
    wait_for_selector_quietly(
        page=site.page, selector=GOOGLE_DRIVE_ITEM_SELECTOR, state="attached",
        source_label=site.requested_url,
    )
    candidates: list[Candidate] = []
    seen = {folder_id}
    for item in site.page.query_selector_all(GOOGLE_DRIVE_ITEM_SELECTOR):
        file_id = item.get_attribute("data-id")
        if not file_id or file_id in seen:
            continue
        name = _GOOGLE_DRIVE_PDF_NAME.search(anchor_text(item))
        if name is None:
            continue
        seen.add(file_id)
        candidates.append(
            Candidate(
                source_url=GOOGLE_DRIVE_FILE_VIEW_URL_TEMPLATE.format(file_id=file_id),
                fetch_url=GOOGLE_DRIVE_FILE_DOWNLOAD_URL_TEMPLATE.format(file_id=file_id),
                parsed_date=parse_date(name.group(0).strip(), site.reference_date),
            )
        )
    if not candidates:
        raise NoBulletin(f"No PDF files found in Google Drive folder: {site.requested_url}")
    return candidates


def collect_redirected_pdf(site: BulletinPage, found: list[Candidate]) -> list[Candidate]:
    """A "Bulletin" link that redirects straight to this week's PDF, sometimes by
    script once the page has loaded."""
    if not urlparse(site.url).path.lower().endswith(".pdf"):
        return []
    return [Candidate(source_url=site.url, fetch_url=site.url, parsed_date=None)]


def collect_page_pdfs(site: BulletinPage, found: list[Candidate]) -> list[Candidate]:
    """The PDFs the bulletin page links, or names in its markup.

    A list built by script after the page loads (a Wix repeater of dated cards:
    St. Joseph the Worker, Frackville) can be missing from the first read, which
    then finds only a header PDF. When that read is no bulletin, the page gets a
    moment more and is read again.
    """
    if found:
        return []
    candidates = page_pdf_candidates(
        page=site.page, base_url=site.url, reference_date=site.reference_date,
        matches=site.matches,
    )
    if is_convincing(candidates, site.reference_date):
        return candidates
    site.page.wait_for_timeout(LATE_CONTENT_WAIT_MS)
    later = page_pdf_candidates(
        page=site.page, base_url=site.url, reference_date=site.reference_date,
        matches=site.matches,
    )
    return later if is_convincing(later, site.reference_date) else candidates


# How many times a frame's script gets LATE_CONTENT_WAIT_MS to show its bulletin.
FRAME_READS = 5


def collect_framed_pdfs(site: BulletinPage, found: list[Candidate]) -> list[Candidate]:
    """The PDFs linked inside the page's frames: St. Martin, Sunnyvale's Wix page
    passes its bulletins by script to a viewer in a frame, which then links the
    newest. The frame opened on its own stays empty, so it is read in place.

    Only for a parish whose recipe names it: most frames are maps, videos and ads.
    """
    if found:
        return []
    for _ in range(FRAME_READS):
        # The first frame is the page itself.
        for frame in site.page.frames[1:]:
            candidates = page_pdf_candidates(
                page=cast(PageLike, frame), base_url=frame.url,
                reference_date=site.reference_date, matches=site.matches,
            )
            if candidates:
                return candidates
        site.page.wait_for_timeout(LATE_CONTENT_WAIT_MS)
    return []


def collect_linked_issue_page(site: BulletinPage, found: list[Candidate]) -> list[Candidate]:
    """A page that links no PDF can still hand readers the issue elsewhere: a
    flipbook it embeds (this week's, while it lists only older ones), or a
    publisher's listing of dated PDFs.

    So can one whose PDFs are something else (a survey, a history) beside a
    link to the publisher's listing: St. Agnes, Lake Placid's "recent bulletins".
    """
    if found:
        if is_convincing(found, site.reference_date):
            return []
        listing_url = _publisher_listing_url(site)
        return _candidates_on(site, listing_url) if listing_url is not None else []
    issue_page_url = _embedded_flipbook_url(site) or _publisher_listing_url(site)
    if issue_page_url is None:
        return []
    return _candidates_on(site, issue_page_url)


def _embedded_flipbook_url(site: BulletinPage) -> str | None:
    for frame in site.page.query_selector_all("iframe[src]"):
        src = frame.get_attribute("src")
        if isinstance(src, str) and urlparse(urljoin(site.url, src)).netloc.lower() in FLIPBOOK_HOSTS:
            return urljoin(site.url, src)
    return None


def _publisher_listing_url(site: BulletinPage) -> str | None:
    for anchor in site.page.query_selector_all("a[href]"):
        href = anchor.get_attribute("href")
        if isinstance(href, str) and is_publisher_listing(urljoin(site.url, href)):
            return urljoin(site.url, href)
    return None


def collect_dated_post(site: BulletinPage, found: list[Candidate]) -> list[Candidate]:
    """The PDFs in the latest dated bulletin post the page lists.

    Some sites (e.g. WordPress parish blogs) list each weekly bulletin as a
    dated post that wraps the actual PDF, rather than linking to the PDF
    directly. With PDFs already found, only a post for this week's bulletin
    replaces them, and only if they are something else (a tour guide in the
    menu) or older than it: Sacred Heart, Stamford lists each week's post with
    its PDF, but names this week's PDF "output.pdf".
    """
    post = latest_bulletin_post(site)
    if found:
        if post is None or not is_current(post[0], site.reference_date):
            return []
        newest = max((c.parsed_date for c in found if c.parsed_date), default=None)
        if is_convincing(found, site.reference_date) and (newest is None or newest >= post[0]):
            return []
        return _candidates_on(site, post[1])
    if post is None:
        raise NoBulletin(f"No PDF links found on bulletin page: {site.requested_url}")
    candidates = _candidates_on(site, post[1])
    if not candidates:
        raise NoBulletin(f"No PDF links found on bulletin post page: {post[1]}")
    return candidates


def latest_bulletin_post(site: BulletinPage) -> tuple[date, str] | None:
    """The latest dated non-PDF link that looks like a weekly bulletin post."""
    base_url = site.url
    reference_date = site.reference_date
    dated: list[tuple[date, str]] = []
    # A page that is itself the bulletin listing may title its posts by the
    # Sunday alone ("September 27 - Twenty-Sixth Sunday"). Its dated links on
    # the same site (or a flipbook service) count too, if nothing says "bulletin"
    # and they are current.
    unlabelled: list[tuple[date, str]] = []
    listing_is_bulletins = "bulletin" in base_url.lower()
    post_hosts = {urlparse(base_url).netloc.lower(), *FLIPBOOK_HOSTS}
    base_normalized = base_url.rstrip("/").lower()
    for anchor in site.page.query_selector_all("a[href]"):
        href = anchor.get_attribute("href")
        if not isinstance(href, str):
            continue
        resolved = urljoin(base_url, href)
        resolved_lower = resolved.lower()
        if resolved_lower.endswith(".pdf") or resolved_lower.rstrip("/") == base_normalized:
            continue
        text = anchor_text(anchor)
        labelled = "bulletin" in href.lower() or "bulletin" in text.lower()
        if not labelled and not (
            listing_is_bulletins and urlparse(resolved).netloc.lower() in post_hosts
        ):
            continue
        parsed_date = parse_date_from_texts([text, href, resolved], reference_date)
        if parsed_date is None:
            continue
        if labelled:
            dated.append((parsed_date, resolved))
        elif is_current(parsed_date, reference_date):
            unlabelled.append((parsed_date, resolved))

    posts = dated or unlabelled
    if not posts:
        return None
    # A listing keeps its newest post at one end.
    steps = list(zip(posts, posts[1:]))
    newer_later = sum(later[0] > earlier[0] for earlier, later in steps)
    older_later = sum(later[0] < earlier[0] for earlier, later in steps)
    newest_first = posts[::-1] if newer_later > older_later else posts
    posts = _before_last_years(newest_first)
    # Of this week's posts, the one nearest the newest end.
    current = [post for post in posts if is_current(post[0], reference_date)]
    if current:
        return current[0]
    return max(posts, key=lambda pair: pair[0])


def _before_last_years(newest_first: list[tuple[date, str]]) -> list[tuple[date, str]]:
    """The posts listed before the listing runs back into an earlier year.

    Titles without a year make an archive read as this year's: last year's
    "September 27 & 28" as this week's. Past the first two posts, one dated
    weeks after the post listed before it starts another year: All Saints,
    Syracuse lists last November's "November 1 & 2 (AND 8 & 9)" below this
    year's January. The first two are spared, as a post pinned above the
    listing can be dated anywhere.
    """
    for i in range(2, len(newest_first)):
        if (newest_first[i][0] - newest_first[i - 1][0]).days > FALLBACK_MAX_AGE_DAYS:
            return newest_first[:i]
    return newest_first


# Where an <img> keeps its picture: Squarespace galleries load the full-size
# file from data-image or data-src, after the page's script has run.
_IMAGE_SOURCE_ATTRIBUTES = ("data-image", "data-src", "src")


def collect_page_images(site: BulletinPage, found: list[Candidate]) -> list[Candidate]:
    """Each issue posted as an image, not a PDF: St. Mary, Waymart's Squarespace
    gallery shows each weekend's bulletin as one JPEG ("Bulletin 2026 October
    10-11.jpg"). The download is wrapped in a PDF.

    Only for a parish whose recipe names it: every site has images, and one
    labelled "bulletin" (an icon) is no issue. A picture counts if its address
    or text says "bulletin" or a date; once some are dated, the undated ones
    (a cover template, a logo) are dropped.
    """
    if found:
        return []
    candidates: list[Candidate] = []
    seen: set[str] = set()
    for element in site.page.query_selector_all("img, a[href]"):
        if element.get_attribute("href") is not None:
            sources = [element.get_attribute("href")]
            text = anchor_text(element)
        else:
            sources = [element.get_attribute(name) for name in _IMAGE_SOURCE_ATTRIBUTES]
            text = element.get_attribute("alt") or ""
        for source in sources:
            if not source:
                continue
            url = urljoin(site.url, source)
            if (not is_image_url(url) or url in seen
                    or (site.matches is not None and not site.matches(url))):
                continue
            seen.add(url)
            parsed_date = parse_date_from_texts([text, url], site.reference_date)
            labelled = "bulletin" in f"{text} {url}".lower()
            if parsed_date is None and not labelled:
                continue
            candidates.append(
                Candidate(
                    source_url=url, fetch_url=url, parsed_date=parsed_date, labelled=labelled,
                )
            )
    dated = [c for c in candidates if c.parsed_date is not None]
    return dated or candidates


COLLECTORS: dict[str, Collector] = {
    c.name: c
    for c in (
        Collector("drive-folder", collect_drive_folder, final=True),
        Collector("redirected-pdf", collect_redirected_pdf, final=True),
        Collector("page-pdfs", collect_page_pdfs),
        Collector("linked-issue-page", collect_linked_issue_page, final=True),
        Collector("dated-post", collect_dated_post),
        Collector("page-images", collect_page_images, automatic=False),
        Collector("framed-pdfs", collect_framed_pdfs, automatic=False),
    )
}
