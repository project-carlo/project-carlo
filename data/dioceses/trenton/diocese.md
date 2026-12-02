---
name: Roman Catholic Diocese of Trenton
state: NJ
website: https://dioceseoftrenton.org
status: promoted
gcatholic: tren1
city_aliases:
  Point Pleasant Boro: Point Pleasant Borough
  Princeton Jct: Princeton Junction
  Millstone Twp: Millstone Township
  Barnegat Township: Barnegat
promoted: 2026-11-07
---

Four counties of central New Jersey: Mercer (Trenton, Hamilton and Yardville, Ewing and West
Trenton, Lawrenceville, Princeton, West Windsor, Hightstown, Hopewell, Pennington, Titusville),
Burlington (Willingboro, Beverly, Riverside, Delran, Riverton, Cinnaminson, Maple Shade,
Moorestown, Mount Laurel, Marlton, Medford, Tabernacle, Mount Holly, Hainesport, Browns Mills,
Burlington, Bordentown, Florence, Roebling, New Egypt, Wrightstown), Monmouth (Freehold,
Howell, Farmingdale, Manalapan, Marlboro, Colts Neck, Holmdel, Middletown, Keansburg, Keyport,
Matawan, Red Bank, Rumson, Long Branch, Eatontown, Asbury Park, Neptune, Belmar, Spring Lake,
Manasquan) and Ocean (Point Pleasant, Brick, Lakewood, Jackson, Toms River, Lavallette and the
Seaside barrier island, Bayville, Forked River, Barnegat, Long Beach Island, Little Egg Harbor).
Neighbours: Camden to the south (mapped by the factory, Run camden-map-1), Philadelphia across
the Delaware (mapped, Run philadelphia-map-1), Metuchen to the north (not mapped).

The diocese has **97 parishes** ("97 parishes", dioceseoftrenton.org/about-us, read
2026-10-30), down from 127 in 2005 and 107 in 2015 (The Monitor, 2020-06-26). They are grouped
into **30 cohorts** within eight deaneries and four county vicariates (the July 2024 cohort
list, Sources). A cohort is a collaboration group, **not a family with one bulletin**: the
January 2017 *Faith in Our Future* decisions set every cohort on a "Collaborative Model"
(parishes "remain distinct with their own pastor ... finances, census and sacramental books"),
and only some pairs or trios on a "Linkage Model" (one pastor, distinct parishes) or a
"Merger Model". So expect one parish, one bulletin as the common shape, with a merged parish
often keeping two or more churches (GCatholic's `group`), and shared bulletins where linkage
named one pastor: the Catholic Community of Hopewell Valley (St. Alphonsus, St. James, St.
George, one John Patrick listing), Sacred Heart, Bay Head with St. Pio, Lavallette (one
listing), the Cathedral with St. Joseph, Trenton and St. Isaac Jogues with St. John Neumann
(each with its own listing). The map jobs read the mastheads. `batches.json` gives each cohort
its own batch (small neighbouring cohorts combined) and the eight Eastern Catholic places one
batch.

## Sources

Diocese-wide lists worth reading, what each is good for, and how far to trust it here.

- **Parish directory (the `directory` roster):** the diocese's eCatholic parish finder,
  https://dioceseoftrenton.org/parishfinder, read 2026-10-30 with parish-site-access
  `finder.py` (Cloudflare refuses `probe url` and `probe get` on all of dioceseoftrenton.org;
  `visit.py` loads it). **98 pins, one per parish at its seat** (address, phone, website,
  coordinates), no worship sites, no pastors. 97 current parishes plus "St. Mary of the Lake
  Parish (now part of Our Lady of Guadalupe Parish)", Lakewood (merged 2020-07-01, The
  Monitor 2020-06-26). Two pins have no website: Korean Martyrs Parish and St. Joseph Parish,
  both Trenton. Websites are mostly current (the dead and moved ones are GCatholic's), but
  check each. Names are as the parishes style themselves ("Church of St Monica", "St. Mary R.C.
  Parish", "The Oratory Church of St. Anthony of Padua"). Good for the parish list, sites and
  coordinates; not for structure.
- **GCatholic:** `rosters/gcatholic.json` (key `tren1`; `tren0` is Trento, Italy), **136
  entries** with Plus Codes: 125 Latin churches, 3 chapels (St. Catherine, Farmingdale; Star of
  the Sea, Manasquan; St. Mary, New Monmouth) and **8 Eastern Catholic** places: St. Mary
  (Ruthenian), St. Basil (Romanian) and St. Josaphat (Ukrainian), Trenton; St. Mary (Romanian)
  and St. Nicholas (Ruthenian), Roebling; Our Lady of Perpetual Help (Ruthenian) and St.
  Stephen (Ukrainian), Toms River; the former Basilian Fathers of Mariapoch monastery, Matawan
  (Hungarian, "Former Church"). It lists **churches**, with the canonical parish in `group` for
  some, so it is the best list of worship sites, but it is **stale**: it still lists churches of
  parishes merged by the 2017 decisions as if separate (St. Mary, Bordentown, St. Clare,
  Florence and Holy Assumption, Roebling; St. Joseph and Jesus the Lord, Keyport; St. Jerome,
  West Long Branch and St. Mary, Deal; Ascension, Bradley Beach and St. Elizabeth, Avon; St.
  Catharine, Seaside Park and Our Lady of Perpetual Help, Seaside Heights; St. Andrew, Jobstown
  and Assumption, Wrightstown; St. Mary of the Lake, St. Mary and St. Anthony Claret,
  Lakewood; Divine Mercy and Blessed Sacrament-Our Lady of the Divine Shepherd, Trenton), and
  churches the decisions or The Monitor report closed (St. Peter, Riverside; Holy Spirit,
  Asbury Park). It **omits** the Cathedral (St. Mary of the Assumption, Trenton) and the
  Co-Cathedral (St. Robert Bellarmine, Freehold). Of its websites, 27 don't resolve, one is a
  spam squat (padrepionj.com) and one is parked (visitationchurch.com) (Bulletin publishers).
- **Cohorts (the diocese's grouping; not imported as a roster, since it adds no places):**
  "Parishes aligned by Cohorts/Deaneries, UPDATED JULY 2024" (header "5/13/24 updated"),
  https://files.ecatholic.com/14277/documents/2024/7/2024%20July%20-%20Updated%20%20Parish%20Cohorts%20and%20Deaneries.pdf,
  linked from dioceseoftrenton.org/planning (read 2026-10-30; text layer, `probe pdf` reads it).
  It lists all 97 parishes in 30 cohorts (1–25 from 2017, 26–30 "(new)"), with deans and
  episcopal vicars, and a few names: Cohort 3 "Disciples in Action", 6 "Lumen Christi", 8
  "Cath Community of Hopewell Valley", 19 "Gathered as One", 24 "RCCTR – Roman Catholic
  Churches of Toms River". It marks Cohort 27 (St. Vincent de Paul, Yardville and St. John the
  Baptist, Allentown) "*linkage delayed", and puts Korean Martyrs in parentheses under St. Ann,
  Lawrenceville and Immaculate Conception, Eatontown under Cohort 28. The 2021 version is on the
  same page (`/documents/2021/8/...`). `batches.json` follows it. Good for which parishes to
  research together; a cohort says nothing about bulletins.
- **Faith in Our Future decisions (pastoral plan, January 2017):**
  https://dioceseoftrenton.org/decisions (Cloudflare; `visit.py --text --chars 80000` reads it
  all), the Bishop's decisions per 2017 cohort with the working definitions of the
  collaborative, linkage and merger models. It names the **explicit linkages** (one pastor):
  St. Isaac Jogues and St. John Neumann; Christ the Redeemer and Sacred Heart, Mount Holly;
  St. James, St. Alphonsus and St. George (Hopewell Valley); the Cathedral and St. Joseph,
  Trenton; and planned ones (St. John, Allentown with St. Vincent de Paul by 2019, now "linkage
  delayed"; St. Dorothea with Precious Blood by 2019; Sacred Heart, Bay Head with St. Pio by
  2019; St. Andrew with Assumption by 2017, St. Ann, Keansburg with St. Catherine Laboure "to be
  determined", Holy Family, Union Beach with the merged Keyport parish "potential"). It names
  the **mergers** of 2017–2020 (Divine Mercy and Blessed Sacrament-OLDS into Sacred Heart,
  Trenton; St. Andrew and Assumption; Sts. Francis and Clare with St. Mary, Bordentown; St.
  Joseph and Jesus the Lord, Keyport; St. Jerome and St. Mary, Deal; Ascension and St.
  Elizabeth, Avon; St. Catharine of Siena and Our Lady of Perpetual Help, Seaside; St. Mary of
  the Lake and St. Anthony Claret, Lakewood) and church closures ("suspend all operations at St.
  Peter Church", Riverside, by July 2017; "potential suspension of operations of Holy Angels
  Church" in Hamilton). It is a plan: the 2024 cohort list shows which mergers happened as
  parishes, but whether each former church still holds Mass needs the bulletin. The planning
  page's "Parishes that Merged or Closed Since 2005" heading has nothing under it (checked
  in the page HTML, 2026-10-30), and there is no closed-parish list; the sacramental-records
  page (dioceseoftrenton.org/sacramental-records) only says records go to the absorbing
  parish.
- **Clergy:** no diocesan clergy directory. The Monitor's "Clergy Appointments" posts (2021–2026;
  `tools/monitor_search.sh "Clergy Appointments"`) are incremental and name one parish per
  priest in every post read; they don't establish any shared pastor. The linkages above come
  from the 2017 decisions; read each masthead for the current pastor.
- **The Monitor** (trentonmonitor.com, the diocesan news site): WordPress, and its REST API
  answers `probe get` (`tools/monitor_search.sh`, `tools/monitor_post.sh`). The search is
  full-text and noisy (national Catholic news is mixed in): search a parish name with the
  town, and read the post. Found: Holy Spirit Church, Asbury Park's closure (2020-12-04
  "Holy Spirit Church closure to help ensure Catholic presence in Asbury Park"; 2021-06-11
  "At closing Mass, Holy Spirit churchgoers bid farewell to iconic worship site"); the Lakewood
  merger (2020-06-26, effective 2020-07-01) and Our Lady of Guadalupe's "Holy Family School and
  Church campus" (2025-10-09).
- **Mass times:** no diocese-wide Mass-times list found (the site has the finder only).
- **Other jurisdictions in the territory:** GCatholic's eight Eastern Catholic places (above),
  all in batch `eastern-catholic`. Korean Martyrs is a Latin parish of the diocese (on the finder
  and in Cohort 7), not other-jurisdiction.

### Bulletin publishers here

Use the finder's website before GCatholic's, and verify both.

- **John Patrick Publishing prints most of this diocese.** Sites link
  `jppc.net/onlinebulletins/<id>template.pdf` or `church-bulletin.org/?id=<id>`, which redirect to
  a `church-bulletin.org/<slug>` listing of dated PDFs (`/bulletin/<slug>/<yyyy-mm-dd>.pdf`). Look the parish up in `scratch/trenton-map-1/tools/jppc-trenton.tsv`,
  and grep the `.jsonl` scans beside it by name or ZIP (the tsv's ZIP filter misses some); reload a
  listing with `probe url`, since the scan's "no edition" can be out of date. A listing still empty
  is dead, or only hosts the parish's website while it prints elsewhere, sometimes under the same
  number: read the homepage's links before calling a parish bulletin-less. A listing's name can join
  two parishes: read the masthead. Record `other` with `page-pdfs https://www.church-bulletin.org/<slug>`.
  Many parishes post the same PDFs on their own site, often a week or months behind: compare md5 for
  the same Sunday, take the channel with the latest issue (*Rules settled*), keep the other's id in
  `publication`, and prefer the text layer only when both are equally current. An eCatholic site
  whose Bulletins page links `church-bulletin.org` PDFs is only the host. Many issues are image-only,
  and a listing can switch between text and image week to week: render pages 1–3 (1–4 for a joint
  masthead) with `render.py`, cite what you read as a `note` with no `quote`, and check the Mass
  lines are the schedule, not Mass intentions. A font-garbled text layer floods the context: `probe
  pdf --grep` first, then render page 1. `fetch:check` passes an image-only issue with identity
  `unverified`, gives the coming Sunday's issue `future` freshness (it is current), and can report a
  date `conflict` from a stale template date or the next week's readings: the cover date and file
  name settle it. `probe pdf --pages N` reads the first N pages and prints font warnings before the
  JSON (cut to the first `{`).
- **eCatholic:** an id is the bulletin only when `/bulletins` lists current
  `files.ecatholic.com/<id>/bulletins/` PDFs. Many sites here keep a frozen or empty `/bulletins`
  while the homepage's "Bulletin" link (sometimes only a "Weekly Bulletin" menu item) goes to a John
  Patrick listing, a Bon Venture page or ParishesOnline: list it with `visit.py --links --match .`
  before trusting the id, and keep a frozen archive's id out of `publication`.
  A `/bulletins` file name can be the upload week, not the issue date (take the masthead's), and the
  newest can lag the printer's listing by a week. A site that posts current issues as
  `/documents/<yyyy>/<m>/` uploads on another page while `/bulletins` is old is `other` with
  `page-pdfs` on that page, keeping the eCatholic id. One site can answer on every member parish's
  domain: use the domain the masthead prints. **`ecatholic:14277` is the diocese's own site**: never
  record it. A site that answers 403 to `probe url` still lists its PDFs in `visit.py`, and they
  fetch with `probe get`; a `/contact-us` page lists each worship site's address.
- **LPi / ParishesOnline:** `probe po <lpi id>` gives the org and container; with no id on the
  site, try `probe po` on a slug of the parish's name and ZIP, then the name alone, and a web search
  for its bulletin (a dead site can still have a container). The footer's number is the container
  ("03-4119" = 03/4119). The org's issue list can lag the container: try the coming Sunday's file
  name. An issue over `fetch:check`'s 25,000,000-byte limit is checked by signature only: read the
  parish site's smaller copy with `page-pdfs` if it has one, keeping the ParishesOnline ids, and
  otherwise confirm the masthead from a neighbouring issue. A cover can keep a stale template date
  beside the real one (a date `conflict`; the file name settles it). WeConnect (LPi) sites list the
  container's issues or upload PDFs to `uploads.weconnect.com/mce/<hash>/`.
- **Bon Venture:** issues are `sponsors.bonventure.net/pdfs/<n>/<yyyy-mm-dd>.pdf`, listed on
  `?page=<n>`. The link is often only on the homepage (a menu item, an image, or a button's
  `onclick` `window.open`: save the HTML with `visit.py --html` and grep for `bonventure.net`) while
  the site's own archive is stale or the site (eCatholic, Solutio) is only the host. Record `page-pdfs
  http://sponsors.bonventure.net/?page=<n>` and give `probe pdf` `http://` URLs (https fails
  certificate verification). Same-named parishes have their own accounts: check the header's
  address. The coming Sunday's issue is often not posted yet (404): take the latest date from the
  sponsor page. Text layers vary week to week or garble headings: cite the nearest readable
  masthead. A cover crediting "Bon Venture Services" names the printer only.
- **Solutio CMS** (`/news/bulletin/<n>-<date>`, `/get-connected/bulletin/<n>-<date>/file`): the
  `/file` PDFs answer 403 to `probe get`, `render.py` and `fetch:check`. Find the parish's John
  Patrick listing or Bon Venture page first, then read the site with `visit.py`; a stale Solutio
  archive can still link the printer's current listing.
- **Self-hosted and other sites:** read the file before taking a site's first PDF as the bulletin
  (registration forms come first on some), and give a page that links other PDFs a filename glob
  (`filename=bulletin*.pdf`). Squarespace and Duda pages can hide their PDF links from `probe get`:
  list them with `visit.py --links`. A hand-edited page can list stale links first: run `fetch:check`
  on its current and past-bulletins pages and pin the one that picks this week's issue. When no
  recipe does (links that aren't PDFs, such as Joomla `weblink.go` redirects or ASP
  `opendoc.asp?b_id=` downloads; HTML-only Constant Contact emails; undated links with last week's
  first), the row is `unsupported` with a `fetch_gap` (hand refresh, 2026-11-07; `pnpm diocese gaps`
  lists the kinds).
- **Google Drive:** a Google Sites page can embed a Drive folder: `visit.py --links` lists the
  files; record `google_drive` with `drive-folder https://drive.google.com/drive/folders/<id>` (the
  id from the embed's `folderview?id=`). The folder isn't strictly newest-first: check the pick's
  date. One post per issue, each linking a Drive file, has no recipe.
- **Discover Mass / J.S. Paluch:** prints no bulletin here; its church pages work as a directory (a
  merged parish's old name on its second church, a language community at its host church). It caps
  downloads per IP per day (a 134-byte reply `fetch:check` reports as `not_pdf`).
- **Blocked, dead and hijacked sites:** Cloudflare refuses `probe url` on dioceseoftrenton.org and
  many parish sites; `visit.py` reads most. Don't try to get past a block another way. `diocese
  recheck` can't verify a quote from a site that refuses plain fetch: quote the printer's issue, or
  record the browser read as a `note`. A site that fails TLS in every client gets the printer's
  listing as its website and an access-blocked research item; a site that is down ("temporarily
  unavailable") gets research with a retry, not a gap. A disconnected domain (Wix "Reconnect Your
  Domain") has no site: find its channel in the Wayback copy and its printer elsewhere. Many of
  GCatholic's websites here are dead, moved or squatted (a gambling redirect, a joke "church" blog,
  a finder e-mail on a parked domain): read the page text before storing a domain.
- **Eastern Catholic eparchies:** confirm a GCatholic Eastern church on its eparchy's list before
  excluding it; the Eparchy of Passaic's finder is JavaScript (403 to `probe get`): read it with
  `finder.py`.
- **Web search and The Monitor:** duckduckgo.com/html answers a bot challenge after a few searches;
  spend them on a site, a listing or a closure. The Monitor's REST search dates closures, but its
  dates for 2017-era stories can be the 2019-07-29 migration: take the event date from the story and
  check the weekday gives the year. When a parish-name search finds nothing, search the town;
  obituaries and feast-day stories state mergers and worship sites. A general web search found three
  closures (2016, 2017, 2021) the REST search had missed (hand refresh, 2026-11-07).

## New lessons

Lessons map jobs reported, as written, for the next `integrate` to merge into *Bulletin publishers here* and *Rules settled*. Every map job reads them.

## Rules settled for this diocese

Decisions that apply to more than one record, and who made them.

- Eastern Catholic churches GCatholic lists in the territory are excluded as other-jurisdiction once confirmed on their eparchy's list; the former Basilian monastery, Matawan, as other-jurisdiction or closed on what its source says. (accepted by survey-review, 002-survey-review, 2026-10-30)
- A cohort or a linkage (one pastor) is not a shared bulletin. Parishes keep separate rows when each publishes its own bulletin with its own masthead; they are one row only when a current masthead names them together. (accepted by survey-review, 002-survey-review, 2026-10-30)
- A merger ends a parish, not a church: a former parish church of a 2017-2020 merger keeps a church row under the merged parish when its current bulletin or Mass schedule lists Mass there, and is excluded closed only on a source that says so (closing Mass, relegation, sale), with last_mass. (accepted by survey-review, 002-survey-review, 2026-10-30) Weekday Mass can move between a parish's churches week to week: read the whole Mass block, and keep both rows while the weekend schedule lists both. A church a merged parish's masthead lists, when its Mass schedule names no church, stays in `open/` until a source assigns it a Mass or dates a closing. (map batches `burlington-bordentown` and `keyport-matawan-union-beach-holmdel`, 2026-10-30)
- A seasonal shore church keeps its church row with a dated revisit for its next season, on an off-season bulletin or the parish's own winter schedule. (accepted by survey-review, 002-survey-review, 2026-10-30) Of the places the survey named (Long Beach Island, the Seaside/Lavallette barrier island, Deal, Manasquan's Star of the Sea chapel), only Long Beach Island's island churches close for the winter; the others list year-round Masses (Deal's revisit only reads its summer schedule). Before treating a church as seasonal, compare its Mass line in a winter issue (November, or January-March) with a summer one, and read the parish's seasonal schedule block and Mass page; a church marked CLOSED off-season but listed with summer Mass keeps its row with a spring revisit. (reconcile, 045-reconcile, 2026-10-30; map batches `spring-lake-sea-girt-manasquan`, `long-branch-west-long-branch`, `bay-head-lavallette-seaside` and `barnegat-lbi-little-egg-harbor`, 2026-10-30)
- When a parish's printer's listing (John Patrick, Bon Venture) and its own site carry the same bulletin, the row reads whichever channel has the latest issue, keeping the other's id in publication. (accepted by survey-review, 002-survey-review, 2026-10-30)
- A church's coordinates come from GCatholic's Plus Code or an OSM address lookup (nominatim via `probe get`), compared with each other, not from the finder's pin alone: a pin can be kilometres off or sit by another of the parish's churches, open or closed. Match a finder entry to a church by address, ZIP+4 (compared within one source), phone, an OSM house lookup and the Plus Code, not by the pin. A single OSM point needs the Plus Code beside it: a named node can be hundreds of metres off. (map batches `holmdel-marlboro-colts-neck`, `red-bank-rumson-fair-haven`, `willingboro-beverly`, `asbury-park-neptune-bradley-beach-belmar` and `long-branch-west-long-branch`, 2026-10-30)
- A slug for a common saint's name can already be another diocese's live row (st-john-the-baptist-allentown is Allentown, PA): run `pnpm diocese search` before writing a record and add the state when it collides (`st-john-the-baptist-allentown-nj`). (map batch `hamilton-yardville-allentown`, 2026-10-30)
- Weekday Masses a bulletin lists at a cohort neighbour's church, or a linked parish's whole schedule printed in another's bulletin, neither make a shared bulletin nor add a church to that parish; the church stays with its own parish. Linked parishes that each print a bulletin, even with one combined Mass table, keep separate rows when md5, mastheads and Mass intentions for the same Sunday differ, with `separate` publication_reviews (create both rows before the review). (map batches `holmdel-marlboro-colts-neck`, `trenton-cathedral-city` and `eatontown-monmouth-beach-wayside`, 2026-10-30)
- GCatholic's three chapels (St. Catherine, Farmingdale; Star of the Sea, Manasquan; St. Mary, New Monmouth) keep a church row when the parish bulletin lists public Mass there, weekday Mass included. The Mass may appear only in the schedule block, or under another name (St. Mary, New Monmouth is a named shrine's Mass line): grep the bulletin for "Chapel" and the site for the chapel's street address before excluding one. (map batches `howell-farmingdale` and `middletown-keansburg-atlantic-highlands`, 2026-10-30)
- A chapel a parish lists for daily Mass with no street address of its own is part of the church's campus, not a second church row. A chapel the parish lists with its own street address and daily Mass is a church row (St. Isidore the Farmer, New Egypt's Assumption Chapel, 76 Evergreen Rd). (map batches `jackson-lakehurst-whiting` and `mount-holly-browns-mills-new-egypt`, 2026-10-30)
- When a bulletin's street number differs from the finder's and GCatholic's, look each up in OSM (nominatim) for the named place of worship (the masthead's can be a neighbouring house); use the masthead's number, record the others, and leave `address_verified` false while they disagree. Every source's address can be the parish office or rectory: take the church's from the bulletin's own church line or the site's Contact page. (map batches `princeton-west-windsor-hightstown`, `ewing-west-trenton-trenton-north`, `bay-head-lavallette-seaside` and `brick-lakewood`, 2026-10-30)
- A language community styled a parish on the finder or GCatholic that worships in another parish's church, with its Masses in the host's bulletin (Korean Martyrs at St. Michael, Trenton), gets no church row of its own: link all its roster entries to the host's church row. (map batch `lawrenceville-korean-martyrs`, 2026-10-30)
- A GCatholic entry is matched to a church by street address, not name: one with no live site, or under a merged-away parish's name, can be a merged parish's present church, an absorbed campus or its second church under the old name ("Divine Mercy" is Sacred Heart, Trenton's Holy Cross Church), and one carrying another parish's website can be its mission. Before excluding one, read the Mass schedule of every church the host's bulletin names, and match by phone, the old bulletin header and Discover Mass's name. (map batches `ewing-west-trenton-trenton-north`, `bay-head-lavallette-seaside`, `brick-lakewood` and `toms-river`, 2026-10-30)

## Seeding precedents

Seed questions `seed-review` settled that no rule covered: the situation, the choice and the parishes. Later reviews in this diocese follow them; only the owner turns one into a rule.

- Add the 24/7 Adoration Pavilion at St. Gabriel's Church? The bulletin and website do not say where the pavilion stands. → Include, open 24 hours. The newest bulletin (a2a5b617 p3) prints 'come to our Adoration Pavillion! Come anytime day or night, 24 hours a day!!' in the same column as the St. Gabriel's Main Church intentions. The parish website's Adoration page says 'open 24/7 ... The Blessed Sacrament is exposed', and every page of the site gives only one address, 100 N Main St (the directions page too). The bulletin p2 lists the cemetery/mausoleum separately with its own contact, but there is no separate site for the pavilion. So it is most likely on the church grounds. What makes this hard: no source states its location, and POLICY leaves out a chapel whose location is unclear. Access not-stated per R46 (volunteers sign up, but nothing says access must be arranged). (st-gabriel-marlboro s25; 003-seed-review, 2026-12-01)
- Add the Respect Life Holy Hour on First Fridays 9-10 PM? → First Fridays 9-10 PM. The bulletin (a2a5b617 p3, and the two earlier issues) prints 'Respect Life Holy Hour ... and on First Fridays Knights of Columbus/Respect Life'. The parish's own Adoration page gives 'First Fridays (9PM-10PM) Knights of Columbus/Respect Life - ALL ARE WELCOME', which fits the bulletin (R6 for the time). It is at the pavilion or the church, and both are at St. Gabriel's (see s25). Under R46/R37, a scheduled Holy Hour at a 24-hour chapel keeps its own slot. (st-gabriel-marlboro s26; 003-seed-review, 2026-12-01)
- Cancel the Friday 9 AM chapel Mass on January 1, when the 9 AM Mass is printed at the Church? → Cancel the chapel Mass on Jan 1. a637fc6d p7: the holiday card labels Dec 28/29/31 '9:00 AM Mass - Chapel' and Jan 1 '9:00 AM Mass - Church'. It is the same hour, and the church column on p2 lists 'Holy Days of Obligation 9:00 AM | 7:00 PM', so the chapel Mass moves to the church that day. (st-catherine-of-siena-farmingdale s29; 022-seed-review, 2026-12-01)
- Where is the 9 AM Immaculate Conception Mass on Tuesday, December 8? → At the church. a637fc6d p2 prints 'Holy Days of Obligation 9:00 AM | 7:00 PM' under the church's weekend schedule, separate from the St. Catherine's Chapel weekday box, and the Jan 1 holy day is at the Church (p7). The Dec 8 card (p7) names no venue. Hard because of that: the 'St. Catherine of Siena Church' header is on every card, including the chapel one. No cancellation of the Tuesday chapel Mass was offered (see flag). (st-catherine-of-siena-farmingdale s30; 022-seed-review, 2026-12-01)
- Add the 7 PM Immaculate Conception Mass on Tuesday, December 8, at the church? → At the church, 7 PM. a637fc6d p7 'Tuesday, December 8 9:00 AM & 7:00 PM'. The p2 church column gives holy days at 7:00 PM, and the chapel only holds weekday mornings. (st-catherine-of-siena-farmingdale s31; 022-seed-review, 2026-12-01)
- Add the Monday 8:00 PM Exposition and Benediction (Miraculous Medal devotion), given only on the website? → Mondays 8:00 PM. stveronica.com/devotions: 'Mondays at 8:00PM with Exposition and Benediction'. The same page's other times match the bulletin (68562e15 p2), and a missing mention is not a conflict (R6). It keeps its own slot beside the 24-hour chapel (R37/R46). The page is undated, which is the doubt. (st-veronica-howell s27; 022-seed-review, 2026-12-01)
- Add a separate Saturday 3:30-4:00 PM Confession (half hour before the 4:00 PM vigil), though the 3:00-4:00 PM Saturday Confession already covers it? → Leave out (covered by 3:00-4:00 PM). 63cdba58 p1: 'Saturday after the 9:00AM Mass, and 3:00 to 4:00PM. Half hour before each weekend Mass'. The vigil's half hour lies inside the 3-4 PM window, so a second slot would repeat the same availability. (st-william-the-abbot-howell s17; 022-seed-review, 2026-12-01)
- Add Exposition (Adoration) Mon-Sat at 9:30 AM, from 'The Rosary is recited weekdays and Saturdays after the 9:00AM Mass with the Exposition of the Blessed Sacrament'? → Mon-Sat 9:30 AM, no end. 63cdba58 p1 (all four issues) states Exposition after the 9:00 AM Mass Mon-Sat. Exposition is Adoration, and 'after a weekday Mass' gives 9:30 (R10). The Rosary accompanies it but does not make it a devotion-only event. (st-william-the-abbot-howell s19; 022-seed-review, 2026-12-01)
- Adoration Chapel on Tuesdays: 9 AM to 5 PM, or only 9 AM to noon? → Tuesday 9 AM-5 PM. afbde027 p7 (and all three older issues): 'open Monday to Saturday, 9 am to 12 Noon, Monday night 5 pm - 7 pm and Tuesday until 5 pm'. That reads as 9 AM-5 PM on Tuesday. The website's 9-noon alone is no conflict (R6). (st-rose-of-lima-freehold s23; 022-seed-review, 2026-12-01)
- Add a Sunday 7:30 AM Mass at St. Thomas More Church? → Leave out. The 57c6e98e p2 box prints 'Sunday 7:30am, 8:30am...' under St. Thomas More. But the p3 intentions put 7:30 only at Our Lady of Mercy, and the homepage gives STM Sunday 8:30, 10:00, 11:30. The box line copies OLM's 7:30, which s6 already includes. (st-thomas-more-manalapan s5; 022-seed-review, 2026-12-01)
- Wednesday Adoration (Exposition) at Holy Cross: until 12:00 or 12:30? → Wednesdays 9:30 AM-12:00 PM. The 055d1636 p2 Liturgy box says 9:30-12:30, but the Nov 11 and Nov 18 calendars (34a99215, a96fd29b p2) and holycrossrumson.org/liturgy ('9:30 am - Noon') all end at noon. The specific listings outweigh the reused box. (holy-cross-rumson s12; 022-seed-review, 2026-12-01)
- Treat the Dec 2 calendar's 'Exposition 9:00am-12:00pm' as a one-date change to Wednesday Adoration? → No: a slip, the weekly slot covers Dec 2. 055d1636 p2: the Dec 2 calendar's 9:00 start falls at the printed 9:00 AM weekday Mass, while the earlier calendars and the site start Exposition at 9:30, after Mass. It is a slip, not a change (R40 needs a real one-date exception). (holy-cross-rumson s14; 022-seed-review, 2026-12-01)
- Add Advent Adoration, Wednesdays 4:00-5:30 PM in the Chapel, for Advent 2026 only? → Wednesdays 4-5:30 PM, Nov 29-Dec 24. 7d8d3fc9 p5 'Advent Adoration Wednesdays in Advent 4pm in the Chapel' (also 35ac8cfd p5); the homepage gives '4pm-5:30pm in the Chapel'. Nov 29-Dec 24 covers exactly Dec 2, 9, 16 and 23. The format's season repeats yearly (see flag); recording only Dec 2 would lose three printed weeks. (nativity-fair-haven s14; 022-seed-review, 2026-12-01)
- Add Desert Day Adoration as a weekly first-Wednesday slot (8 AM-12 PM and 12:45-6:30 PM)? → Leave out (dated Dec 2 entries only). The website says 'Desert Days Usually the First Wednesday of the Month'. That is hedged availability, so a fixed first-Wednesday slot would be wrong in the months it moves. The dated Dec 2 slots (166b7f14 p3) are kept, and update mode will read later ones. (st-anthony-of-padua-red-bank s37; 022-seed-review, 2026-12-01)
- Add the website's First Friday overnight Adoration, 7 PM Friday to 7 AM Saturday? → First Fridays 7 PM-7 AM. The parish's mass-times page lists 'First Fridays 7pm (Friday) - 7am (on Saturday)', and its Mass and Confession times match 166b7f14 p2. The bulletin never mentions it, but that is not a conflict (R6). The doubt: no issue confirms it continues. (st-anthony-of-padua-red-bank s39; 022-seed-review, 2026-12-01)
- Add the Christmas Eve 4:00 PM Family Mass in the Eck Center at St. James? → Include, note Eck Center. 45f24c33 p10 lists 'Family Mass 4:00 pm in the Eck Center' in the parish's own Christmas Mass schedule. The Eck Center is the parish's own hall, used weekly in its calendar (p3), and the parish prints only the 94 Broad St address. POLICY puts a church hall with its church. Hard because no source gives the hall's address; I reasoned as in st-gabriel-marlboro s25. (st-james-red-bank s33; 022-seed-review, 2026-12-01)
- Add the Red Bank Catholic Advent Masses on Wednesday, December 2 (9:30 AM, 12:00 PM) in the church? → Leave out. 45f24c33 p3 'RBC Advent Mass' twice on a school day, and p9 'Dec 2: School Masses'. These are school Masses for the high school's students, which POLICY leaves out. (st-james-red-bank s34; 022-seed-review, 2026-12-01)
- Add Wednesday Adoration in St. Catharine Chapel after the 9 AM Mass, and until when? → Wed 9:30 AM-12:00 PM. scsmsl.org/mass-times Adoration entry: 'Wednesday 9:30 AM to 12:00 PM following the 9AM Mass until Benediction at 12 Noon St. Catharine Chapel'. The site is current (its 2026 holy-day/Christmas times match 39457c39 p4). The Mass entry's 'Benediction at 11:45am' is the other reading; the Adoration entry's own range is the better source. (st-catharine-st-margaret-spring-lake s26; 022-seed-review, 2026-12-01)
- Add Adoration on December 17, 8:00-8:45 PM in the church (printed as 'Sunday, December 17th'; Dec 17 is a Thursday)? → Dec 17 8:00-8:45 PM. a568e4b8 p3 'Adoration Time Sunday, December 17th in the Church 8:00pm - 8:45pm' is listed publicly. The p9 retreat poster gives 'Thursday, December 17th ... Adoration and confession will be available in the Church from 8:00pm until 8:45pm'. Date and time agree, and 'Sunday' is a misprint. (st-aloysius-jackson s21; 022-seed-review, 2026-12-01)
- Add Confession on Thursday, December 17, 8:00-8:45 PM in the church (offered with the Advent retreat's Adoration)? → Dec 17 8:00-8:45 PM. a568e4b8 p9: confession is offered in the Church during the same 8:00-8:45 PM Adoration that p3 lists publicly. The RSVP is for the tea in Morello Hall, not the church hour. (st-aloysius-jackson s22; 022-seed-review, 2026-12-01)
- Add the extra Advent confession times before the Saturday 6 PM and Sunday 9 and 11 AM Masses, for Advent 2026 only? → Advent 2026 (Nov 29-Dec 24). bfd9405c p2 'During Advent: Before all four Sunday Masses'; the pastor's letter (ca9f373b p8) gives 'Saturdays, 3-3:45 PM and 5:30 to 5:50 PM; Sundays, 8:30 to 8:50 AM and 10:30 to 10:50 AM'. I used the Advent 2026 season, as for nativity-fair-haven s14 (see flag). (st-john-lakehurst s17; 022-seed-review, 2026-12-01)
- Add the Rosary Altar Society's noon Mass at the church on Monday, December 14? → Dec 14 12:00 PM. bfd9405c p5: 'On Monday, December 14th we will meet as usual at church for the recitation of the rosary and Mass at noon'. It is a Mass in the church, not limited to members; only the restaurant luncheon needs a reservation. (st-john-lakehurst s20; 022-seed-review, 2026-12-01)
- The Advent schedule gives weekday Masses 'Monday - Thursday 9:00 am (through December 17)'. Cancel the 9:00 AM weekday Mass on the later Mon-Thu dates it does not list? → No; keep the weekly Mass on these dates. On 412c30eb p7 the list runs in date order, and 'through December 17' marks where that line sits before the Dec 18 Simbang Gabi. The same page cancels only 'Wednesday, December 23 - No 9:00 am Mass' and prints 'New Year's Eve - Thursday, December 31 9:00 am'. Neither would be needed if weekday Masses stopped after Dec 17. R17. (st-monica-jackson s22; 022-seed-review, 2026-12-01)
- Add the website's Immaculate Conception and Christmas Masses (Dec 7 7 PM; Dec 8 7 PM; Dec 24 4 and 6 PM; Dec 25 midnight, 9 and 11 AM)? → Include as the website lists. stpetersbytheshore.org (read 2026-12-01): an 'Upcoming Holy Days' widget lists these with the 8:30 AM Dec 8 weekday Mass, and the same site's weekly times match ff192ae3 p2. Upcoming-date widgets drop past dates, so on Dec 1 it shows 2026's. Hard because the same page's free-text 'Advent Confessions on 12/3, 12/10, 12/17' uses 2025 dates, and no bulletin prints holy-day times. (st-peter-point-pleasant-beach s14; 046-seed-review, 2026-12-01)
- Add Advent Confessions Wednesdays 7-8 PM, which the website dates 12/3, 12/10, 12/17? → Leave out. The only source is the homepage line 'Wednesday 7:00 PM to 8:00 PM Advent Confessions on 12/3, 12/10, 12/17'. Those dates were Wednesdays in 2025 and are Thursdays in 2026, so the line is last year's. Neither bulletin prints it, and the weekly Wednesday 7-8 PM Holy Hour stays (s11). (st-peter-point-pleasant-beach s21; 046-seed-review, 2026-12-01)
- First Friday Reconciliation 11:15-11:50 AM: every first Friday, or only Dec 4? → First Fridays 11:15-11:50 AM. 018a9401 p7: the 'Sacred Heart of Jesus First Friday Mass' box ('Our Next First Friday Mass...') prints 'Reconciliation 11:15 - 11:50 AM / Mass 12:00 PM Noon' as part of the monthly service, and the drafter cites the site's recurring First Friday article repeating it. It belongs with the weekly first-Friday Mass (s19). The doubt: the time is printed only with this month's date. (our-lady-of-good-counsel-moorestown s20; 046-seed-review, 2026-12-01)
- Cancel the First Saturday 9 AM Mass on December 5? → Cancel Dec 5 (website). sjnmtl.org/mass-times 'First Saturday Mass has been canceled for the month of December', and the homepage's 'Weekly Schedule (November 30 - December 6, 2026)' says 'First Saturday, December 5 No First Saturday Mass'. Both are newer and more specific than the Nov 29 bulletin (710f4d14 p6, p8), which was printed before its deadline. (st-john-neumann-mount-laurel s26; 046-seed-review, 2026-12-01)
- Cancel the Adoration Chapel hours on Tuesday, December 8 (holy day)? → Cancel Dec 8 9:45 AM-4 PM. 710f4d14 p2 'Chapel is closed ... on weekday holy days of obligation'; p7 makes Tue Dec 8 a holy day of obligation; the calendars show the closure rule followed (71f408e6 p6 Veterans Day). The same rule closes Dec 25 and Jan 1, which are not recorded (see flag). (st-john-neumann-mount-laurel s27; 046-seed-review, 2026-12-01)
- Add First Friday Adoration (Benediction) 5:15-6:15 PM, given only on the mass-times page? → Leave out. Only sjnmtl.org/mass-times says 'Confessions & Benediction' at 5:15. The homepage and every bulletin (710f4d14 p2) give only Confessions then, and the homepage puts Adoration with the 7 PM Mass, so no exposition time is established. (st-john-neumann-mount-laurel s28; 046-seed-review, 2026-12-01)
- Adoration Chapel at Holy Name on Saturdays: until 4:30 PM (bulletin) or 4:00 PM (website)? → Saturday 12:00 AM-4:30 PM. The Adoration Chapel box in all three issues with a schedule (Nov 8-22) ends Saturday 4:30 PM, when the Saturday confession ends and the vigil begins in the same church. The undated website's 4:00 is the older reading. Hard because the newest file (642f1b7d) is only ad pages. (resurrection-delran s19; 046-seed-review, 2026-12-01)
- Add a Monday 9:00 AM Mass? The schedule box says Tuesday to Friday, but every week's intentions and the website include Monday. → Mondays 9:00 AM. The p7 intentions of all four issues (Nov 9-30) list a Monday 9:00 am Mass with a named intention, and both website pages give Mon-Fri 9:00am. The p1 box line 'Tuesday to Friday' is the odd one out, so the C1 conflict is resolved toward Monday (R35). Hard because the box is the parish's stated schedule. (jesus-the-good-shepherd-beverly s9; 046-seed-review, 2026-12-01)
- Thursday Eucharistic Adoration: at which church, and ending 1:00 or 1:30 PM? → OLS, Thu 9:30 AM-1:00 PM. cc3f06f1 and 67821ed2 p2 'Eucharistic Adoration Thursdays: 9:30 am to 1:00 pm'. ols-sa.org ties Exposition to the 9:00 AM Mass, which is only at OLS (p1), so OLS. The site's 'Reposition: 1:30 pm' sits on pages partly out of date (Wednesday Creole Mass still 6:15 PM at OLS), so the newer bulletin's 1:00 wins. (our-lady-of-sorrows-st-anthony-hamilton s23; 046-seed-review, 2026-12-01)
- St. George Thursday Adoration: 12:45-2:00 PM (bulletin) or 1:00-3:00 PM (website)? → 12:45-2:00 PM. All four issues' p3 (07fff2c4...6569e8d2): 'St. George - Thursdays immediately following the 12:15pm Mass - 2:00pm'; R10 gives 12:45. The undated Adoration page's '1pm - 3pm' conflicts with four current issues, so the bulletin wins. (catholic-community-of-hopewell-valley s25; 046-seed-review, 2026-12-01)
- Add a 12:00 PM Immaculate Conception Mass at St. Alphonsus on Dec 8 (website only)? → Leave out. The newest bulletin's holy-day card (07fff2c4 p6) lists Dec 8 as St. James 9am, St. George 12:15pm, St. George 7pm, with the vigil at St. Alphonsus on Dec 7. The homepage widget's noon St. Alphonsus Mass contradicts that specific, current card; it is likely a template default. (catholic-community-of-hopewell-valley s33; 046-seed-review, 2026-12-01)
- Our Lady of Guadalupe Mass on Saturday, December 12: 7:00 PM or 6:00 PM? → 7:00 PM. The newest issue prints only the English poster, bd432d9f p6 'Programa-Dic 12 7pm Mass'. The 6:00 PM Spanish poster (2cbdbd50 p7, f7dd518c p7) has dropped out of the newest issue and also differs on other details (novena 3-11 vs 3-10, 8:30 vs 8:00 PM). Hard because both posters appeared side by side in the Nov 22 issue. (st-anthony-of-padua-hightstown s18; 046-seed-review, 2026-12-01)
- Add the website's Wednesday evening Spanish Mass (7 PM) and Holy Hour (8-9:30 PM)? → Wednesdays 7 PM Mass and 8-9:30 PM Holy Hour. stpaulsofprinceton.org/liturgical-schedule (and the same widget on the homepage and reconciliation page, read 2026-12-01): 'Wednesday 7:00 PM Misa en Español seguida de la Hora Santa' and 'Wednesday 8:00 PM to 9:30 PM Hora Santa en Español'. All its other times match 3f79da63 p2 and its Advent 2026 page is current (R6, as in st-veronica-howell s27). Hard: the p2 box lists the Sunday Spanish Mass but no Wednesday one, and the drafter found only 8:15/12:10 in the Wednesday intentions. A Spanish-community Mass may carry no English intentions, but if it no longer runs, this is wrong. (st-paul-princeton s22; 046-seed-review, 2026-12-01)
- Add First Friday Adoration after the 8 AM Mass at Incarnation (8:30 AM)? → Leave out. Leave out. I rendered eacd1a1c p1: the printed box reads 'MONDAY, WEDNESDAY, FRIDAY 8:00am @ Incarnation' with no Adoration line. The 'Adoration follows on First Fridays' text exists only in the hidden text layer, which is a stale template. This issue's actual First Friday (Dec 4) has Adoration at 7 PM (p4, s15), and the website names no First Friday morning Adoration. (incarnation-st-james-ewing s13; 066-seed-review, 2026-12-02)
- Add a 10:00 AM Mass at Incarnation on Thursday, December 3? → Leave out. Leave out. eacd1a1c p3 'THURSDAY, DECEMBER 3 ... I 10:00 Pastor's Intentions' is a placeholder intention in the slot where last week's Thanksgiving Mass stood ('Mass for Thanksgiving Day November 26 10:00AM Incarnation Church', 863dd280 p4). Every box and the Nov 12/19 intentions give Thursday 8 AM at St. James, and nothing announces a change (R39). (incarnation-st-james-ewing s14; 066-seed-review, 2026-12-02)
- The Dec 3 Spanish intentions put the Thursday 7 PM Mass at ICC. Move it for Dec 3? → No: a slip, Dec 3 stays at SJC (weekly slot). A slip; Dec 3 stays at SJC. The d62e6faa p1 box prints 'Jueves: 7:00 PM - SJC - Misa en Español', as do the website and the Nov 12/19 intentions. The Dec 3 line in the p6 Spanish column sits where 435cb5e6 p6 had 'Misa Accion de Gracias 12 PM (ICC)', so the label was carried forward. No notice announces a move (R40). (our-lady-of-the-angels-trenton s22; 066-seed-review, 2026-12-02)
- Add a Spanish Mass on Friday, December 4 (first Friday), 7:00 PM? → Dec 4 7 PM at SJC. Against the lean: Dec 4 7 PM at SJC. d62e6faa p6 lists 'Viernes, 4 de Diciembre 7:00 PM (ICC)' with intentions, so a Mass is real. But its ICC label comes from the same column whose Thursday ICC label I judged a carried-forward slip (s22). The p9 card for this very occasion ('Primer Viernes del Mes 4 de Diciembre, 2026 @ 6pm Iglesia San Joaquín') names SJC. That fits the Thursday pattern at SJC (6 PM Holy Hour, 7 PM Spanish Mass). Hard because the intentions are the only line that names a Mass at 7. (our-lady-of-the-angels-trenton s23; 066-seed-review, 2026-12-02)
- Add the Our Lady of Juquila Mass, Saturday December 5, 6:00 PM at St. Joachim? → Dec 5 6 PM at SJC. d62e6faa p9: 'Sábado, 5 de Diciembre 6:00 PM - Iglesia de San Joaquín ... Tendremos un compartir fraterno después de la Santa Misa. Ven con tu familia'. The celebration at that time and church is a Mass, and it is open to all. (our-lady-of-the-angels-trenton s24; 066-seed-review, 2026-12-02)
- Where are the Immaculate Conception Spanish Hora Santa (6 PM) and Solemn Mass (7 PM) on December 8? → At Immaculate Conception. At Immaculate Conception. d62e6faa p9's Spanish card ('8 de diciembre 6:00 pm – Hora Santa 7:00 pm – Misa Solemne') names no church. Its English twin on p4 puts the day's Solemn Mass at Immaculate Conception, the church's patronal feast, and the weekend Spanish Masses are at ICC. Hard: the weekly Spanish Holy Hours are at SJC, and the Spanish first-Friday card on the same page does name its church. The Advent confession during the Hora Santa (s32) follows this answer. (our-lady-of-the-angels-trenton s26; 066-seed-review, 2026-12-02)
- Add the Sacred Heart group's First Saturday Holy Hour, 6:00 PM in the chapel? → First Saturdays 6:00 PM. Include. c0d2c92f, 4e9ecb02 and 81a944d7 p1 all print 'Sagrado Corazón de Jesús – Hora Santa - 1er Sábado del mes en la capilla 6:00 pm'. A Holy Hour is Adoration, nothing restricts it to members, and 'la capilla' is the parish's own chapel. What was missing: it is listed only among parish organizations, not in the schedule box, and no intentions line shows the Dec 5 one. (st-joseph-trenton s13; 066-seed-review, 2026-12-02)
- Saturday Reconciliation at Assumption: after the 5:30 PM Mass (bulletin) or 5:00 PM before it (website)? → After the 5:30 PM Mass (6:30 PM). After the 5:30 PM Mass, 6:30 PM (R10, weekend Mass). ff16138b p2 Sacrament Information, current and repeated in b0f48531: 'Reconciliation - Saturdays 3:30 pm St. Andrew Worship Site & after 5:30 Mass at Assumption Worship Site'. The undated homepage's '5:00 pm Reconciliation - Assumption' is the older reading. The doubt: nothing says which source was updated last. (st-isidore-the-farmer-new-egypt s12; 066-seed-review, 2026-12-02)
- Are the parish's English weekly Masses (Sun 9:00 and 10:30 AM, Tue and Thu 12:00 PM) at St. Joseph Church? → At St. Joseph. At St. Joseph. Every English special Mass is at SJ (Dec 8 6 PM with 'NO MASS AT 12 PM ON TUESDAY DECEMBER 8TH', 7d1759ba p5; Christmas and Jan 1, p5; Thanksgiving, 92056d25 p3). The confession box is at St. Joseph (7d1759ba p2), and the website ties it to the 4 PM Mass. Jesus the Lord hosts the Spanish community. Hard because no source names the church of the weekly English Masses. (our-lady-of-fatima-keyport s3; 066-seed-review, 2026-12-02)
- Are the Spanish Sunday 12 PM and Wednesday 7 PM Masses and the Wednesday 6:30 PM Adoration at St. Joseph Church? → Leave out (at Jesus the Lord Church, not on the church list). Leave out (at Jesus the Lord, not on the church list; R23). 9009c4d3 p3 puts the Sunday 12 PM Mass at 'Iglesia Jesús el Señor'. 92056d25 p3 puts the Wednesday 7 PM Spanish Mass there, with 'NO HABRA ADORACION'. The novena poster (7d1759ba p6) has to say '8 y 9 de Diciembre Misa en Iglesia San José', which implies the Wednesday Mass is normally elsewhere. See flag. (our-lady-of-fatima-keyport s7; 066-seed-review, 2026-12-02)
- Add a 7:00 PM Spanish Mass at St. Joseph on Wednesday, December 9 (Guadalupe novena)? → Dec 9 7:00 PM. Include. 7d1759ba p6: 'NOVENA Del 3 al 11 de Diciembre ... 7:00 pm / 8 y 9 de Diciembre Misa en Iglesia San José'. Dec 9 is a Wednesday, the day of the 7 PM Spanish Mass (website, intentions), so this is that Mass moved to St. Joseph for the novena. The doubt: the 7:00 is printed for the novena, not for the Mass. (our-lady-of-fatima-keyport s13; 066-seed-review, 2026-12-02)
- Add the Our Lady of Guadalupe Mass on Saturday, December 12 at 7:00 PM at St. Joseph? → Leave out (church not stated). Leave out (church not stated). 7d1759ba p6: '12 de Diciembre Misa/Mass 7:00 pm Seguido por el convivio en el Gimnasio' names no church. The poster names San José only for Dec 8-9, and Spanish feasts are held at both churches (Nov 15 at JTL, Dec 8 at SJ). A fellowship at San José's buildings followed the JTL Mass too (9009c4d3 p3), so the gym does not place it (R32). (our-lady-of-fatima-keyport s14; 066-seed-review, 2026-12-02)
- Add the 8 AM Thursday Mass the intentions list for December 3? The schedule line and website say there is no Thursday Mass. → Leave out. Leave out, leaning per C1. The Thursday 8am appears only in the intentions on alternate weeks (5a6e52c7 p2 'THURSDAY, DECEMBER 3 ... 8am PEOPLE OF THE PARISH', 413b5bba Nov 19; none for Nov 12). The p1 line 'Daily Mass: Mon, Tues, Wed, Fri 8:00AM' and the homepage's explicit '(no Thursday morning mass)' contradict it. What was missing: anything showing it is public; it may be the pastor's pro populo Mass. (st-clement-matawan s17; 066-seed-review, 2026-12-02)
- Add the Saturday 7:45 AM Mass the intentions list for December 5? It is in no schedule line and appears only on alternate Saturdays. → Leave out. Leave out, leaning per C1. 7:45am appears only in the intentions on alternate Saturdays (5a6e52c7 p2 Dec 5, e8a4e45a Nov 21, f52650fe Nov 7; none Nov 14). The schedule line and website give Saturday 5:00 PM only, and nothing says it is public. It follows the same alternate-week pattern as the Thursday 8am (s17). (st-clement-matawan s18; 066-seed-review, 2026-12-02)
- Add the Immaculate Conception Mass on Tuesday, December 8 at St. Agnes, after the 6:30-7:30 PM Advent talk? → Dec 8 7:30 PM at St. Agnes. 49c72c88 p7 (also adaed5ab, 2731e736 p5): 'TUESDAY, 12/8, 6:30pm-7:30pm ... immediately followed by the Mass of the Immaculate Conception', in the St. Agnes Church Advent series, which is open to all. 'Immediately followed' after a talk ending at 7:30 gives 7:30 PM. No issue prints any other Dec 8 time; the image-only p6 and the image tiles hold no schedule. What was missing: a printed clock time for the Mass. (olph-st-agnes-atlantic-highlands s15; 085-seed-review, 2026-12-02)
- Thursday, December 3: is the Mass at 9:00 AM instead of the weekly 8:00 AM? → No: a carried-over line, weekly 8 AM stands. 32b9c3db p4: the Thursday line keeps 9:00 AM where last week's 'Thursday, November 26 - Thanksgiving! 9:00 AM' stood (801d0eda p4). The Nov 12 and 19 Thursdays read 8:00 AM, and every box (p2 'Tue, Thu, Fri, Sat 8:00 am') and the website give 8:00. No notice announces a change. This is the carried-forward pattern of incarnation-st-james-ewing s14. Hard because the intention names real people, not a placeholder, and the box says to check the intentions page for changes. (st-catherine-laboure-north-middletown s22; 085-seed-review, 2026-12-02)
- Confessions (Sat 1-2 PM, Thu 3:30-4:30 PM): at St. Mary, Mother of God Church? → At St. Mary, Mother of God Church. ab6a9b7e p4: 'RECONCILIATION/CONFESSIONS: Saturday 1:00 to 2:00pm & Thursday 3:30 to 4:30pm' under SACRAMENTS, below the Mass schedule. It names no church, but the parish office is at the church (19 Cherry Tree Farm Rd), and the website's Mass Times page gives these times with that address. The Shrine holds only the Saturday 8:15 Mass and the Adoration chapel. What was missing: any source naming the church. (st-mary-mother-of-god-middletown s17; 085-seed-review, 2026-12-02)
- Add the Staff Holy Hour, Wednesdays 2:00 PM at the church? → Leave out. Printed only in the Nov 8 and 15 issues (a96a61c1 p6, 79b722f3 p4) and gone from the newest (ab6a9b7e). It is the parish staff's hour and invites prayer intentions, not attendance, and no end is printed. Perpetual Adoration at the Shrine (s30) already covers anyone wanting Adoration. (st-mary-mother-of-god-middletown s29; 085-seed-review, 2026-12-02)
- Keep the regular Saturday 3:00-3:45 PM Confession at OLSS, which the newest issue replaces with Advent's 2:30-3:45 hours? → Saturdays 3:00-3:45 PM, every week. 48d71b3a p1: 'Confession Saturday 2:30-3:45 pm at Our Lady Star of the Sea during Advent'; the Nov 22 box gives the standing 3:00-3:45. The standing window lies inside Advent's, so it is never wrong in Advent. The season option would drop it in every future Advent too. (christ-the-king-long-branch s25; 085-seed-review, 2026-12-02)
- Add the Chapel of the Sacred Heart of Jesus & Mary (111 Chelsea Ave, beside the Business Office), open 24/7 for Perpetual Adoration, at Our Lady Star of the Sea? → Include, open 24 hours. 48d71b3a p1: 'Located at 111 Chelsea Ave. on the right side of the Business Office. The Chapel is available every day (24/7) for Perpetual Adoration.' The drafter's doubt was whether 111 Chelsea Ave is on the church grounds. The diocese's Messiah poster (st-catherine-laboure-north-middletown 32b9c3db p8) gives 'Christ the King Parish, Our Lady Star of the Sea Church, 111 Chelsea Avenue', so it is the church's own address. Access not-stated (R46), as in st-gabriel-marlboro s25. (christ-the-king-long-branch s26; 085-seed-review, 2026-12-02)
- First Friday Eucharistic Adoration 3-6 PM: at St. Mary every first Friday, only Dec 4, or leave out? → Dec 4 only, 3-6 PM at St. Mary. Against the lean. The rationale says no older issue places it, but the Nov 8 box (45a48205 p2) reads 'THE NEXT ONE IS ON DECEMBER 4, AT ST. JEROME'. The newest pastor's message (81ffca0c p2) puts the same Dec 4 at Saint Mary. So the monthly venue is not fixed, and it may rotate or have moved (R32). A weekly first-Friday slot at St. Mary would be a guess. Dec 4, 3-6 PM at St. Mary is printed and certain, and update mode will read later months. (our-lady-of-hope-west-long-branch s17; 085-seed-review, 2026-12-02)
- Add the 'every third Sunday' 2 PM Tagalog Mass? It left the schedule box after Nov 15. → Leave out. '2PM TAGALOG WITH REFRESHMENTS, EVERY THIRD SUNDAY' appears only in the Nov 8 and 15 boxes (45a48205, a2fd4b12 p2). The Nov 22 and 29 boxes drop it (81ffca0c p2), the Nov 15 third-Sunday intentions list no 2 PM Mass, and the website omits it. The parish removed it from its standing schedule. (our-lady-of-hope-west-long-branch s18; 085-seed-review, 2026-12-02)
- Sunday confession 'after the 7:00 a.m. Mass until 8:00 a.m.': R10's after-a-weekend-Mass start (8:00) equals the printed end. What time? → Sun 7:30-8:00 AM, note after the 7:00 AM Mass. 9922c080 p1: 'Sunday: after the 7:00 a.m. Mass until 8:00 a.m.' R10's weekend offset gives a zero-length window. The same box's weekday 'after the 8:00 a.m. Mass until 9:00 a.m.' is recorded 8:30-9:00, and an early Sunday Mass without music is about as short, so 7:30-8:00 with the note keeps the printed window. Hard because R10 has no case for this. (st-michael-long-branch s29; 085-seed-review, 2026-12-02)
- Cancel the Precious Blood Tuesday confession (after the 8:30 AM Mass) on the Dec 8 holy day? → Cancel Dec 8 9:00 AM. a14775df p4 (also 18e5b2db p4): directly under the Immaculate Conception card for both Precious Blood and St. Dorothea, 'Please note: Due to the Holy Day, there will be no Confessions nor Exposition on this Tuesday.' It is unqualified and placed under both churches. Exposition is only at St. Dorothea, which is the doubt. (precious-blood-monmouth-beach s13; 085-seed-review, 2026-12-02)
- Dec 31 'Vigil Mass ... 9:00 PM (English)': a 9 PM vigil, or a misprint for the regular 9:00 AM daily Mass? → Misprint: the weekly Thursday 9 AM covers it. 0a1e393d p4 (rendered): '9:00 PM (English) (Fr. Francis)-7:00 PM (Spanish)'. Every other line on the card runs in time order with the 9:00 AM daily Mass first (Dec 7, Dec 11, Dec 25, Jan 1), and the Dec 7 English vigil is at 4 PM. So this is the weekly Thursday 9 AM Mass with AM mistyped as PM. (mother-of-mercy-asbury-park s32; 085-seed-review, 2026-12-02)
- Where is St. Pio's Saturday 3:20 PM Confession: the church or the chapel? → St. Pio Church. 46996853 p1: 'Confessions: Saturday 3:20pm' in the Saint Pio column; stpioparish.com: 'Confessions every Saturday 3:20pm'. It leads into the 4:00 PM vigil, which the site puts in the Church. Only the weekday Mass is marked 'in the Chapel'. What was missing: no source names the building. (st-pio-of-pietrelcina-lavallette s24; 085-seed-review, 2026-12-02)
- Add Confession after each daily Mass (9:00 AM Mon-Sat), offered on request? → Mon-Sat 9:00 AM. Leaning per C5. 46996853 p1 (all four issues, both columns): 'Confessions: Saturday 3:20pm or after Daily Mass', which is confession on request after the 8:30 AM weekday Mass. R10 gives 9:00, at each Mass's venue (Sacred Heart, and the St. Bonaventure chapel for St. Pio). (st-pio-of-pietrelcina-lavallette s25; 085-seed-review, 2026-12-02)
- Thursday Polish evening Mass at St. Mary of the Lake: 7:00 PM (intentions) or 7:30 PM (schedule box)? → Thursdays 7:00 PM. 981f5791 and d604ae87 p1 box: '7:30 pm Thursday (Polish)'. Both weeks' p3 intentions give '7:00 pm' Polish intentions, and the Thursday English & Polish confession runs 6-7 PM, ending at 7 (p2). The website lists no Thursday Polish Mass. If the Mass is really at 7:30, a 7:00 listing means people wait; the reverse means they miss Mass. Hard: the intentions may use one 7:00 template for all evening Masses (the Spanish Thursday Mass is also 7:00). (our-lady-of-guadalupe-lakewood s19; 085-seed-review, 2026-12-02)
- Add Monday evening Adoration 5:00-6:50 PM at St. Anthony Claret? → Leave out. The p2 box and the Polish page (p10 'od poniedziałku do piątek 5-6:45pm St. Anthony') say Monday-Friday, but the Spanish community's own p4 notice says 'EUCARISTIC ADORATION Tues-Fri. 5pm-6:50PM (SAC)'. The 6:50 end leads into the 7:00 PM Spanish Mass, which runs Tuesday-Friday only (p1). Hard because two of three sources include Monday. (our-lady-of-guadalupe-lakewood s35; 085-seed-review, 2026-12-02)
- Add Thursday Adoration 12-8 PM in July and August? → Thursdays 12-8 PM, July-August. 1a27d5dc p1 (and 6ea96b9f): 'Eucharistic Adoration Monday - Friday 12:00 P.M. - 8:00 P.M.' then 'Thursday from September to June 12:00 P.M. - 6:00 P.M.'. The general line covers Thursday outside the stated exception, so July-August Thursdays run 12-8. The website's 'Thursdays: 12:00pm-6:00pm' gives no season; that is the doubt. (st-dominic-brick s27; 085-seed-review, 2026-12-02)
- Add Monday 8:00-9:00 AM Adoration in the Chapel? The bulletin box says Mon-Fri, the website Tue-Fri. → Mondays 8-9 AM. The newest box (b41c8c79 p2) and the Nov 8 and 15 boxes read 'Every Mon-Fri. 8:00 - 9:00 AM (Chapel)'. Only the Nov 22 box (e92fc231, 'Wed.-Fri.') and the undated homepage widget ('Tue Fri') differ, and the newest issue is the latest statement. Doubt: the sources disagree on the first day. (visitation-brick s15; 085-seed-review, 2026-12-02)
- Add the Trenton Cursillo Diocesan Mass, Friday December 4, 7:00 PM in the church? → Dec 4 7 PM. b41c8c79 p3 calendar: 'FRIDAY DECEMBER 4 Trenton Cursillo Diocesan Mass 7:00 PM Church', with hospitality in the Parish Hall. It is a diocesan Mass in the church and nothing limits who may attend (POLICY: open unless limited). Doubt: it is a movement's event in a room-use calendar. (visitation-brick s17; 085-seed-review, 2026-12-02)
- Add 'Prayer in the Presence', 2nd Tuesdays 7:00 PM, as Adoration? → Leave out. 6666b6d3 p1 lists it under 'Devotions' next to the novenas. The Nov 10 poster (5203d499 p4) says 'Come Pray With Deacon ... experience the intense love of God expressed in scripture, prayer and song!' No issue calls it Adoration, Exposition or a Holy Hour, and POLICY leaves out a devotion that isn't one. What was missing: whether the Sacrament is exposed. The host-and-chalice art suggests it but doesn't say so. (st-joseph-toms-river s24; 095-seed-review, 2026-12-02)
- Add the Adoration Chapel, open daily 9:00 AM-9:00 PM (website only, access code), at St. Joseph Church? → Daily 9 AM-9 PM at St. Joseph. stjosephtomsriver.org (read by the drafter 2026-12-02): 'The Adoration Chapel is now open daily from 9:00am-9:00pm', with an access code. The same site's Mass and Confession times match 6666b6d3 p1 (R6, R38). The site's Find Us lists the church, the PMC (509 Hooper Ave), St. Gertrude and the cemetery, and gives the chapel no address of its own. The bulletins use the PMC for meetings and classes (p5, p7, p8), so the chapel is most likely at the church, reasoning as in st-gabriel-marlboro s25. What makes this hard: there is a second parish building at a different address, no source places the chapel, and neither bulletin mentions it. If the chapel is in the PMC, this is wrong. (The site returned 403 to this review, so I couldn't recheck it.) (st-joseph-toms-river s25; 095-seed-review, 2026-12-02)
- Add the summer Sunday 9:00 AM Mass at St. Gertrude (website only, months not given)? → Leave out. The website says only 'Summer Months', and the bulletins (6666b6d3 p1) give the 2nd Sunday only (s19). Any months would be a guess. Update mode will read the summer bulletins. (st-joseph-toms-river s32; 095-seed-review, 2026-12-02)
- Add the Monday, December 7 4:45 PM Immaculate Conception Mass marked (RE students)? → Leave out. The parish's Advent insert lists 'Monday, 12/7: 4:45 (RE students)'. 32c88201 p4 says 'Monday Students will go to classroom and sit with class' during their 4:45-5:45 class time. This is the class's Mass, like the school Masses left out in st-james-red-bank s34. Hard because it sits in the parish's public list of holy-day Masses, and nothing excludes others; the Dec 8 Masses (s13, s14) cover the holy day. (st-justin-the-martyr-toms-river s26; 095-seed-review, 2026-12-02)
- Add the website's confession on Mondays and Wednesdays, 8:05-8:35 AM after the 7:30 Mass? → Mon & Wed 8:05-8:35 AM. stlukestr.com/confession-times: 'Mondays, & Wednesdays after the 7:30 Mass from 8:05-8:35 am', on the same line as the Saturday 11-12 that e629123f p1 prints. The site's weekly Mass times match the bulletin, and a missing mention is not a conflict (R6), as in st-veronica-howell s27. The doubt: the site's holy-day widget is stale. (st-luke-toms-river s13; 095-seed-review, 2026-12-02)
- Add the website's First Saturday Adoration, 12:30-1:30 PM? → First Saturdays 12:30-1:30 PM. stlukestr.com/adoration: 'We currently have Adoration on the First Saturday of each month from 12:30 pm-1:30 pm'. Neither issue's week holds a first Saturday (R11/R12), and it fits after the 11-12 Saturday confession. This is the same reasoning as st-anthony-of-padua-red-bank s39. The doubt: no issue confirms it continues. (st-luke-toms-river s15; 095-seed-review, 2026-12-02)
- Add the website's Christmas Masses (Dec 24 4 and 6 PM; Dec 25 midnight, 10 AM, 12 PM)? → Leave out. The widget that lists these also gives the Immaculate Conception as '**Monday December 9th', which is 2024's transferred feast, so the Christmas entries can't be dated to 2026. The bulletin (e629123f p1) says 'Holy Days & Holidays ---- As announced'. Unlike st-peter-point-pleasant-beach s14, this widget shows a past year. (st-luke-toms-river s16; 095-seed-review, 2026-12-02)
- Cancel the Mon-Fri 3-4 PM Adoration on Friday Dec 25 and Friday Jan 1 ('Closed Week-ends and Holidays')? → Cancel the holiday. 6c3b41f8 p2: 'Adoration of the Blessed Sacrament ... Monday-Friday: 3pm-4pm Closed Week-ends and Holidays'. Christmas and New Year's Day are plainly holidays, and both fall on Fridays this year. Dec 8 is a holy day, not a civil holiday, so it is left alone. (st-barnabas-bayville s18; 095-seed-review, 2026-12-02)
- Record the Brant Beach weekly schedule every week, or only for its printed dates (Oct 17/18-Dec 19/20)? → Every week. 83dbd7b3 p5 heads the box 'Oct. 17/18-Dec. 19/20'. The Nov 8 and 15 issues headed the same times 'Oct. 17/18-Nov. 21/22', so the end date moves forward as each block is published. Limiting to Oct 17-Dec 20 would drop every time after Dec 20 and repeat that gap every year. The doubt: the schedule after Dec 20 is not printed (see flag). (st-francis-of-assisi-long-beach-island s1; 095-seed-review, 2026-12-02)
- Where is the Advent Communal Reconciliation Service (individual absolution), Saturday December 12, 10:00 AM? → Brant Beach. 83dbd7b3 p5: Brant Beach is the only open church ('Surf City - CLOSED, Beach Haven - CLOSED, Loveladies - CLOSED'). Masses continue there during the repointing; only Wednesday Adoration moved. The p4 card lists the Dec 12 9 AM Guadalupe Mass, held at Brant Beach, just above the service. What was missing: the card names no church. (st-francis-of-assisi-long-beach-island s12; 095-seed-review, 2026-12-02)
- Our Lady of Guadalupe bilingual Mass printed 'Friday, December 12 6:00pm' (Dec 12 is a Saturday): which date? → Sat Dec 12 6:00 PM. The Nov 8 issue (07af046e p5) gives 'bilingual Mass honoring Our Lady of Guadalupe December 12, 6:00pm in St. Mary of the Pines' with no weekday. The feast is Dec 12. 'Friday' (457171b2 p3, 7b934e56 p3) matches Dec 12, 2025, so it is last year's weekday carried forward. This follows st-aloysius-jackson s21, which trusted the date over the weekday. (st-mary-barnegat s35; 095-seed-review, 2026-12-02)


## Log

Newest first: date, what was done, and the `pnpm diocese coverage` numbers after it.

- 2026-11-07: Hand refresh against main (PR #179, branch `refresh/trenton-map-1`): main merged in,
  then a reconcile and an integrate by hand under main's rules, no new batches (the 30 map batches
  of 2026-10-30 stand). Coverage: directory 98/98 accounted for (94 modelled as churches on the
  site), GCatholic 136/136 (116 of the 122 non-excluded modelled). 93 parish rows, 4 of them
  `unsupported` with a `fetch_gap` (Immaculate Conception, Eatontown `extensionless-download-link`;
  Epiphany, Brick `joomla-weblink-redirect` and St. Catharine, Holmdel
  `constant-contact-html-newsletter`, both `no_bulletin` until now; St. Mary, Colts Neck
  `first-pdf-not-current`), 125 churches, 14 exclusions, 3 open. Three `open/` records became
  closed exclusions on sources found by web search: Holy Angels, Hamilton (last Mass 2 July 2017),
  Christ the Redeemer, Mount Holly (23 May 2021) and Our Lady of Peace, Normandy Beach (closed
  after Sandy, demolished 2016). Renamed `st-joseph-millstone` to `st-joseph-millstone-township`
  (parish and church), since Metuchen's St. Joseph, Millstone takes that slug. Nothing merged or
  moved. `audit --fetch`: 239 pairs, all `separate` (5 new reviews for the two rows that left
  `no_bulletin`). `fetch:check` on all 91 rows it read: 86 picked the 8 November issue; St. John
  Neumann, Mount Laurel's eCatholic site was a week behind its John Patrick listing, so the row now
  reads the listing (rechecked: 8 November); St. Mary, Colts Neck and Immaculate Conception became
  `unsupported` (above); St. Dorothea's site was down and Precious Blood's page still ends at 25
  October (both in `research`). The playbook's two sections were condensed to their targets.
- 2026-10-30: Reconcile (045-reconcile) after 30 map batches (4-12 roster entries each, usually
  about 8). Coverage: directory 98/98 accounted for (96 modelled as churches on the site),
  GCatholic 136/136 (118 of the 125 non-excluded modelled). 93 parish rows (2 `no_bulletin`:
  Epiphany, Brick; St. Catharine, Holmdel), 125 churches, 11 exclusions, 6 open. Nothing merged
  or moved between parishes. St. Paul, Princeton now reads John Patrick listing 694 (the latest
  issue, per the settled rule). St. James Chapel, 6 Eglantine Avenue, Pennington became a church
  row under the settled chapel rule. Princeton's campus ministry (Aquinas Institute) went to
  `open/`. The 180 unresolved audit pairs (cohort neighbours, 130 of them on the shared Bon
  Venture host, and two pairs from stray eCatholic embeds) got `separate` reviews citing both
  rows' masthead evidence. `fetch:check` on all 91 bulletin rows: 90 picked their parish's 25 Oct or
  1 Nov issue (St. Francis, LBI's 1 Nov file is misdated by the resolver as 1 Jan); Immaculate
  Conception, Eatontown can't be collected (extensionless `opendoc.asp` links). The seasonal-shore rule now
  says which places were found year-round.
- 2026-10-30: Initialised (factory survey, Run trenton-map-1). Rosters: the diocese's parish
  finder as `directory` (98 pins: 97 parishes and the merged St. Mary of the Lake), GCatholic
  (136 entries, 8 of them Eastern Catholic). Planned 30 map batches in `batches.json` from the
  July 2024 cohort list (234 entries, none excluded). No records yet.
