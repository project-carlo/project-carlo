---
name: Roman Catholic Diocese of Bridgeport
state: CT
website: https://www.bridgeportdiocese.org
status: promoted
gcatholic: brid0
promoted: 2026-11-14
---

Fairfield County, Connecticut, the whole county and nothing else: Bridgeport, Stamford,
Norwalk and Danbury are the cities; Greenwich, Fairfield, Westport, Trumbull, Stratford,
Shelton, Ridgefield, Newtown and the smaller towns make up the rest. It borders the
Archdiocese of Hartford (New Haven and Litchfield counties) to the east and north and the
Archdiocese of New York (Westchester, Putnam and Dutchess counties) to the west; Long Island
Sound is the south. The diocesan directory lists 77 entries (2026-11-12): about 73 canonical
parishes, plus the Georgetown Oratory (Redding), St. Margaret's Shrine (Bridgeport), the
Haitian quasi-parish Notre Dame du Perpétuel Secours (Stamford) and St. Timothy Chapel
(Greenwich). There is no family, cluster or pastorate system: each parish has its own
pastor, and only one priest is named for two parishes (Fr. Leonel Medeiros: Our Lady of
Aparecida, Bethel, and Immaculate Heart of Mary, Danbury). Consolidation has been parish by
parish, leaving merged parishes with two churches or "campuses" (Cathedral Parish: St.
Augustine and St. Patrick; St. Charles Borromeo with St. George; St. Mary, Stamford with St.
Benedict; St. Peter, Danbury with Sacred Heart of Jesus; St. Cecilia–St. Gabriel; St.
Catherine–St. Agnes; St. Joseph and St. Ladislaus; Sacred Heart & St. Patrick, Redding).
Shared bulletins are most likely inside those parishes, between parishes and the
communities housed at their address (the Georgetown Oratory, the Haitian quasi-parish), and
in the November 2025 Holy Family–St. Emery merger. The 2026 "pilot parishes" are a renewal
programme (The One), not a regrouping.

## Sources

- **Parish directory (Find a Parish / Mass Times):** https://www.bridgeportdiocese.org/mass-times/,
  a WordPress JetEngine listing whose data is the `parishes` post type at
  https://www.bridgeportdiocese.org/wp-json/wp/v2/parishes?per_page=100 (77 posts, read
  2026-11-12): address, town, pastor, phone and a Mass-time table with notes; the page's cards
  add the website. Imported as roster `directory` (scratch/bridgeport-map-1/tools/bridgeport_directory.py).
  One entry per parish, not per church, and no coordinates. Current on pastors (it already
  shows the Holy Family–St. Emery merger) and good for websites; two entries share an
  address with another (Sts. Cyril & Methodius and St. Mary, Bridgeport, both at 79 Church
  Street; the Haitian quasi-parish at St. Cecilia's 1184 Newfield Avenue; the Georgetown
  Oratory at Sacred Heart, 30 Church Street, Redding). The Haitian entry's website is a 2016 PDF on
  an old diocesan host.
- **Mass times:** the same posts' Mass-time notes name a parish's second worship sites ("At
  St. George campus", "St. Benedict campus", "At Fairfield University's Egan Chapel"). The 14
  named sites are roster `mass-times`, `group` = the parish whose schedule names them. Notes
  saying only "In chapel", "Lower Church" or "Upper Church" are rooms of the main church and
  are left out. A per-parish JSON is at `/wp-json/custom/v1/mass-times?parish_id=<post id>`.
- **GCatholic:** key `brid0`, https://gcatholic.org/churches/local/brid0, roster `gcatholic`
  (92 entries, 2026-11-12: 84 diocesan and 8 "Other Churches Within the Diocesan Territory").
  `roster fetch` returned 89: it skips churches GCatholic files under
  `/churches/northamerica/<id>` (St. Augustine Cathedral 2046, Basilica of St. John the
  Evangelist 4950, St. Vladimir Cathedral 2416), which were added from their own pages by
  scratch/bridgeport-map-1/tools/gcatholic_add_northamerica.py. Re-run it after any refetch. Lists churches still on it after mergers (St. George and St.
  Patrick, Bridgeport; Holy Family and St. Emery, Fairfield; St. Benedict, Stamford; Sacred
  Heart, Danbury; St. Ladislaus, Norwalk; St. Agnes, Greenwich), and Holy Trinity, Sherman,
  which the directory doesn't list. It omits St. Francis of Assisi (Weston), Our Lady of Aparecida
  (Bethel), Sacred Heart (Georgetown) and St. Catherine of Siena (Riverside). Eight entries
  are Eastern Catholic, in other jurisdictions: Ukrainian Eparchy of Stamford (St. Vladimir
  Cathedral and St. Basil Seminary, Stamford; Protection of the BVM, Bridgeport), Melkite Eparchy of Our Lady of the Annunciation
  in Boston (St. Ann and Mother of God of Tenderness, Danbury), Maronite Eparchy of St. Maron
  of Brooklyn (St. Anthony, Danbury), Ruthenian Eparchy of Passaic (St. Nicholas, Danbury;
  St. John the Baptist, Trumbull). St. John Fisher Seminary is the diocese's own.
- **Clusters / families of parishes:** none. The site has no cluster or family list; a
  `pilot-parishes` post type (April 2026) holds only renewal-programme resources. The
  directory's pastor field is the only clergy-sharing source (one shared pastor, above);
  the clergy pages (https://www.bridgeportdiocese.org/clergy-and-religious/home/) were not read.
- **Closed parishes and where their records went:** no list found. Known: Holy Family–St.
  Emery (Fairfield) merged into Assumption (Fairfield), St. Ann and St. Peter (Bridgeport) on
  1 November 2025, with regular Mass at Holy Family to end 4 January 2026
  (https://www.bridgeportdiocese.org/holy-family-st-emery-parish-to-merge-with-assumption-parish-fairfield-st-peter-parish-and-st-ann-parish/,
  2025-11-03); "St. Emery to be Erected as an Oratory"
  (https://www.bridgeportdiocese.org/st-emery-to-be-erected-as-an-oratory/, 2025-10-01; body
  not readable with `probe get`).
- **News search:** `https://www.bridgeportdiocese.org/wp-json/wp/v2/posts?search=<words>&_fields=date,link`
  finds Fairfield County Catholic articles on places the directory omits (Our Lady of Good
  Counsel's Koinonia community; the two Carmelite monasteries, 1 July 2026).
- **Pastoral plan / closure announcements:** none found by the site search (wp-json search
  for "cluster", "pastoral plan", "merger", "consolidat", 2026-11-12) beyond the above.

### Bulletin publishers here

From the survey's sample (2026-11-12) and the map batches since. New York, the only mapped
neighbour, has no publisher notes; Paterson's notes cover the same publishers.

- **LPi / ParishesOnline** is the commonest publisher (parishesonline.com or 4lpi.com
  links): use `probe po` for the org, LPi id and container. A parish site that names LPi
  without a widget (a Wix cover gallery), or posts its own copies of the LPi bulletin
  (Google Drive links; FaithConnector `/e/bulletin` redirecting to
  `faithconnector.s3.amazonaws.com/<site>/files/<sunday>.pdf`), still has a live org: read
  the ad-page footer's `NN-NNNN` container, try `probe po <name>-church-<zip>`, and record
  `parishes_online` rather than no_bulletin or the copy. Issues here are often image-only
  apart from the ad pages (`probe pdf` reads only pages 7-8): render page 1 with
  parish-site-access `render.py` for the masthead and schedule, and note image-only in the
  record.
- **Duda sites** (`irp.cdn-website.com/<site>/files/uploaded/...`): the parish uploads its
  own PDFs; file names, not a publisher, date them. Use fetch:check with recipe
  `page-pdfs` on the `/bulletin` page; it picks the newest by file-name date even when the
  list runs oldest first with gaps. A page that lists an older year's block first can make
  it pick last year's issue: pin a year filter (`filename=*2026.pdf`) and set a January
  revisit to update it.
- **eCatholic behind Cloudflare** (403 to `probe url`): use `visit.py` on the `/bulletins`
  page; Paterson's notes on stale `files.ecatholic.com` archives apply. Some sites post
  bulletins as site documents
  (`ec-prod-site-cache.s3.amazonaws.com/static1/<site>/documents/...`) rather than
  `files.ecatholic.com/<id>/bulletins`, and the ecatholic resolver fails on them: use
  provider other with a pinned `page-pdfs` recipe on the page listing them, plus a filename
  filter when inserts are listed alongside (`filename=*Year*.pdf`).
- **Bon Venture:** issues are read from the parish's own site, typically PDFs on a Duda
  `/bulletin` page (footer `NNNA (PK) - <parish>`), which `page-pdfs` reads. Bon Venture
  sponsor pages (`http://sponsors.bonventure.net/?page=<n>`) work too, but run fetch:check
  there without `PLAYWRIGHT_BROWSER_CHANNEL=chrome`: with the Chrome channel it fetched the
  PDF over https and failed TLS verification; without it, http worked.
- **John Patrick Publishing (JPPC):** a `jppc.net/onlinebulletins/<n>template.pdf` link is
  the printer's template, not an issue. That link, `church-bulletin.org/<n>` and
  `church-bulletin.org/?id=<n>` can each redirect to the parish's
  `church-bulletin.org/<saint-...>` page listing dated issues: `probe get` the link to
  follow it and pin `page-pdfs` on the final page, not the parish's bulletin page, which
  may still list stale self-hosted PDFs beside the JPPC button. A slug that serves only JPPC's generic
  welcome page (`st-...`) usually has a `saint-...` variant. `probe get`'s text output drops
  links, so check with `probe get --out` and grep the HTML for
  `bulletin/<slug>/<date>.pdf`. Some parishes instead post JPPC issues on their eCatholic
  site. JPPC issues are image-only: render page 1 for the masthead.
- **Discover Mass** caps daily downloads (Scranton, Allentown).
- **WordPress sites:**
  - *TNC FlipBook* (pdf-viewer-for-wordpress) pages link `/pdfviewer/<slug>/` viewers that
    carry the PDF URL base64-encoded; decode it to read the issue. fetch can't collect
    these: record unsupported, fetch_gap `viewer-wrapped-pdf`.
  - *Download Monitor* lists (`/download/<id>/` redirecting to
    `wp-content/uploads/dlm_uploads/...pdf`) aren't read by `page-pdfs`; if the home page
    links the newest PDF directly, pin `page-pdfs` there and set a revisit.
  - Uploads named `<YYYY>.<MonD>-...pdf` (`2026.Nov15-E-News-2.pdf`) are undatable to
    fetch:check (date/freshness unknown), so the pick relies on the page listing newest
    first: set a revisit to recheck it.
  - *LiteSpeed Cache guest mode* (page source POSTs to `litespeed-cache/guest.vary.php`,
    then `window.location.reload`) breaks fetch:check's `page-pdfs` with "Cannot find
    context with specified id": keep the pinned recipe, record unsupported, fetch_gap
    `litespeed-guest-reload`.
- **Joomla** `/bulletins/<n>-<date>/file` links behind Cloudflare answer 403 even to the
  browser context's request client; `tools/browser_download.py` fetch()es the file from
  inside the page (render with `pdftoppm`). fetch can't collect these: record unsupported,
  fetch_gap `joomla-file-endpoint`.
- **Slugs are global:** `pnpm diocese search` lists other dioceses' rows too, and
  Connecticut towns that share a New York town's name collide (Albany has
  `sacred-heart-stamford`, Stamford NY). Add `-ct` to the slug.

## New lessons

Lessons map jobs reported, as written, for the next `integrate` to merge into *Bulletin publishers here* and *Rules settled*. Every map job reads them.

## Rules settled for this diocese

Decisions that apply to more than one record, and who made them.

- Eastern Catholic churches in Fairfield County (Ukrainian Eparchy of Stamford incl. St. Vladimir Cathedral and St. Basil Seminary; Melkite Eparchy of Our Lady of the Annunciation in Boston; Maronite Eparchy of St. Maron of Brooklyn; Ruthenian Eparchy of Passaic) are excluded as other-jurisdiction. (accepted by survey-review, 003-survey-review, 2026-11-12)
- A merged parish's second church or 'campus' that its schedule still lists with Mass (e.g. St. Agnes/St. Catherine) is a church of that one parish row unless it publishes its own bulletin. (accepted by survey-review, 003-survey-review, 2026-11-12)
- A community housed at a parish's church with its own rector or moderator (e.g. the Georgetown Oratory at Sacred Heart, Redding) is a separate parish row only if it publishes its own bulletin; otherwise its Masses are on the host parish's row. (accepted by survey-review, 003-survey-review, 2026-11-12)
- A chapel the bulletin places inside or behind a parish church (in the church, or 'in the rear of the rectory') goes on that church's row, with its mass-times roster entry linked there, not on a church row of its own. (map batch `stamford-central`, 2026-11-12)

## Seeding precedents

Seed questions `seed-review` settled that no rule covered: the situation, the choice and the parishes. Later reviews in this diocese follow them; only the owner turns one into a rule.

- Record a one-off 9:00 AM Mass on Thursday, December 3? → Leave out (keep the weekly Thursday 8:00). Only the intentions (2a21b3ca p2) give 'Thursday, December 3 9:00am † Genevieve Romanosky'. The p1 schedule box says Monday through Saturday 8:00 am, and there is no notice of a change. The previous issue's Thursday line (98bd83fa p2) was 'Thursday, November 26 Thanksgiving Day 9:00am', so this is very likely a carried-over template time (R39). No cancellation of the 8:00 is stated (R17). Leave out, per the lean. (st-mark-stratford s36; 008-seed-review, 2026-12-02)
- Record the Immaculate Conception (Tue Dec 8) holy-day Masses from the standing Holy Days times? → Include. The newest bulletin pins the date down: 2a21b3ca p2 Upcoming Events has 'Dec 8 Immaculate Conception of the Most Blessed Virgin Mary'. The same issue's p1 HOLY DAYS box prints 'Vigil: 5:30pm; 8:00am, 12:00 noon, 6:00pm', so the times come from the bulletin rather than from a projected date. Include the 5:30 PM vigil on Dec 7, the 12:00 noon and the 6:00 PM, per the lean; the 8:00 AM is the weekly Tuesday Mass. What made this hard: the vigil's Dec 7 date is implied, not printed. This differs from st-joseph-shelton s18 and st-lawrence-shelton s16, where no issue names Dec 8 and the generic line was rightly left out. (st-mark-stratford s37; 008-seed-review, 2026-12-02)


## Log

Newest first: date, what was done, and the `pnpm diocese coverage` numbers after it.

- 2026-11-12: Reconcile (bridgeport-map-1/018): all 12 map batches ran (11-19 roster entries
  each, usually about 16). Coverage: directory 77/77 (69 modelled on the site), gcatholic
  92/92 (73/82 modelled; 10 excluded, 1 open), mass-times 14/14. No merges or moves: Sacred
  Heart, Georgetown stays on the Georgetown Oratory's row (its bulletin has the church's
  full schedule). Open records settled from the diocese's news search: Our Lady of Good
  Counsel, Bridgeport is a Koinonia-run parish with English and Spanish Mass, now its own
  `no_bulletin` row; the Oratory of St. Emery has a public daily 7 AM Mass (Carmelites of
  Mary Ever Virgin's site) and no bulletin, excluded no-bulletin; the Discalced Carmel in
  Danbury (no public chapel) excluded no-public-mass. Santo Cristo chapel and St. John
  Fisher Seminary stay open. fetch:check: 67 rows download (the 3 Bon Venture rows only
  without the Chrome channel); 76 rows: 67 checked, 5 no_bulletin, 4 unsupported.
- 2026-11-12: Survey (bridgeport-map-1): created the diocese; rosters gcatholic 92
  (89 fetched + 3 added from /churches/northamerica/ pages), directory 77, mass-times 14;
  12 batches in batches.json, all 183 entries assigned. No
  records yet, so no coverage.
