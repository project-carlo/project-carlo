---
name: Roman Catholic Diocese of Brooklyn
state: NY
website: https://dioceseofbrooklyn.org
status: promoted
gcatholic: broo0
audit_ignore_groups:
- deaneries
- parishes
promoted: 2026-11-14
---

The Diocese of Brooklyn is the boroughs of Brooklyn (Kings County) and Queens (Queens County),
all of it New York City: about 4.8 million people, "172 parishes and 211 churches" by the
diocese's own count (parish directory, read 2026-11-05). Postal cities are Brooklyn for the
whole of Kings County, and the Queens neighbourhood names (Jamaica, Flushing, Astoria, Long
Island City, Ridgewood, the Rockaways, ...) for Queens. Its neighbours are the Archdiocese of
New York (Manhattan, the Bronx and Staten Island, across the East River and the Narrows) and
the Diocese of Rockville Centre (Nassau County, east of Queens). There are no families or
clusters of parishes. Since 2023 the diocese is divided into four regions (Brooklyn West and
East, Queens West and East) and 22 deaneries (B1-B11, Q1-Q11); a deanery is a consultation
group, not a pastorate, though the bishop's 2024 reconfiguration letter has deaneries
coordinating Mass schedules. What decides shared bulletins here is (1) canonical mergers,
which the diocese names by joining the old names ("Holy Family - St. Laurence"), often
keeping two churches, and sometimes still listing the old parishes apart for a while after
the decree; and (2) priests who are pastor or administrator of two or three parishes (13 such
assignments in the priests' directory, 2026-11-05). Every batch's `why` names the ones that
touch it.

## Sources

- **Parish directory:** https://dioceseofbrooklyn.org/directories/parishes/ (page modified
  2026-05-06, read 2026-11-05). One block per parish: linked name (the homepage), office
  street address, phone. 172 entries, matching the page's own "172 parishes". Imported as
  roster `directory` by `scratch/brooklyn-map-1/tools/directory.py`. No coordinates. Good
  for the canonical list and homepages; merged parishes appear once under the joined name
  with the office address, so their other churches aren't listed. It lags on mergers:
  Resurrection-Ascension and Our Lady of the Angelus (merged 2023), Christ the King and
  St. Mary Magdalene (merged 2024), and Good Shepherd-Resurrection and Resurrection are still
  separate entries. Three parishes have no website link (Most Precious Blood-Ss. Simon and
  Jude, Our Lady Queen of Martyrs, Ss. Peter and Paul-Epiphany).
- **Deanery directory:** https://dioceseofbrooklyn.org/directories/deaneries/ (modified
  2026-06-06, read 2026-11-05). Parishes by deanery with addresses. Imported as roster
  `deaneries` (`group` = deanery and region) by `tools/deaneries.py`; 175 entries. Has
  errors: B8's list gives St. Michael-St. Malachy (East New York) and Our Lady of Perpetual
  Help (South Ozone Park), where St. Michael and the Basilica of OLPH (Sunset Park) belong;
  Q1 gives Immaculate Conception, Jamaica (also in Q7) where Astoria's would be; Q10 ends with
  the diocesan offices and the Immaculate Conception Center (Douglaston). It still lists
  Mary Queen of Heaven, Our Lady of Refuge and Corpus Christi alone beside their merged
  parishes.
- **Mass finder:** https://mass.dioceseofbrooklyn.org/all (read 2026-11-05), a page per place
  at `/places/<id>` with address, Mass and confession times. 173 places, nearly one per
  parish; a merged parish's place is named "Parish (main church)". Imported as roster
  `massfinder` by `tools/massfinder-fetch.sh` + `tools/massfinder.py` (coordinates from the
  list, address from each page). Some times look like placeholder data: St. Rose of Lima,
  Brooklyn shows a 2:00pm Filipino Mass and "Followed by potluck brunch". Don't take a
  schedule from it without the parish's own; use it for coordinates and extra places
  (it lists Holy Innocents, St. Gertrude, Our Lady of Lourdes chapel, St. Teresa). A few
  addresses are wrong (St. Martin de Porres: "2 Floral Parkway, Floral Park").
- **GCatholic:** key `broo0`, https://gcatholic.org/churches/local/broo0, roster `gcatholic`
  (218 entries, fetched 2026-11-05). Lists old churches of merged parishes individually
  (Holy Rosary, St. Peter Claver, St. Cecilia, St. John Cantius, Epiphany, ...), which
  makes it the best list of buildings to check for closures, and ten Eastern Catholic or
  Coptic churches (Ukrainian, Melkite, Syro-Malankara, Armenian, Romanian, Coptic), all in
  batch `eastern-catholic`. Some of its entries share an address with a Latin church
  (St. Ann, Flushing; St. Basil at the Immaculate Conception Center).
- **Families / clusters:** none exist. Use the merger decrees and the priests' directory.
- **Priests' directory (shared pastors):** https://dioceseofbrooklyn.org/priests/ (read
  2026-11-05). Each priest's "Current Assignment". The page shows nine and loads the rest by
  POST (`admin-ajax.php`, action `loadmore`); `tools/priests.py` reads all 343. Explicit
  multi-parish pastors: OL Angels + St. Andrew the Apostle + St. Anselm (Bay Ridge); OLPH +
  St. Teresa of Avila-St. Anthony of Padua (South Ozone Park); St. Bernadette + St. Frances
  Cabrini; St. Rita + St. Patrick (Long Island City); St. Mary Star of the Sea and St. Gertrude
  (Far Rockaway, one parish); Sacred Hearts & St. Stephen + St. Mary Star of the Sea (Carroll
  Gardens); St. Edmund + St. Brendan; St. Raphael + St. Teresa (Woodside); St. Clare + St. Pius
  X (Rosedale); St. Thomas Aquinas + OL Help of Christians; St. Michael + St. Agatha (Sunset
  Park); St. Charles Borromeo + Cathedral Basilica of St. James; American Martyrs + Holy
  Family (Fresh Meadows). A shared pastor is a lead for one bulletin, not proof.
- **Merger decrees:** posts on dioceseofbrooklyn.org (WordPress search "merger decree"):
  St. Augustine-St. Francis Xavier and Christ the King-St. Mary Magdalene (posted 2024-09-24,
  effective 2024-07-01), Incarnation-St. Gerard Majella (posted 2024-12-23),
  Resurrection Ascension-Our Lady of the Angelus (posted 2025-09-10, effective 2023-01-01).
  Each says "The Parish shall have two churches for worship". The decrees page
  (https://dioceseofbrooklyn.org/decrees/) renders no list without JavaScript; older mergers
  aren't posted.
- **Closed parishes and where their records went:** Archives "List of Parishes",
  https://dioceseofbrooklyn.org/offices/diocesan-archives/parishes/ (read 2026-11-05). Every
  parish ever, Brooklyn then Queens, with founding year, mergers ("Merged with St. Martin of
  Tours, 2007"), closures and where the records are. Good for dating a merger; says nothing
  about whether a building still has Mass. Also two PDFs, "Chronological List of Brooklyn /
  Queens Parishes and Schools" (2019), linked from it.
- **Pastoral plan:** Bishop Brennan's letter "Reconfiguring for the Future to Address Resource
  Challenges" (dated 2024-06-07): a three-stage reconfiguration of "collaborating, partnering,
  or merging", deanery-level Mass-schedule changes from fall 2024. A plan; check bulletins
  for what happened.

### Bulletin publishers here

- **Tilma parish sites** (`<name>-brooklyn.org` / `-queens.org`, custom domains; `probe
  url` says `ok`, no platform): `/bulletins` lists dated cards newest first, each a PDF under
  `.../system/resources/<token>/`. Record `other` `page-pdfs https://<site>/bulletins` and
  read the newest card's date yourself: a stale page passes `fetch:check` (freshness
  `unknown`). The token base64-decodes to the upload date: a parish posting in batches every
  2-10 weeks looks stale between them. If it has stopped, `probe po`; with no container,
  `no_bulletin`, status `not-found`, a research recheck with the recipe. A card can precede
  its file (`/bulletins/null`): recheck after the weekend. No masthead: identify the issue by
  host and a schedule matching `/mass-times`, and say so. Webstudio sites
  (`api.tilmaplatform.com`) render in JS: homepage `latestBulletinData.totalCount`;
  `visit.py` shows the cards. Tilma is only the host; check who prints the PDF:
  - `/bulletins` redirecting to `parishesonline.com/organization/<slug>`, or `totalCount` 0
    with a `publicationWidget?type=bulletin&id=<lpi id>` embed (`tools/frames-requests.py`),
    or LPi names (`YYYYMMDDB.pdf`, `110826.pdf`; check older cards too): `probe po`; row
    `parishes_online`.
  - John Patrick reposts `<id>-<Parish> MM-DD-YYYY.pdf` (footer `<id> <Parish>, Brooklyn,
    NY`): JPP recipe below.
  - **The Church Bulletin Inc.** (footer "THE CHURCH BULLETIN INC., 200 DALE ST." with a
    per-parish `#NNN`), on any host: no container, `other` page-pdfs, no publication id.
    Different numbers and mastheads support a `separate` review.
  - Self-made PDFs with a shifted-font text layer ('3KRQH' for 'Phone') defeat greps and
    fetch's dates: `render.py` page 1, Masses from `/mass-times`.
  - A card linking `conta.cc/<id>` (Constant Contact, no PDF): `fetch_gap` kind
    `constant-contact-html-newsletter`; an old archive may still offer years-old PDFs.
- **LPi / ParishesOnline.** Many self-hosted, Tilma, WordPress, Squarespace or GoDaddy PDFs
  are LPi issues in disguise. Grep the last page for `<Parish> | 03-NNNN` (or `<Parish>,
  <Town>, NY 04-NNNN`): the prefix is the container group, so read it. File names say the
  same: `03-NNNN.MMDD.pdf`, `<...>-Account-03-NNNN.pdf`, Squarespace's
  `/s/03-0NNNNMMDDYY.pdf` (5-digit pad: `03-04068` is 03/4068). An LPi job file's own
  number (`03-0417 ... .pub` in search results) can differ from the container path: take
  the container from the PDF URL or `probe po`. Reposts can lose the number (ad pages cut,
  pages as images, only "©LPi" on the cover). Org slugs vary: `<name>-church-<zip>`,
  `<name>-roman-catholic-church-<zip>`, `<name>-church`, without "of <...>", the directory
  name with no zip. Try them before the browser for a 403 site and before calling a stale
  archive a stop: a container can start beside it. Container known but no org: `other`
  page-pdfs, publication id `po-container:<a/b>`, a research item. Front pages are often images
  (`render.py` pages 1-2). An org with no issues is not a publication id.
- **eCatholic sites** answer 403 to `probe url`; `visit.py` gives the `ecatholic:<id>`, and
  `issues.py ecatholic` reads `files.ecatholic.com` without a browser. Archive links carry
  `?t=<ms epoch>` upload stamps: a batch uploader is not a stop. A merged parish can post one
  bulletin on each former parish's site: compare mastheads, keep one row with both ids.
- **John Patrick Publishing**: `church-bulletin.org/<id>` redirects to a slug page listing
  `church-bulletin.org/bulletin/<slug>/YYYY-MM-DD.pdf` in date order, a week before parish
  sites repost them (their `jppc.net/...template.pdf` answers HTML). Record `other` with `page-pdfs https://church-bulletin.org/<id>` and
  publication `url:<slug page>`; the PDFs are often images (`render.py`). A slug page
  listing no PDFs (a merged parish's old job) is dormant, not a publication id.
- **WordPress.** With no bulletin menu, list PDF uploads newest first with `probe get
  '<site>/wp-json/wp/v2/media?mime_type=application/pdf&per_page=50'`.
  - Flipbooks hide the PDF. dFlip: grep `"source":` in `window.option_df_*`. 3D FlipBook
    (`_3d-flip-book`): no URL in the HTML. A pinned `page-pdfs <bulletin page>` resolves
    both, even a weekly-overwritten PDF.
  - Diocesan multisite (`/wp-content/uploads/sites/<n>/`): issues at `/bulletin/`,
    `/weekly-bulletin/` or `/important-information/bulletin/`, named
    `<mon><d>_<yyyy>_<parish>_compressed.pdf`; unless LPi, `other` page-pdfs on that page,
    pinned `filename=*compressed*.pdf` (a form PDF can list first). Probes drop the
    connection; `visit.py`, fetch and `tools/fetch-pdf.py` (not `python -I`) work.
    `visit.py` may call one SPAM-SQUAT for injected betting spam: if address, bulletin page
    and PDFs are the parish's own, keep it and note it.
- **Joomla DOCman lists** (`docman_track_download`) answer 403 to probes and fetch;
  `tools/browser-pdf.py` downloads the file the link's `title` names. Non-LPi files are
  `fetch_gap` kind `joomla-docman-file-403`.
- **Wix**: a slideshow of `static.wixstatic.com/media/<id>~mv2.jpg` slides (no PDF or date;
  `tools/frames-requests.py`) is `fetch_gap` kind `wix-image-slideshow`. A blog of issues
  (`/post/<slug>`, 'Download PDF' widget) is `fetch_gap` kind `wix-blog-file-download`;
  `tools/click-requests.py` gives the `ugd/<id>.pdf`, readable at `<site>/_files/ugd/`. A `/bulletin` showing the
  issue in a certifiedcode.io viewer iframe has no link, but a Past Bulletins page linking
  `_files/ugd/<id>.pdf` works as `other` page-pdfs on that page.
- **Self-hosted pages.** `fetch:check` calls one stale file `ok`, freshness `unknown`: check
  the date. `MMDDYY.pdf` names in an unordered archive fool the resolver: pin the homepage
  link with `filename=[0-9][0-9][0-9][0-9][0-9][0-9].pdf`. A fixed file behind a redirect
  (`/bulletin` -> `/files/bulletin.pdf`): set the website to the homepage (`fetch:check`
  resolves `redirected-pdf`). Framesets (`<frame src=links.htm>`) hide the link: pin
  `page-pdfs <site>/<menu frame>.htm`. `https://` PDF links with a mismatched certificate
  can't be fetched (no http fallback): `fetch_gap` kind `https-pdf-link-cert-mismatch`. A CMS
  linking issues as `/download/<epoch>-<hash>` with no `.pdf` (Polish sites; cards dated
  'data dodania: niedziela, DD.MM.YYYY') serves PDFs page-pdfs skips: `unsupported`,
  `fetch_gap` kind `extensionless-download-link`.
- **Google Drive.** `drive/folders/<id>` serves its first 50 files in name order, so
  `drive-folder` can pick a years-old issue: list it with `embeddedfolderview?id=<id>#list`
  before pinning. Google Sites linking `drive.google.com/file/d/<id>/view` work as `other`
  `page-pdfs <site>/bulletins` (read the date yourself); `/preview` embeds are unsupported, `fetch_gap`
  kind `drive-preview-embed`, readable via `uc?id=<id>&export=download`.
- **JavaScript-only sites** (`/_next/static`, `/assets/index-*.js`): grep the bundle for
  `drive.google.com`, `docs.google.com` or `supabase.co`; a JS-only link is a `fetch_gap`.
  Next.js sites whose `/bulletins` shows 'Loading bulletins...' may fill it from JSON
  `/api/bulletins` (titles, createdOn); `other` `page-pdfs <site>/bulletins` resolves its
  `/api/bulletin-file?name=...` issues in headed fetch:check. Read the date from the title.
- **Shared pastors.** Separate bulletins of parishes sharing a pastor can each print both
  churches' Masses, rectories and 'In partnership with <other>': compare intentions and
  collections, not the masthead, before merging, and record the review.
- **Finding a current site.** When the directory's homepage is dead or parked, Discover Mass
  (`discovermass.com/church/<name>-<town>-ny/`) names the current website. For 403s or
  off-site redirects try `probe po`, then `visit.py`; read the target. DuckDuckGo's html
  endpoint bot-challenges after about six queries in a row; `search.yahoo.com/search?p=`
  still answers (URL-decode the `RU=` links; '<parish> bulletin' can surface a
  `container.parishesonline.com` URL). Nominatim
  (`nominatim.openstreetmap.org/search?q=<address>&format=jsonv2`) checks a building.
- **The Tablet** (thetablet.org) wants a login after a few paragraphs; its API
  (`wp-json/wp/v2/posts?search=<words>&_fields=link,date,title`) lists dated articles on
  closures and sales; `probe get` on one returns the opening paragraphs to quote.

## New lessons

Lessons map jobs reported, as written, for the next `integrate` to merge into *Bulletin publishers here* and *Rules settled*. Every map job reads them.

- Diocesan multisite bulletin pages list about 200 issues back to the previous year, and a link text can drop the year ("November 16," for `nov16_2025_...pdf` on stthomasaquinasbrooklyn.com): fetch dates it this year and picks it as current. Pin `filename=*_202[6-9]_*.pdf` when the page has a yearless link. (reconcile, 2026-11-12)
- Headed fetch:check (Chrome channel) can fail on a plain-http site with `net::ERR_BLOCKED_BY_CLIENT` (olcbrooklyn.org); the headless check reads it. (reconcile, 2026-11-12)
- `coverage --link` auto-matches a Mass finder entry by its roster street even when the pin rule put it on another church (massfinder:1165 went back to St. Teresa of Avila, Crown Heights): check `linked.written` after every `--link`. (reconcile, 2026-11-12)

## Rules settled for this diocese

Proposals are in `scratch/brooklyn-map-1/survey.json` for survey-review.

- A merger decree that keeps 'two churches for worship' is a lead, not a row decision: a merged parish's churches are one parish row only when the current bulletin covers both, and a pre-merger parish the directory still lists separately is reconciled to the merged row (roster link) rather than given its own row unless it still publishes its own bulletin. (accepted by survey-review, 002-survey-review, 2026-11-06)
- The Mass finder (mass.dioceseofbrooklyn.org) is not evidence for a Mass schedule or for a church having Mass; use it for coordinates and as a lead for places. Schedules come from the parish's bulletin or site. (accepted by survey-review, 002-survey-review, 2026-11-06)
- Eastern Catholic and Coptic churches GCatholic lists in Brooklyn and Queens are excluded as other-jurisdiction (their eparchies), each with a source naming the eparchy; they are not mapped under Brooklyn. (accepted by survey-review, 002-survey-review, 2026-11-06)
- The JFK airport chapel (Our Lady of the Skies) and similar chaplaincy chapels count as worship sites if they have public Mass; with no bulletin they go to excluded/ as no-bulletin, not closed. (accepted by survey-review, 002-survey-review, 2026-11-06)
- Cemetery chapels are treated the same way: one with public Mass listed on its Catholic Cemeteries page (`ccbklyn.org/our-cemeteries/<name>/`) and no bulletin is excluded as no-bulletin. GCatholic lists only St. John's, but the Holy Cross and Mount St. Mary pages may list Masses too. (map batch `q6-middle-village`, 2026-11-06)
- The diocesan archives' List of Parishes, which also lists chapels and apostolates with "Closed YYYY" notes, is a source for a chapel's listed status and contacts, not evidence that it has Mass. (map batch `q6-rego-park-elmhurst`, 2026-11-06)
- When a Mass finder place page for a merged parish lists its churches under 'All Worship Sites' but the roster line pairs one church's street with another's pin, link the massfinder entry to the church at its pin and give the other church its own record from the page's address. (map batch `b10-bensonhurst`, 2026-11-06)
- A GCatholic church left over from a merger may be a reused building under a new name: search its street address (`probe get` on `html.duckduckgo.com/html/?q=...`) and The Tablet before treating it as closed or as part of the merged parish. (map batch `b1-greenpoint`, 2026-11-07)
- Before leaving a fire-damaged or idle church in open/, grep the survey's saved decrees page (`scratch/brooklyn-map-1/001-survey/decrees.html`) for its name: it also links relegation decrees as scanned PDFs (`Decree-Relegation-*.pdf`, `Decree-of-Relegation-*.pdf`; read with `render.py`). (map batch `b2-clinton-hill-bedstuy`, 2026-11-07)
- GCatholic can list a merged-away church as a 'Chapel of <old name>' of the surviving parish while giving it the surviving church's address, Plus Code, phone and founding year: link that entry to the surviving church, and record the old building separately at the address the Mass finder or OSM gives. (map batch `b2-bushwick`, 2026-11-07)
- Mass finder place pages can fold two same-named churches into one entry (St. Teresa joins Classon Ave and Woodside): check the pin and the times before linking. A pin outside the diocese goes on an other-jurisdiction exclusion that carries the finder entry, citing GCatholic's 'Jurisdiction:' line. (map batch `b5-prospect-heights-bedstuy`, 2026-11-07)
- Read GCatholic's 'Jurisdiction:' line on every Eastern-rite church page before excluding it as other-jurisdiction: Coptic Catholic churches in the US give the Latin diocese ('Jurisdiction: Diocese of Brooklyn'), not an eparchy, so the Eastern Catholic rule above does not settle them; their treatment awaits the owner. (map batch `eastern-catholic`, 2026-11-12)

## Seeding precedents

Seed questions `seed-review` settled that no rule covered: the situation, the choice and the parishes. Later reviews in this diocese follow them; only the owner turns one into a rule.

- Add the Guadalupe novena's 7 PM Masses in the Lower Church, Dec 3, 5-7 and 9-10? → Include each night 7 PM. 44b5095d p5 (image): the novena box 'Comienza el Jueves 3 de Diciembre hasta el Viernes 10 de Diciembre 7:00 PM Lugar: Iglesia de Abajo' is followed by 'Santa Misa con reflexión del mensaje de la Virgen, Santo Rosario y exposición del Santísimo Sacramento'. That reads as each night's program. It also fits Dec 8, where the novena hour has a 7:00 PM 'Santa Misa en Español' (p2). This was hard: the banner sits between the novena box and the Dec 11 box, the p3 intentions list no 7 PM Mass Dec 3-6 (though they also leave out the Dec 5 retreat Mass), and the Thursday 7 PM charismatic prayer group meets in the same Lower Church on Dec 3 and 10. Included with the lean; 'Viernes 10' is a misprint for Thursday Dec 10. (st-matthias-ridgewood s31; 003-seed-review, 2026-12-03)
- Add a 7 PM novena Mass on First Friday Dec 4, besides the 7:30 PM Spanish First Friday Mass? → Leave out. 44b5095d p1 and the p3 intentions give Dec 4 a 7:30 PM Spanish Mass in the Iglesia de Abajo, the novena's own church, and the intentions list 6:30 and 7:30 PM only. A separate 7 PM Mass 30 minutes before it in the same church is unlikely; the novena night most likely joins the 7:30 Mass, as Dec 8's does the 7 PM holy-day Mass. Left out with the lean, consistent with s31. (st-matthias-ridgewood s38; 003-seed-review, 2026-12-03)
- Add the Friday Dec 11 7 PM Guadalupe Mass in the Upper Church? → Include. 44b5095d p5: 'Viernes 11 de Diciembre 7:00 PM Lugar: Iglesia de Arriba', the novena's closing night on the eve of the feast, directly under the 'Santa Misa' banner. Included with the lean. (st-matthias-ridgewood s39; 003-seed-review, 2026-12-03)
- Add a 9:30 AM Mass on Thursday Dec 3 (intentions), in place of the usual 9 AM? → Leave out; keep the weekly Thursday 9 AM. Left out, with the lean. 24bbf65a p1: the box gives Thursday 9am English, and Adoration and Confession start 'after the 9am Mass' at 9:30AM. The Thanksgiving issue's Thursday (d31fd915 p2) is 9:30AM, so the Dec 3 9:30AM (p2) reads as a carried-over line. The same pattern appears at two other parishes this week. (blessed-sacrament-jackson-heights s38; 030-seed-review, 2026-12-03)
- First-Tuesday Exposition 'Después de la Misa': after which Tuesday Mass? → First Tuesdays 8:00 PM, after the 7:30 PM Spanish Mass. 8:00 PM, with the lean. b838df0e p1 'Primer Martes: Despues de la Misa' is in Spanish, beside the Spanish evening expositions. Weak evidence: the website (stleo-queens.org/mass-times) says only 'First Tuesday: After Mass', in English, and names neither Mass. (st-leo-corona s27; 030-seed-review, 2026-12-03)
- The Hora Santa 'A los Pies del Maestro' is suspended for December: does that cancel the second-Wednesday 7 PM Exposition on Dec 9? → Cancel Dec 9 7 PM Adoration. Cancelled, with the lean, but the evidence is thin. b838df0e p7 suspends the Hora Santa for December without giving its day. No read issue names it elsewhere. The other monthly evening expositions do not fit: first Friday is confirmed for Dec 4 (p7), first Tuesday Dec 1 is past, and Thursday is at the unlisted chapel. That leaves the 2nd-Wednesday 7 PM Spanish exposition as the likeliest match. (st-leo-corona s28; 030-seed-review, 2026-12-03)
- Add the summer weekday 8 AM Mass (July - Labor Day) as a July-August season? → Mon-Fri 8 AM, July-August. Included as July-August, with the lean. 5f344e7c p1: 'July - Labor Day Monday - Friday: 8:00 A.M.'; the same box gives 7 and 9 AM for 'September - June'. The bulletin itself counts early September in the September schedule, so July-August matches its own months. (st-mel-flushing s16; 030-seed-review, 2026-12-03)
- Add Monday Eucharistic Adoration after the 9 AM Mass at 9:30 AM, and for which months? → Mondays 9:30 AM, September-June. Mondays 9:30 AM, September-June, with the lean. 5f344e7c p1: 'Each Monday after the 9:00 A.M. Mass'. There is no 9 AM Mass in summer, and the bulletin does not say what happens then. (st-mel-flushing s23; 030-seed-review, 2026-12-03)
- Dec 8 Chinese holy-day Mass: 12:30 PM (English and Chinese text) or 12:00 PM (Spanish text)? → 12:30 PM. 12:30 PM, with the lean. ddccb808 p3 '12:30 PM (in Chinese)' and p5 '中午 12:30（国语）' agree with each other and with the Sunday Chinese Mass time. Only the Spanish text (p4) says 12:00. (st-michael-flushing s20; 030-seed-review, 2026-12-03)
- Add the Dec 12 Our Lady of Guadalupe 7:30 AM Mass, and at which church? → Mary's Nativity. Mary's Nativity, with the lean. f962f58e p3 'OUR LADY OF GUADALUPE FEAST DAY SATURDAY, DECEMBER 12 ... MASS - 7:30 am' names no church. Mary's Nativity holds the parish's Spanish Mass. Missing: any statement of the church. (marys-nativity-st-ann-flushing s28; 030-seed-review, 2026-12-03)
- Add the Dec 5 Advent Reflection's 10:00 AM Mass at Mary's Nativity? → Leave out. Left out, with the lean. c8314101 p3: the Mass is part of a paid, registered formation day, and nothing says the public may attend. The regular Sat 9:00 Mass still stands that day. (marys-nativity-st-ann-flushing s29; 030-seed-review, 2026-12-03)
- Add a separate 2nd-Saturday 5 PM Tagalog Mass at Mary's Nativity? → Leave out. Left out, with the lean. f962f58e p1 '5:00 pm - Tagalog (2nd Saturday of the month)' is the same 5 PM slot in Tagalog that month, which the weekly Sat 5 PM (s9) already covers. Two 5 PM Masses in one church is implausible. (marys-nativity-st-ann-flushing s30; 030-seed-review, 2026-12-03)
- Add the Advent weeknight 6:40 PM Mass (Mon-Fri), and through which date? → Mon-Fri 6:40 PM, Nov 30 to Dec 23. Mon-Fri 6:40 PM, Nov 30-Dec 23, with the lean. 21f408f9 p7 graphic: 'During the Season of Advent ... Monday – Friday. Mass will be celebrated at 6:40 PM'. Dec 24 evening is Christmas Eve. (holy-family-fresh-meadows s23; 030-seed-review, 2026-12-03)
- Add Advent weeknight Adoration 'immediately after' the 6:40 PM Mass at 7:10 PM? → Mon-Fri 7:10 PM, no end, Nov 30 to Dec 23. 7:10 PM with no end, with the lean. p7: 'Adoration will start immediately after Mass' (R10 gives 7:10). The 8:00 PM on the graphic belongs to Confessions. (holy-family-fresh-meadows s28; 030-seed-review, 2026-12-03)
- Add Advent weeknight Confession, available after the 6:40 PM Mass until 8:00 PM? → Mon-Fri 7:10-8:00 PM, Nov 30 to Dec 23. 7:10-8:00 PM, with the lean. p7: 'Confessions will be available until 8:00 PM', within the same weeknight program after Mass. The Dec 7-8 cancellations (s38-s41) stand. (holy-family-fresh-meadows s33; 030-seed-review, 2026-12-03)
- Add a 9:30 AM Mass on Saturday Dec 12 (flea market flyer)? → Leave out. Left out, with the lean. 49fc462c p5: the single 'Holy Mass offered at 9:30am' sits under both flea-market days. 9:30 is the regular Sunday High Mass, and Saturday's regular Mass is 7 AM. (st-josaphat-bayside s35; 030-seed-review, 2026-12-03)
- Add the Padre Pio Prayer Group's first-Tuesday Holy Hour 7 PM and Ordinary Form Mass 8 PM? → First Tuesdays. Included, with the lean. 49fc462c p7 and 0e0903c1 p4: 'meets the 1st Tuesday of every month. (Holy Hour at 7:00 pm followed by Mass in the Ordinary Form at 8:00 pm.)'. Nothing limits who may attend, and the December cancellation is s38. (st-josaphat-bayside s36; 030-seed-review, 2026-12-03)
- Add the first-Friday line 'Holy Hour / Exposition & Benediction, 1st Friday @ 8:30 AM Mass'? → First Friday 8:30 AM Holy Hour. First Friday 8:30 AM Holy Hour, with the lean. 4706501e p4 lists 'Friday: Holy Hour / Exposition & Benediction / 1st Friday @ 8:30 AM'. It follows the same pattern as the Monday and Wednesday novenas '@ 8:30 AM', which come after the 8:00 Mass. The p1 box gives Friday only 8:00 AM, and the Dec 4 intentions list 8:00 AM and 7:00 PM, no 8:30 Mass. (ascension-elmhurst s15; 030-seed-review, 2026-12-03)
- Add a one-day 9:00 AM Mass on Thursday Dec 3 (the intentions list 9:00 AM, not the usual 8:30)? → Leave out (keep the weekly 8:30 AM). Left out, with the lean. The box gives Mon-Sat 8:30, and nothing announces a change. aabfd932 p3 'THURSDAY, November 26th 9:00 AM (Thanksgiving Day)' shows that the Dec 3 9:00 AM (5e91fd53 p3) is the holiday line carried over. Decided alike with blessed-sacrament-jackson-heights s38. (sacred-heart-of-jesus-glendale s21; 030-seed-review, 2026-12-03)
- Add a Midnight Mass at Incarnation (calendar: '12pm | INC & SGM | Midnight Mass' under Thu 12/24)? → Include, 12:00 AM Dec 25. 12:00 AM Dec 25, with the lean. f7d72f78 p6 calendar image: '12pm | INC & SGM | Midnight Mass' follows the 5pm Christmas Eve Mass. A noon 'Midnight Mass' is a misprint. With three priests listed (p1), a Mass at each church is feasible. The doubt: 'INC & SGM' could instead mean one joint Mass. (incarnation-st-gerard-majella-queens-village s22; 030-seed-review, 2026-12-03)
- Add a Midnight Mass at St. Gerard Majella (calendar: '12pm | INC & SGM | Midnight Mass' under Thu 12/24)? → Include, 12:00 AM Dec 25. 12:00 AM Dec 25, with the lean. Decided the same as s22: f7d72f78 p6 '12pm | INC & SGM | Midnight Mass', and the parish has three priests (p1). (incarnation-st-gerard-majella-queens-village s23; 030-seed-review, 2026-12-03)
- Add a 7 PM Mass on each remaining Guadalupe novena night (Dec 5-7, 9-11)? → Leave out. Left out, with the lean. aab39e74 p8 says only 'a Novena each night at 7PM in the Church'. The intentions call Dec 3 alone 'Novena and Mass' (p2), and they give Dec 4 a 7:30 PM First Friday Mass and Dec 5 only the 7 PM Filipino Mass. The st-matthias-ridgewood s31 precedent does not apply, because there the program named a Mass for each night. (our-lady-of-lourdes-queens-village s36; 030-seed-review, 2026-12-03)
- Advent Reconciliation Monday is printed as 'Monday, December 16' (Dec 16, 2026 is a Wednesday). Add it? → Leave out. Left out, with the lean. All three issues (aab39e74 p8) print 'Monday, December 16', which was the date in 2024. Brooklyn's 2026 Reconciliation Monday is Dec 21 (sacred-heart-of-jesus-bayside, st-fidelis and others), so neither Dec 14 nor Dec 16 is right, and this year's hours are not printed. (our-lady-of-lourdes-queens-village s47; 030-seed-review, 2026-12-03)
- Add the website's Thursday 7 PM Spanish Mass? → Leave out. Left out, with the lean. The schedule box of all three issues (aab39e74 p1) and the Nov 19 intentions (14910ed8 p2) have no Thursday evening Mass. The website names a former director, so it looks stale (R6). (our-lady-of-lourdes-queens-village s49; 030-seed-review, 2026-12-03)
- First-Friday Adoration in the Monastery Public Chapel: the bulletins' 8:30 AM-4:30 PM or the website's 9:00 AM-5:00 PM? → 8:30 AM-4:30 PM (bulletin). c53ce0a0 p1, the newest issue, and both older boxes print 'Adoration ... every First Friday: 8:30 am — 4:30 pm Monastery Public Chapel'. The newest bulletin outweighs the website's 9-5. Luna read the same. (immaculate-conception-jamaica s26; 047-seed-review, 2026-12-04)
- Add the website's Monday-Friday 11:00 AM Mass at the Passionist Monastery? → Mon-Fri 11:00 AM. R6: the parish's own Mass Times page (iccjamaica.org/mass-times: 'Monday to Friday at the Monastery Mass 11:00 AM') matches every other line of the Nov 29 box and places the Mass on the parish campus. A missing bulletin line is not a conflict. Hard because no bulletin prints it, and nothing confirms the community Mass is public. Included with the lean. (immaculate-conception-jamaica s27; 047-seed-review, 2026-12-04)
- First-Friday Adoration: 1:30-6:30 PM (events page) or after the 12:05 PM Mass (schedule box)? → First Fridays 1:30-6:30 PM. a33760dd p8 Upcoming Events: '1ST FRIDAYS & 3RD FRIDAYS 1:30 PM – 6:30 PM, Benediction at 6:30 PM'. The p1 box says 'First Friday after 12:05PM Mass'. The clock times are specific and match the settled third-Friday slot s25, so went with the lean. Hard: exposition may really begin at about 12:35 with the hour before 1:30 unlisted, but nothing prints 12:35-1:30. (st-nicholas-of-tolentine-jamaica s26; 047-seed-review, 2026-12-04)
- Thursday all-day Adoration: start 9:15 AM (after the 8:45 Mass); does it end at 7:00 PM with the Holy Hour and Benediction? → Thursdays 9:15 AM-7:00 PM. 2eb30cfe p1: 'Thursday: Exposition after the 8:45 am Mass / Holy Hour w/ Benediction 6:00 pm - 7:00 pm'. p4: 'All Day Eucaristic Adoration ... EVERY THURSDAY'. The church closes Thursday at 7:30 PM. Benediction at 7 closes the exposition, so 9:15 AM (R10) to 7:00 PM. (st-mary-gate-of-heaven-ozone-park s20; 047-seed-review, 2026-12-04)
- Add the three monthly Holy Hours in St. Joseph's Chapel in the Convent, at St. Teresa? → Include at St. Teresa. 2e71d16c p1: 'Holy Hours ... Each in St. Joseph's Chapel in the Convent'. p3 ties the Convent to St. Teresa ('GIRL SCOUTS TROOP 4206 @ ST. TERESA: ... in the Convent'), and the rectory shares St. Teresa's address (109-26 130th St). Missing: an address for the convent. Included at St. Teresa with the lean. (st-teresa-of-avila-st-anthony-of-padua-south-ozone-park s13; 047-seed-review, 2026-12-04)
- Dec 8 Immaculate Conception at St. Benedict Joseph Labre: add a 9:30 PM bilingual Mass as printed, or read it as the weekly 9:30 AM Mass? → Leave out; the weekly 9:30 AM Mass covers it. 067e768c p3 prints 'Mass at St. Benedict Joseph Labre 9:30 PM (Bilingual)' once. SBJL's weekday Mass is 9:30 AM (p6), and HCJ's list beside it gives its usual morning 8:30 plus an evening Mass. A 9:30 PM Mass would be unusual. If 9:30 AM was meant, the weekly slot already covers it. Left out with the lean. Hard: the print is clear, so a real late Mass would be missed. (holy-child-jesus-st-benedict-joseph-labre-richmond-hill s32; 047-seed-review, 2026-12-04)
- Add a Saturday 8:00 PM Mass (listed only in the Mass intentions)? → Leave out. Leaning per C1. 10a28602 p3 lists '8:00PM - Por los Feligreses de St. Elizabeth' each Saturday, always the pro populo intention. The p1 box and the website list Saturday only at 9:00 AM and give no evening Mass. Hard: it repeats every week (R35), but the parish never publishes it as a public Mass. (st-elizabeth-ozone-park s14; 047-seed-review, 2026-12-04)
- Add the Couples Mass as a first-Wednesday 7:00 PM Mass, or only Dec 2? → First Wednesdays 7:00 PM. 689ffbe8 p4: 'Couples Mass Wednesday, December 2, 2026 7:00 PM All are welcome!'. Dec 2 is a first Wednesday, and olghb.org/mass lists 'Couples Mass First Wednesday of the month' (R6). The time comes from one occurrence only. (our-lady-of-grace-howard-beach s18; 047-seed-review, 2026-12-04)
- Saturday Confession: 3:00-3:45 PM (bulletin) or 3:00-4:00 PM (website)? → Sat 3:00-3:45 PM. 94f525ff p1: 'Saturday 3:00 pm-3:45 pm or by appointment', the parish's own printed figure, which also ends before the 4:00 PM Mass. The website says 3-4. The newest two issues print no Confession time. (our-lady-of-grace-howard-beach s19; 047-seed-review, 2026-12-04)
- Add the Dec 8 'Hour of Grace' 12:00-1:00 PM as Adoration? → Leave out. 689ffbe8 p8: 'HOUR OF GRACE 12:00 PM TO 1:00 PM Following by MASS AT 1:00 PM'. The text never says Adoration, Exposition or Holy Hour; only the decorative picture shows a monstrance. The Hour of Grace is a Marian prayer hour (R24). Left out with the lean. (our-lady-of-grace-howard-beach s20; 047-seed-review, 2026-12-04)
- First Friday 'Holy Mass and exposition of the Blessed Sacrament. 8:30am' at Christ the King: add first-Friday Adoration at 8:30 AM? → First Fridays 8:30 AM. cc55f333 p1 prints first-Friday exposition at 8:30am at both churches. Christ the King's Mass that day is 8:00 (p2 'Friday Dec. 4: 8:00am For The People of Christ The King'), so 8:30 there is exposition after Mass (also R10's time). (christ-the-king-st-mary-magdalene-springfield-gardens s21; 047-seed-review, 2026-12-04)
- First Friday 'Holy Mass and exposition ... 8:30am' at St. Mary Magdalene: when does Adoration start? → First Fridays 9:00 AM (after the 8:30 Mass). At St. Mary Magdalene, 8:30 is the Mass itself (cc55f333 p2 'Friday Dec. 4 ... 8:30am For The People of St. Mary Magdalene'), so exposition follows it at 9:00 (R10). Decided alike with s21: exposition follows that church's first-Friday Mass. (christ-the-king-st-mary-magdalene-springfield-gardens s22; 047-seed-review, 2026-12-04)
- First Friday 'Holy Mass and exposition ... 8:30am at Christ the King and St. Mary Magdalene': is there a first-Friday 8:30 AM Mass at Christ the King? → Leave out (keep the weekly 8:00 AM Mass). The Dec 4 (first Friday) intentions (cc55f333 p2) give Christ the King only 8:00am, and the box gives its weekdays 8:00am. Luna's reading of the 8:30 as a Mass at both churches doesn't fit the intentions. Keep the weekly 8:00. (christ-the-king-st-mary-magdalene-springfield-gardens s23; 047-seed-review, 2026-12-04)
- At which church are the weekday Masses (Mon-Fri 12:10 PM, Mon-Thu 7:00 PM, Fri 7:30 PM Spanish)? → St. Mary Star of the Sea. 2cdca025 p2 names a church only for the Sunday Masses. St. Mary is the main church at the rectory address (1920 New Haven Ave), the website puts the Saturday Mass there, and 9cf02b51 p1 calls St. Gertrude the mission. Missing: any source naming the weekday church. St. Mary with the lean. (st-mary-star-of-the-sea-st-gertrude-far-rockaway s8; 047-seed-review, 2026-12-04)
- At which church are Saturday Confessions 3:30-4:30 PM? → St. Mary Star of the Sea. No church named (2cdca025 p2 'Saturdays 3:30 to 4:30 PM'). St. Mary, the main church, decided alike with s8. (st-mary-star-of-the-sea-st-gertrude-far-rockaway s18; 047-seed-review, 2026-12-04)
- At which church is Friday Exposition 1:00-7:00 PM? → St. Mary Star of the Sea. No church named (2cdca025 p2 'Every Friday 1:00 PM to 7:00 PM'). St. Mary, decided alike with s8. (st-mary-star-of-the-sea-st-gertrude-far-rockaway s19; 047-seed-review, 2026-12-04)
- Add first-Sunday Exposition 2:30-3:30 PM, and at which church? → First Sundays at St. Mary Star of the Sea. 9cf02b51 p2 'First Sundays 2:30 - 3:30 PM', and the current website still lists it. Neither issue's week holds a first Sunday (R11/R12), so the newest box's omission alone doesn't end it. St. Mary as for s8. (st-mary-star-of-the-sea-st-gertrude-far-rockaway s20; 047-seed-review, 2026-12-04)
- Add the extra confessions of Wed Nov 25 (6:00 and 7:45 PM) and Sat Nov 28 (12:00 PM), and at which church? → St. Mary Star of the Sea. 2cdca025 p1 'Extra Confession this week: Wednesday November 25: 6:00pm & 7:45pm Saturday November 28: 12:00pm', on or after as_of (R16). No church named, so St. Mary, decided alike with s8. (st-mary-star-of-the-sea-st-gertrude-far-rockaway s21; 047-seed-review, 2026-12-04)
- Add the Dec 8 Immaculate Conception 7:30 PM bilingual holy-day Mass? → Dec 8 7:30 PM. 58656f7e p1 box: 'Holy Days: 8:00AM & 12:00PM, 7:30PM (Bilingual)', and the website gives the same standing times. p8 puts the Dec 8 solemnity after the 6 PM Guadalupe novena, which confirms an evening celebration that day. The 8:00 and 12:00 are already weekly Tuesday Masses. Missing: a Dec 8-specific print of 7:30. Included with the lean. (our-lady-of-mount-carmel-astoria s23; 076-seed-review, 2026-12-04)
- Add the Dec 12 Our Lady of Guadalupe 7:00 PM Mass at the church? → Dec 12 7:00 PM. 58656f7e p9 (image): 'SABADO 12 DE DICIEMBRE Procesion 6:00 pm | Misa 7:00 pm | Festival 8:00 pm', and below it 'Auditorio parroquial / Musica y Convivencia | Bailes folcloricos'. The hall line belongs to the festival. 23-20 Newtown Ave is next to the church (23-25). Mass most likely in the church. Included with the lean. (our-lady-of-mount-carmel-astoria s24; 076-seed-review, 2026-12-04)
- Add the Adoration Chapel (28-47 43rd St, the parish's Religious Education building) daily 8 AM-8 PM at St. Joseph? → Daily 8 AM-8 PM. 45bfe302 p1 (all three issues): 'The Adoration Chapel is open daily, from 8:00 AM - 8:00 PM All are welcome.' The website puts it at 28-47 43rd St, around the corner from the church (43-19 30th Ave) on the parish block, and says only that entry after 4 PM uses a parish key fob. Included 8 AM-8 PM with the fob in the note, with the lean. Hard: the address differs from the church's, and after 4 PM access is limited. (st-joseph-astoria s21; 076-seed-review, 2026-12-04)
- Add the Novenas de Navidad 'con Misas' each night Dec 15-23 at 7 PM in the Salón Carlo Acutis (rectory basement)? → Each night 7 PM. fe74fa0c p4: 'Novenas de Navidad Con Misas y Aguinaldos / Del 15 al 23 de diciembre 7:00 PM / Salon Carlo Acutis (Sotano de la Rectoria) 31-30 61 calle', which reads as a Mass each night. This is as in st-matthias-ridgewood s31, where the program names the Masses. Luna read the same. The hall is in the rectory at the church's address. Hard: a parish hall is an unusual place for Mass, and no single night is called a Mass. Included with the lean. (corpus-christi-woodside s22; 076-seed-review, 2026-12-04)
- Add Christmas Eve and Christmas Day Masses from the music-sponsor flyer (Dec 24 6:30 PM and Midnight; Dec 25 8:30, 10:30 AM, 12:00, 1:30 PM)? → Leave out until the Christmas schedule is printed. 1f6142cf p10 is a music-sponsor appeal ('Christmas Eve 6:30pm-Trumpet and Timpani $250 / Midnight- Trumpet and Timpani $250'). It never says Mass, and no Christmas Mass schedule is printed yet. Left out, with the lean. Update mode will read the real schedule. (st-sebastian-woodside s27; 076-seed-review, 2026-12-04)
- Add Confession after the Tue-Thu 9:30 AM Mass, offered 'by request', at 10:00 AM? → Tue-Thu 10:00 AM. No rule settles it. C5 leans include. c49b1f11 p1 (all three issues): 'Reconciliation/Confession ... by request after weekday Mass', the C5 case of confession on request after Mass. R10 gives 10:00 AM after the 9:30 Tue-Thu Mass. Included with the note, with the lean. Decided alike with basilica-of-regina-pacis s15. (st-mary-star-of-the-sea-carroll-gardens s7; 076-seed-review, 2026-12-04)
- Add the Lenten Wednesday Holy Hours the website lists (Feb 17, Feb 24, Mar 10, 17, 24, 2027) at 6:30 PM? → Include at 6:30 PM. sasfx.org/eucharistic-adoration lists these Lenten Wednesdays in the same dated Holy Hour list as the first-Wednesday dates, under 'The next Holy hour is listed below'. Its only stated time is 'first Wednesday at 6:30pm'. Missing: a time printed for the Lenten dates themselves. Included at 6:30 PM, with the lean. (st-augustine-st-francis-xavier-park-slope s22; 076-seed-review, 2026-12-04)
- Immaculate Conception notice says 'Monday, December 8th' (Dec 8, 2026 is a Tuesday) with 'Monday-7:30pm in Spanish, Tuesday-8:30am English'. Add a 7:30 PM Spanish Mass, and on which date? → Mon Dec 7 7:30 PM (vigil). 84bb627b p3: 'Solemnity of the Immaculate Conception on Monday, December 8th ... Monday-7:30pm in Spanish Tuesday-8:30am English'. Dec 8, 2026 is a Tuesday. Read as a Monday Dec 7 evening vigil plus the Tuesday Dec 8 morning, the two lines fit 2026. In 2025, when Dec 8 was a Monday, the Tuesday line would fall after the feast. The weekly Tue 8:30 covers the morning. Luna read the same. Included with the lean. (st-john-the-evangelist-st-rocco-south-slope s13; 076-seed-review, 2026-12-04)
- Add the 'Hora Santa 2 pm' (Spanish column, under Primer Sábado) as a first-Saturday 2:00 PM Holy Hour? → First Saturdays 2:00 PM. 5467be90 and b07dcc7b p2, Spanish column: 'PRIMER SABADO: El Rosario ... despues de la Misa de las 12:10 pm / Hora Santa 2 pm', the last line of the first-Saturday block. Luna read the same. The English box omits it, and neither end nor Upper/Lower Church is printed. First Saturdays 2:00 PM, with the lean. (basilica-of-our-lady-of-perpetual-help-sunset-park s36; 076-seed-review, 2026-12-04)
- St. Agatha's intentions print '6:30 PM: NO HABRÁ MISA' for Thursday Dec 3. Record a cancellation of that evening's 6:30 PM Mass? → Leave out (a line carried over from Thanksgiving week). 406aed5f p2: St. Agatha's Thu Dec 3 has '6:30 PM: NO HABRA MISA', the same line as Thanksgiving (fc8c4af5 p2 Nov 26). The St. Michael column for Dec 3 also carries its Thanksgiving '10:00 AM'. No notice gives a reason, and the new p8 flyer runs Thursday exposition 5:30-6:30 into the evening Mass. Hard: the words are explicit, and the St. Agatha column's morning line was updated to 8:00. No cancellation recorded, with the lean. (st-agatha-sunset-park s30; 076-seed-review, 2026-12-04)
- Add the Wednesday 10:00 AM Chinese Mass from the schedule box, and where is it? → Wednesdays 10:00 AM at St. Agatha church. 406aed5f p1 (St. Agatha's own front page, all three issues): 'Wednesday 10:00 AM (Chinese)'. Like the weekend lines, it names no place, and only the 8 AM line says Convent. St. Agatha's Wednesday intentions omit it, but R39 says a missing intention proves nothing. Luna read the same. At the church, with the lean. (st-agatha-sunset-park s31; 076-seed-review, 2026-12-04)
- The Parish News flyer offers 'Exposition of the Blessed Sacrament every Thursday from 5:30 pm to 6:30 pm'. Add it at St. Agatha? → Thursdays 5:30-6:30 PM at St. Agatha. 406aed5f p8 flyer (English/Spanish/Chinese): 'Every Thursday from 5:30 pm to 6:30 pm'. It ends exactly when St. Agatha's Thursday 6:30 PM Spanish Mass begins, and St. Michael has no Thursday evening Mass. Doubt: the flyer names no church. At St. Agatha, with the lean. (st-agatha-sunset-park s32; 076-seed-review, 2026-12-04)
- The same flyer offers Exposition 'Every 1st Friday of the Month after morning Mass All Day'. Add first-Friday Adoration at St. Agatha? → Leave out (matches St. Michael's first-Friday Adoration). 406aed5f p8: 'Every 1st Friday of the Month after morning Mass All Day'. This matches St. Michael's website (1st Friday 9:30 AM-6:30 PM, after its 9 AM Mass). St. Agatha's morning Mass is at the convent, another address. Left out, with the lean. This splits one flyer between two churches, but each half fits only one of them. (st-agatha-sunset-park s33; 076-seed-review, 2026-12-04)
- The Guadalupe feast box gives '12/11/26 En la Iglesia de arriba ... 7:00 PM: Santa Misa' without naming St. Agatha or St. Michael. Add a Dec 11 7:00 PM Mass at St. Agatha? → Dec 11 7:00 PM at St. Agatha (upper church). 406aed5f p7: '12/11/26 En la Iglesia de arriba 6:00 PM: Santo Rosario 7:00 PM: Santa Misa / En la Iglesia de abajo Un compartir'. St. Agatha is the church shown to have a lower church (fc8c4af5 p8 'Iglesia de abajo / Lower Church'). The St. Agatha-only p1 and the Guadalupe box share the trilingual layout. Hard: St. Michael's Friday 7 PM Spanish Mass would fit too, and the 6 PM Rosary overlaps St. Agatha's Friday 6:30 Mass. At St. Agatha, with the lean. (st-agatha-sunset-park s34; 076-seed-review, 2026-12-04)
- Add weekday Confession on request after the 8:30 AM Mass, at 9:00 AM? → Mon-Fri 9:00 AM, on request. No rule settles it. C5 leans include. 36783397 p7 (all three issues): 'Every weekday morning after Mass, you may ask the Priest for Confession.' That is C5's 'let Father know' case. R10 gives 9:00 after the 8:30 Mass, Mon-Fri, with Saturday's own 4 PM Confession. Included, with the lean. Decided alike with st-mary-star-of-the-sea-carroll-gardens s7. (basilica-of-regina-pacis-dyker-heights s15; 076-seed-review, 2026-12-04)
- First Saturday Dec 5: does the vigil (Adoration) move from 8 PM to 9 AM this month? → Moves to 9 AM Dec 5. 408001f0 p3: 'I-sza Sobota miesiaca (modlitewne czuwanie rozpocznie sie w tym miesiacu wyjatkowo o godz. 9AM)'. The notice explicitly marks a one-off change. The p2 '8:00 CZUWANIE' line for Dec 5 matches the usual template. On Dec 5 the 7 AM Rorate replaces the 9 AM Mass, leaving 9 AM free. The same sentence writes '6:00PM', so AM/PM is deliberate. Doubt: 9AM could be a misprint for 9 PM. Moved to 9 AM Dec 5, with the lean. (st-frances-de-chantal-borough-park s38; 076-seed-review, 2026-12-04)
- Reconciliation Monday Dec 21 (2-4 PM and 6-8 PM, no church named): add at Our Lady of Angels? → At OLA, Dec 21 2-4 PM and 6-8 PM. b634bab2 p3: OLA's own pastor's column says 'Dec 21 Reconciliation Monday. Confessions will be heard from 2pm to 4pm and again from 6pm to 8pm.' Its Dec 8 and Christmas lines beside it are OLA's times. St. Anselm's own column (baea0601 p3) lists the shared Advent events but has no Reconciliation Monday. Missing: the column never names the church. (our-lady-of-angels-bay-ridge s26; 093-seed-review, 2026-12-04)
- Add Wednesday 6 PM Confession during the Hora Santa? → Wednesdays 6:00 PM, during the Hora Santa. All three issues' calendars (b52fdcd5, 4eba2866, d6cf6055 p3) print '6pm Hora Santa/Rosario/Confesión' every Wednesday. Confession during Adoration takes the Adoration's times (POLICY, R10): 6:00 PM with no end, matching s14. (st-andrew-the-apostle-bay-ridge s15; 093-seed-review, 2026-12-04)
- Saturday Eucharistic Adoration 'Every Saturday at 11AM', Benediction 12:30PM: start at 11:00 as printed, or after the 11 AM Mass? → Sat 11:00 AM-12:30 PM as printed. baea0601 p1 (all three issues): 'Eucharistic Adoration: Every Saturday at 11AM / Benediction: 12:30PM'. A printed clock time wins (POLICY, Times). Hard: the Saturday Mass is also at 11:00, and the same box's 'Rosary: Prayed at 8:30AM' sits on the weekday Mass time. So 11AM may only mean 'at the 11 AM Mass', with exposition really starting about 11:30. Nothing prints 11:30. (st-anselm-bay-ridge s14; 093-seed-review, 2026-12-04)
- Add the first-Friday 12 Noon Cenacle (with Exposition and Benediction) as Adoration at 12:00 PM? → First Fridays 12:00 PM. 709f8ae7 p1 (image, all three issues): 'First Friday of the Month: Cenacle at 12 Noon (Includes Exposition of the Blessed Sacrament and Benediction)'. The noon start is printed and no end is given, so 12:00 PM with no end. Doubt: POLICY's Final source checks warn that an event including Adoration doesn't fix exposition's own start. (shrine-of-st-bernadette-dyker-heights s21; 093-seed-review, 2026-12-04)
- Add the weekly Thursday Eucharistic Adoration, 9:30 AM to 6:45 PM (Benediction), begun Nov 5? → Thursdays 9:30 AM-6:45 PM. 3a98da48 p4: 'Weekly Eucharistic Adoration. Beginning Thursday, November 5, 2026. EVERY THURSDAY ... 9:30 AM Exposition ... 6:45 PM Reposition & Solemn Benediction', with sign-ups for hours. This is a new standing program and nothing ends it. Luna read the same. Missing: a print in the newest (Nov 8) issue. (st-finbar-bath-beach s13; 093-seed-review, 2026-12-04)
- Saturday Confession is printed '3:30pm - 3:30pm' at both churches; the website says 3:00pm-3:30pm. Which time? → Sat 3:00-3:30 PM. 72525d93 p1 (checked on the rendered page) prints 'CONFESSIONS: Saturday 3:30pm - 3:30pm' in both church columns, an impossible range. The parish site, whose other lines match the box, gives 3:00-3:30. That shares the printed 3:30 and ends before both churches' 4:00 PM vigils. (most-precious-blood-ss-simon-and-jude-gravesend s33; 093-seed-review, 2026-12-04)
- Add a 10:30 AM Mass at St. Dominic on Saturday Dec 5 (intentions: 'Padre Pio')? → Dec 5 10:30 AM. 78876108 p2: 'Saturday, December 05: ... 10:30 D Padre Pio'. It is a dated public intentions line at St. Dominic, which has no Saturday Mass in the box to conflict with (C1 does not apply). Nothing limits attendance, as with the Padre Pio Mass at st-josaphat-bayside s36. Doubt: it may be a prayer group's Mass. (st-athanasius-st-dominic-bensonhurst s27; 093-seed-review, 2026-12-04)
- Add first-Friday Exposition after the 9:00 AM Mass until Benediction at 3:00 PM (website devotions page), at St. Athanasius? → Leave out. Only the website's devotions page has it ('First Friday: Exposition ... after last morning Mass concluding with Benediction at 3:00 p.m.') and it names no church. The bulletin's monthly Adoration box (78876108 p3, all three issues) and the site's own Mass Times page list only the first- and fourth-Thursday 7 PM hours. (st-athanasius-st-dominic-bensonhurst s28; 093-seed-review, 2026-12-04)
- Wednesday morning Mass: 9:00 AM (week at a glance, intentions) or 8:30 AM (schedule box)? → Wednesdays 9:00 AM. The week at a glance gives 'Wednesday 9:00 AM: Mass in English' in all three issues (ed86cf6a, d40489d7, 906130b8 p2). The intentions of Nov 18 and Nov 25 (p3) list Wednesday 9:00 between the Tuesday 6:30 PM and the Thursday 8:30 (R35). Only the Dec 2 intentions say 8:30; the box's 'Monday thru Friday 8:30' reads as generic. Hard: the glance is unreliable elsewhere (it writes 6:00 for the 6:30 Spanish Masses). (shrine-church-of-our-lady-of-solace-coney-island s8; 093-seed-review, 2026-12-04)
- Friday Dec 4 (novena night): add a 6:00 PM Spanish Mass (week at a glance and intentions), besides the weekly 6:30 PM? → Leave out (weekly 6:30 PM covers it). ed86cf6a p2 '6:00 PM: Misa en español y Novena': the glance writes 6:00 for every Tuesday and Friday Spanish Mass (d40489d7 p2), and the box and intentions give 6:30. The Dec 4 intentions' 6:00 PM is the one real change. A second Mass 30 minutes apart is implausible, so the weekly 6:30 covers the night, in the spirit of st-matthias-ridgewood s38. Doubt: the Mass may truly start at 6:00 that night. (shrine-church-of-our-lady-of-solace-coney-island s12; 093-seed-review, 2026-12-04)
- Add the website's First Friday 7:00 PM Votive Mass of the Sacred Heart? → Leave out. Against the lean. 4a7fe8fc p2 lists every Mass time of the week, blank ones included ('Thursday, December 3: 9:00 AM', and the '1:00 PM Ukrainian Divine Liturgy'). For first Friday Dec 4 it gives only '9:00 AM'. That makes the omission a real conflict with the website line (R6), not a missing mention, unlike immaculate-conception-jamaica s27. The p7 calendar puts only Scouts in the gym at 7 PM. Doubt: the site matches every other line of the box, so a monthly Mass left out of a weekly template is possible. (st-brendan-midwood s29; 093-seed-review, 2026-12-04)
- Add the Ukrainian Catholic Mission's Byzantine Divine Liturgy, Saturdays and Sundays 1:00 PM, at St. Brendan? → Sat & Sun 1:00 PM. 4a7fe8fc p1 (all three issues): 'Byzantine Rite Divine Liturgy (Ukrainian) Saturday & Sunday — 1:00 pm' in St. Brendan's own box, and the Dec 5 intentions list it (p2). It is a public Catholic Eucharistic liturgy at the church. Included with the rite named in the note, consistent with guardian-angel-brighton-beach's settled Ukrainian Mass. POLICY is silent on Eastern rites (flagged). (st-brendan-midwood s26; 093-seed-review, 2026-12-04)
- First-Friday Exposition after the 9:00 AM Mass: does it end with Benediction at 11:00 AM, or run through an 11:00 AM Holy Hour? → First Fridays 9:30-11:00 AM. f525680c p1 (all three issues): 'First Fridays, following the 9:00 am Mass. Angelus and Benediction at 11:00am.' Benediction closes exposition. The newest calendar's '11:00AM Holy Hour & Benediction' (p4) reads as the closing line. (st-edmund-homecrest s11; 093-seed-review, 2026-12-04)
- Add the Advent Sunday Exposition and Holy Hour 'one-half hour prior to the Masses on Sunday Morning' (8:00 and 11:00 AM), and for which Sundays? → Sundays 8:00-8:30 and 11:00-11:30 AM, Nov 29-Dec 20. f525680c p3 (two issues): 'Exposition ... and a Holy Hour will be held each Sunday during Advent one-half hour prior to the Masses on Sunday Morning'. POLICY's 'N minutes before Mass' gives 8:00-8:30 and 11:00-11:30. Advent runs Nov 29-Dec 20. Doubt: it is called a Holy Hour although only half an hour is given. (st-edmund-homecrest s12; 093-seed-review, 2026-12-04)
- Is the Friday 9:30 AM Mass at St. Margaret Mary (Dec 4, first Friday) a first-Friday Mass, or Dec 4 only? → First Fridays 9:30 AM. 47c9af51 p2: the 'FIRST FRIDAY' box ties 'HOLY HOUR: after 9:30 a.m. Mass at St. Margaret Mary' to this Mass, and the settled first-Friday Holy Hour s14 depends on it. The older issues' weeks hold no first Friday (R11). Missing: a second first Friday to confirm it. (st-mark-st-margaret-mary-sheepshead-bay s15; 093-seed-review, 2026-12-04)
- Where is the Monday-Friday 12:00-1:00 PM Holy Hour? → St. Mark. 47c9af51 p1 Devotions: 'Holy Hour 12:00 p.m. - 1:00 p.m. Monday - Friday' names no church. St. Mark holds the weekday Masses, and the first-Friday Exposition starting at the same noon is at St. Mark (p2 'EXPOSITION: Noon to 3:00 p.m. at St. Mark'). St. Margaret Mary has only a Wednesday weekday Mass. (st-mark-st-margaret-mary-sheepshead-bay s16; 093-seed-review, 2026-12-04)
- Add the Immaculate Conception vigil Mass, 7:30 PM at Mary Queen of Heaven, printed 'Monday December 6th'? On which date? → Mon Dec 7 7:30 PM. Mon Dec 7, with the lean. f8904018 p3: '7:30pm Immaculate Conception Vigil Mass at Mary Queen of Heaven Church on Monday December 6th'. The p1 box gives MQH a holy-day 'Vigil: 7:30 pm'. Every other date in that letter matches its 2026 weekday ('Saturday December 12th', 'Sunday December 13th', 'Mondays ... December 7'), so '6th' is the misprint, not 'Monday'. Read by weekday, as in st-john-the-evangelist-st-rocco-south-slope s13. (mary-queen-of-heaven-st-bernard-mill-basin s31; 107-seed-review, 2026-12-05)
- The Dec 8 notice 'Masses will be at 8:30am and 7:00pm' names no church. Add the 7:00 PM Mass at St. Bernard? → Dec 8 7:00 PM at St. Bernard. At St. Bernard, with the lean. f8904018 p1 St. Bernard column: 'HOLYDAYS 8:30 am, 7:00 pm', exactly the notice's times. MQH's are 8:00, 10:00 and a 7:30 vigil. 8:30 is St. Bernard's weekly Tuesday Mass. (mary-queen-of-heaven-st-bernard-mill-basin s33; 107-seed-review, 2026-12-05)
- Add the Dec 5 Advent Retreat's 8:00 AM Mass at Holy Innocents? → Leave out. Leave out, against the lean. b6865320 p2 HI intentions give Sat Dec 5 '7:45am: For health and Birthday blessings for Marie Agnant', so the weekly 7:45 Mass happens that morning in the same church. A second Mass 15 minutes later is implausible: the retreat most likely opens with the 7:45 Mass (or that Mass slips to 8:00), and the weekly s16 covers it. This is in the spirit of st-matthias-ridgewood s38 and shrine-church-of-our-lady-of-solace-coney-island s12. Doubt: the flyer (p7) clearly prints 'starting with Mass @ 8 am'. Decided alike with st-fortunata s28. (our-lady-of-refuge-holy-innocents-flatbush s42; 107-seed-review, 2026-12-05)
- Add Saturday Confession 4:00-4:45 PM in the Lower Church (website only)? → Leave out. Leave out, with the lean. All three issues' box (3974ba0a p1): 'CONFESSIONS / CONFESIONES By appointment.' The website's Sat 4:00-4:45 comes from a page whose two Sunday Mass times (11:15, 1:00) are already out of date. (st-jerome-flatbush s17; 107-seed-review, 2026-12-05)
- Add Friday Adoration after the 9:00 AM Mass to Benediction at noon (9:30 AM-12:00 PM)? → Fridays 9:30 AM-12:00 PM. Fridays 9:30 AM-12:00 PM, with the lean. e4673413 p1 (Nov 15) 'Every Friday after the 9:00 AM Mass with Benediction at Noon' (luna read the same), and the website says the same. The newer covers dropped the whole weekday box, so the omission is a missing mention. R10 gives 9:30. (st-jerome-flatbush s18; 107-seed-review, 2026-12-05)
- Add third-Friday 7:00 PM Spanish Eucharistic Adoration (website only)? → Leave out. Leave out, against the lean. The parish's own Eucharistic Adoration box (e4673413 p1, an issue whose week holds third Friday Nov 20) lists only Friday morning Adoration. The website line comes from a page that is stale on two Sunday Mass times (R6: doubt about whether the service continues). Doubt: monthly services are often left out of a standing box. (st-jerome-flatbush s19; 107-seed-review, 2026-12-05)
- Add a Dec 8 (Immaculate Conception) 7:30 PM bilingual holy-day Mass at Holy Family? → Dec 8 7:30 PM. Dec 8 7:30 PM, with the lean. holyfamilystlaurence-brooklyn.org/mass-times: 'Holy Family Worship Site ... Holy Days of Obligation: 9am, 7:30pm (bilingual)'. The page matches the 0dd897fe p2 box line for line and links the current issues (R6). Treated like the standing holy-day times in our-lady-of-mount-carmel-astoria s23 and MQH s32. Missing: any bulletin print of the holy-day line. (holy-family-st-laurence-canarsie s26; 107-seed-review, 2026-12-05)
- Add a Saturday 8:30 AM Mass (intentions and the Hail Mary notice; the week list gives Saturday only 5:30 PM)? → Second Saturdays 8:30 AM. Second Saturdays 8:30 AM, against the lean (every Saturday). The p2 week list names each day's Masses ('Friday ... 8:30 AM Mass / Saturday ... 5:30 PM Mass') and gives no Saturday morning Mass for Nov 21 (3a2260db) or Nov 28 (a6ab467f), both third/fourth Saturdays. The Saturday 8:30 intention lines are always 'No Mass Intentions', a template (R39). The only real evidence is a6ab467f p3: '1,000 Hail Mary's every second Saturday of the month after the 8:30 AM Mass the next one will be on December 12th'. Luna read the same. Doubt: the notice may mean a regular Saturday Mass that the week list leaves out. (our-lady-of-miracles-canarsie s11; 107-seed-review, 2026-12-05)
- Friday Exposition: every Friday 9:30 AM-12 Noon (p4 box, website), or only first Fridays after the 8:30 AM Mass until noon (p3 notice)? → First Fridays 9:00 AM-12:00 PM. First Fridays 9:00 AM-12:00 PM, with the lean. a6ab467f p3: 'BEGINNING NEXT MONTH OCTOBER Exposition ... WILL BE Every FIRST Friday OF THE MONTH after the 8:30AM mass till 12 Noon. OTHER FRIDAYS WILL ONLY BE HOLY HOUR.' That is an explicit change; the p4 'Every Friday, from 9:30 AM' and the website read as standing text not yet updated (R40). R10 gives 9:00. The other Fridays' Holy Hour has no time. (our-lady-of-miracles-canarsie s12; 107-seed-review, 2026-12-05)
- Add the website's Adoration Chapel hours (Mon-Fri 8:45 AM-6:00 PM, Sat 9:30 AM-12:00 PM) at the church? → Include the website hours. Include, with the lean. shrinechurchofsaintjude.org/mass-sacraments/mass-times 'Adoration Hours Monday - Friday: 8:45am - 6:00pm'; the page matches every Mass and Confession line of 5a7a03b4 p1 (R6). Every issue's p2 lists 'Adoration Chapel' candles beside the 'Sanctuary Candles', which places the chapel at the church and shows it is in use now. Missing: a stated address for the chapel. (st-jude-shrine-canarsie s13; 107-seed-review, 2026-12-05)
- Add a first-Friday 7:30 PM Mass (box lists it under 'Monthly Masses')? → Leave out. Leave out, with the lean. 878b2310 p1 '1st FRIDAY ... BLESSED SACRAMENT 8:00 am & 7:30 pm' is under 'Monthly Masses', but the intentions of both first Fridays read (878b2310 p2 Dec 4, 66fd0b3f p2 Nov 6) call 7:30 pm 'Blessed Sacrament Adoration', while they call other evening services Mass. Adoration is settled in s15. (st-fortunata-east-new-york s16; 107-seed-review, 2026-12-05)
- Add the African Community's Christmas Thanksgiving Mass, Sun Dec 13 9:00 AM in the church basement, besides the weekly 9:15 AM? → Leave out (the weekly 9:15 covers it). Leave out, against the lean; the weekly 9:15 covers it. 878b2310 p6: '9.00am - THANKSGIVING MASS ... Venue: Church Basement'. The African community's Mass is the 9:15 English, so this most likely is that Mass moved downstairs for the day. A second Mass 15 minutes apart is implausible. Decided alike with our-lady-of-refuge-holy-innocents-flatbush s42. Doubt: no cancellation or move of the 9:15 is printed (R17). (st-fortunata-east-new-york s28; 107-seed-review, 2026-12-05)
- Does the Friday 8:00 AM English Mass skip first Fridays (when an 8:15 Mass is printed)? → 8:00 except first Fridays. 8:00 except first Fridays, with the lean (C4). ce8e3f5c p4 standing first-Friday notice: 'Po Mszy sw. o godz. 8:15 wystawienie Najsw. Sakramentu', and p3 says 'After the 8:15am Mass'. The Dec 4 intentions (p2) list 8:15am and no 8:00. (st-stanislaus-kostka-greenpoint s30; 107-seed-review, 2026-12-05)
- Add a first-Friday 8:15 AM English Mass? → First Fridays 8:15 AM. First Fridays 8:15 AM, with the lean, decided alike with s30. The standing first-Friday paragraphs (ce8e3f5c p3/p4) name the 8:15 Mass that the settled first-Friday Adoration s53 follows. Doubt: the Academy's Thanksgiving Mass was also 8:15, so it may be a school Mass, which is open unless limited (POLICY). (st-stanislaus-kostka-greenpoint s31; 107-seed-review, 2026-12-05)
- Add the extra 7:30 AM Masses listed only in the intentions for Wed Dec 2 - Sat Dec 5? → Leave out. Leave out, against the lean (C1). ce8e3f5c p2: the 7:30am lines carry two daily intention series that move between Mass times: Ewa Lusinska (Mon 7:00, Tue 6:30, Wed and Thu 7:30, Fri and Sat 'Konc.') and Barbara Jurkiewicz (Mon 6:30, Tue 7:00, Wed and Thu 8:00, Fri and Sat 7:30). They look like extra intention Masses fitted in where needed, not public times, and the full weekday box (p1: Polish 6:30 & 7:00, English 8:00) has no 7:30. As st-elizabeth-ozone-park s14. Dec 2-4 are already past. (st-stanislaus-kostka-greenpoint s32; 107-seed-review, 2026-12-05)
- Add the children's Roraty (Advent Marian Mass) on Advent Fridays at 6:00 PM? → Fridays 6:00 PM, Nov 29 - Dec 24. Advent Fridays 6:00 PM, with the lean. ce8e3f5c p4: 'Roraty dla dzieci w Adwencie w piatki o g. 18:00', and the same page defines Roraty as 'Msza sw. Maryjna'. Doubt: on first Friday Dec 4 the same page has exposition until 18:50 and Confession 18:00-19:30, and no room is named. (st-stanislaus-kostka-greenpoint s36; 107-seed-review, 2026-12-05)


## Log

- 2026-11-12: Reconcile. Coverage: directory 172/172, deaneries 175/175, massfinder 173/173,
  gcatholic 218/218 accounted for (modelled 82-84%); 168 parish rows (18 no_bulletin, 9 unsupported),
  205 churches, 23 exclusions, 5 open. 53 map batches ran, usually 12-17 roster entries (2-4 directory
  parishes) each. No merges or church moves; massfinder:1165 relinked from St. Teresa of Avila (Crown
  Heights) to St. Teresa, Woodside (pin rule); the diocesan offices' deanery entry excluded. Added
  `audit_ignore_groups` (deaneries, parishes: every row's group is its deanery); St. Martin de Porres /
  St. Martin of Tours (GCatholic's 'St. Martin of Tours Parish' group) reviewed separate. Headed fetch:check
  of 141 rows: 123 on an 8 or 15 November issue (after pinning St. Thomas Aquinas, Flatlands), 13 with
  nothing posted after 1 November, 5 weeks behind.
- 2026-11-05: Survey. Rosters: directory 172, deaneries 175, massfinder 173, gcatholic 218
  (738 entries). Plan: 53 batches in `batches.json` (52 of 2-4 directory parishes, one
  eastern-catholic), first `q11-ridgewood`; one deanery entry excluded (the diocesan
  offices). No records written; coverage not run.
