---
name: Roman Catholic Diocese of Wilmington
state: DE
website: https://cdow.org
status: promoted
gcatholic: wilm0
city_aliases:
  St Michaels: St. Michaels
  Kent Island: Chester
  Ocean Pines: Berlin
  Oak Orchard: Millsboro
  Golden Hill: Church Creek
audit_ignore_groups:
- parishes
promoted: 2026-11-07
---

All of Delaware (New Castle, Kent and Sussex counties: Wilmington, Newark, New Castle,
Middletown, Dover, Milford, Georgetown, Seaford and the beaches at Lewes, Rehoboth and Bethany)
and the nine counties of Maryland's Eastern Shore (Cecil, Kent, Queen Anne's, Talbot,
Caroline, Dorchester, Wicomico, Somerset and Worcester: Elkton, Chestertown, Easton,
Cambridge, Salisbury, Ocean City). Neighbours: Philadelphia across the Pennsylvania line,
Harrisburg (Lancaster County borders Cecil County), Baltimore across the Susquehanna and the
Bay, Camden across the Delaware, and Richmond on Virginia's Eastern Shore; of these only
Harrisburg is mapped. The state here is `DE`, but 34 of the directory's 79 entries are in
Maryland.

The diocese has **no families, clusters or pastorates**. Its 56 parishes (cdow.org/deaneries,
modified 2026-05-26) sit in six deaneries (City, Brandywine Hundred, New Castle, Iron Hill,
Central, Ocean); since Easter 2026 the "United in Christ" plan works through the deaneries on
shared programmes and Mass schedules, not mergers. Shared bulletins are likely in three
places: a parish with **missions** (most Eastern Shore parishes, and St. Joseph, Middletown;
the summer guide names each "mission of ..."); parishes the diocese names together
("Saint Michael the Archangel/Mary Mother of Peace", "St. Mary & Holy Savior Parish", "St
Francis de Sales & Holy Redeemer parish"; the three **Downtown Catholic** parishes in
Wilmington, "individual parishes administered by the one pastoral team"); and a few pairs
under **one pastor** named in the clergy appointments (below). `batches.json` keeps each of
these in one batch.

## Sources

Diocese-wide lists worth reading, what each is good for, and how far to trust it here.

- **Parish directory (the `directory` roster):** cdow.org's "Find A Parish" map,
  https://cdow.org/find-a-parish/, a WordPress "dpi_gis" plugin page that carries every
  entry in the HTML as `<li data-module="parishes" data-name data-address data-latitude
  data-website data-mass-times ...>` (no API call; plain curl with a browser user agent).
  Scraped 2026-10-27 by `scratch/wilmington-map-1/tools/cdow_finder.py`: 79 entries (the page
  also holds 33 schools and 4 jobs, skipped). It lists **churches**, not parishes: missions
  are entries of their own with the parent's website, and some names carry the parish
  ("Holy Savior. St. Mary & Holy Savior Parish"). Good for building pins (all within about
  0.2 km of GCatholic's except the three noted below), Mass times (`mass_times`, decoded
  from the map; Sunday = day 0), and the current parish website. Quirks: St. Francis de
  Sales, Salisbury is in twice (`directory:184`, 413 Wicomico St, no Masses; `directory:175`,
  535 Riverside Dr); the map's own deanery ids are all 0, so `deanery` is joined from the
  deaneries page by name and town. Some websites are wrong: Holy Cross, Dover's is a spam
  page (sub.ireland724.info); Middletown's, St. Mary of the Immaculate Conception's and
  Cambridge's are catholicmasses.org listings, Berlin's a catholicindex.org listing, St. Jude,
  North East's a county churches page, and Corpus Christi's is St. Matthew's site. The
  cathedral, Dover AFB and the two Ukrainian churches are listed; Christ Our King, Our Lady
  of the Highways and St. Joseph's former Middletown church are not.
- **Deaneries:** https://cdow.org/deaneries/ (modified 2026-05-26) names 56 parishes, one
  line each ("Saint Michael the Archangel/Mary Mother of Peace, Georgetown, DE"), in six
  deaneries; this is the diocese's own parish count. All 56 match a directory entry; the 23
  directory entries it doesn't name are missions, the two Ukrainian churches and Dover AFB.
  **Disagreement:** Bishop Koenig's "United in Christ" update (The Dialog, 2026-03-26,
  https://thedialog.org/featured/bishop-koenigs-united-in-christ-update-going-beyond-pre-established-boundaries-experimenting-with-joint-pastoral-initiatives/)
  announces the six-deanery realignment "effective Easter Sunday, April 5, 2026" and lists
  the City Deanery as eight parishes, **without St. Mary of the Immaculate Conception and
  St. Patrick**, which the later deaneries page still lists. Nothing found yet says either
  was merged or suppressed; the downtown batch checks.
- **GCatholic:** `rosters/gcatholic.json` (key `wilm0`), 80 entries with Plus Codes for 77.
  Omits the cathedral; keeps Christ Our King, Wilmington (closed November 2016, now a funeral
  home: The Dialog, 2020-07-30), St. Joseph's former church at 15 W Cochran St., Middletown
  (typed "Former Church") and Our Lady of the Highways, Childs (a shrine). Marks St. Nicholas,
  Wilmington and St. Basil the Great, Chesapeake City "Ukrainian"; lists Our Lady of Perpetual
  Help, Dover AFB as a "Community". **Three Plus Codes are rotated:** its Corpus Christi
  (19322) is on Holy Child, Naamans Rd; its Holy Family (19323) on Corpus Christi, Elsmere;
  its Holy Child (19321) on Holy Family, Newark. Use the directory pin or OSM for these, and
  check Our Lady of Guadalupe, Frankford, whose two pins are about 24 km apart. Many of its
  websites are old domains: of the 73 entries with one, probed 2026-10-27, 42 answered; six
  domains have no DNS (holycrossnet.org, stjohn-stbernadette.org, stmaryscambridge.org,
  stpetertheapostlede.org, immaculateconceptionmarydel.com, mosstp.org); stannsbethany.org,
  stmaryoftheassumption.com, stmarys-holysavior.com, iccparish.org and smspwilmington.com
  didn't answer, the last redirecting to a web-design firm on a first try;
  ccparishwilmington.org is a parked "/lander"; stjudeslewesde.org redirects to an unrelated
  site. Prefer the directory's websites. GCatholic's town names match the directory's except
  Corpus Christi (GCatholic and the deaneries page: Elsmere; directory: Wilmington); the
  deaneries page also puts St. Joseph on the Brandywine in Wilmington, the others in
  Greenville.
- **Mass times (the `summer-guide` roster):** "Summer Vacation Mass Guide",
  https://cdow.org/find-a-parish/summer-vacation-mass-guide/ ("Mass time information is up
  to date as of May 12, 2026"), the coastal and Eastern Shore churches only: 32 churches
  plus two summer-only Mass sites of St. Edmond, Rehoboth (its Parish Hall, and Rehoboth
  Elementary School), 34 entries. The best source here for **which parish a mission belongs
  to**: "St. Rose of Lima (mission of St. Joseph, Middletown, DE)", "St. Andrew (seasonal
  mission of St. Luke – open May 23 – Sept. 6)", "St. Mary Star of the Sea (the Tubman
  Chapel) (mission of St. Mary Refuge of Sinners, Cambridge)"; `group` holds that parent.
  It also says St. Peter, Queenstown was "Reopening July 4, 2026 following renovation".
  Weekend times are summer's. Parsed by `scratch/wilmington-map-1/tools/summer_guide.py`.
  The finder's `mass_times` are the only year-round diocesan Mass times; there is no other
  Mass-times list.
- **Clusters / families of parishes:** none. **Shared pastors** come from the clergy
  appointments The Dialog publishes (search titles with
  `thedialog.org/wp-json/wp/v2/posts?search=appointments&search_columns=post_title`; read
  with `tools/dialog_post.py`). Explicit current pairs: St. Ann and St. Thomas the Apostle,
  Wilmington ("Pastor both of St. Ann, Wilmington and of St. Thomas the Apostle",
  2026-04-27); Holy Child and St. Helena (pastor from 14 January 2026, 2025-12-01); St. John
  the Beloved and St. Catherine of Siena (pastor from 3 September 2025, 2025-08-14);
  Immaculate Conception, Elkton and St. Thomas More Oratory ("Pastor of both", 2024-05-19);
  St. Polycarp, Smyrna and St. Dennis, Galena (2024-05-19). Shared associates: St. Matthew
  and Corpus Christi (December 2025), Holy Cross, Dover and Immaculate Conception, Marydel
  (2024–2025), Holy Family and Resurrection (June 2024). Ended: St. Thomas's pastor
  administered St. Mary Magdalen (October 2025 – April 2026); St. Benedict's administered St.
  Christopher (November 2025 – April 2026); St. Joseph on the Brandywine's administered St.
  Ann (from July 2025). The appointments say who serves where, never what a bulletin covers.
- **Closed parishes and where their records went:** no diocesan list found
  (cdow.org has a "Marriages and Baptisms Archives" page of news, not a records index).
  Closures are dated from The Dialog (thedialog.org, WordPress, readable with curl and its
  REST API; its `search` matches loosely, so add `search_columns=post_title`).
- **Pastoral plan:** "United in Christ" (pastoral letter 2023-05-19; updates 2024-05-22,
  2024-08-01, 2026-03-26), deanery-level collaboration; the Brandywine Hundred dean wrote
  that "it is not about closure – but about vibrancy" (2024-01-08). Its 2026 phase is "a
  diocesan-deanery coordination of Mass schedules", decisions to follow, so expect Mass
  times to change during 2026–27. Nothing in it closes or merges a parish.
- **Other jurisdictions in the territory:** St. Nicholas, Wilmington and St. Basil the Great,
  Chesapeake City (Ukrainian Catholic); Our Lady of Perpetual Help, the Dover Air Force Base
  chapel (436th Airlift Wing chaplaincy). All three are in the directory.

### Bulletin publishers here

From `probe url` on every roster website and the browser on 38 of them (2026-10-27); each
batch settles its own rows.

- **John Patrick Publishing** (church-bulletin.org) prints much of New Castle County and the
  upper shore. Parish sites link `jppc.net/onlinebulletins/<id>template.pdf` (or
  `church-bulletin.org/?id=<id>`), which redirects to a `church-bulletin.org/<slug>` listing
  of dated PDFs; Delaware's numbers are 300-320 and 732. Follow the redirect to learn the
  slug; never guess one, since a wrong slug returns the generic home page with HTTP 200.
  Record `page-pdfs https://www.church-bulletin.org/<slug>`, as Harrisburg and Allentown do,
  even when the parish site has its own bulletin page (it can be a week behind), and use the
  redirect when the parish site answers 403 or 500 or doesn't connect. A listing can outlive
  its parish (313, Christ Our King, lists no PDFs). A "Bulletin" button is often only an
  href to the template: quote visible text (the listing's title, the cover), not the href.
  The site answers 406 to a bare "Mozilla/5.0" agent and the sandbox refuses curl with a
  browser agent, so read it with `pnpm diocese probe get`, `probe pdf` or `visit.py`. Many
  covers are scanned images: render page 1 with `render.py` for the masthead (`fetch:check`
  still passes). A rendered cover lists each church with its times and any status line ("The
  Church is currently closed for repairs"): the current-Mass evidence for a mission or shrine.
- **LPi / ParishesOnline** prints most of the Ocean Deanery, the mid-shore and Kent
  (containers `04/xxxx`) and several northern parishes (`03/xxxx`). Sites on other platforms
  hide the link: a Wix "Bulletin" button goes to `parishesonline.com/find/<slug>` while the
  home page's only PDFs are one-page inserts; an eCatholic site can host no bulletins and link
  ParishesOnline (record the po ids, not the eCatholic id); a Duda or WeConnect page embeds
  `publicationWidget?...id=<lpi id>`, sometimes only in the page source and with the id not
  first (`publicationWidget?type=bulletin&color=gray&id=...`), so grep the HTML for `id=0018`
  and resolve it with `probe po`; quote the bulletin, not the href, which `recheck` can't find. A WeConnect `/publications` page links each issue as
  `parishesonline.com/publication-page/<org>?selectedPublication=<container url>`. Menu links
  can carry a hash suffix (`/bulletin<hash>`): use `visit.py --follow` and read `final_url`.
  The directory's website can be a sister institution's with no bulletin link (Easton's
  parish-and-schools site): try the parish's other directory entries. One container can have
  an organization account per church: record every po-org id on the one row. Org names
  joining two parishes are leads, not proof. A cover's "United in Christ" box of Mass times
  for several parishes is a deanery schedule, not a shared masthead: take the parish and staff
  from page 2 or later. Covers are often image-only, with text only on the ad pages: render
  page 1, and quote the LPi footer ('Parish, City, DE 03-NNNN') as the text naming the
  container; for each church's times render the cover's Mass box or the Mass-intentions page,
  which adds the seasonal sites in summer. `probe pdf --grep` returns pages 1-3 whether or not
  they match: find a notice's page with `--pages N`. In `fetch:check`, freshness `future` is
  normal (issues go up before their weekend), and a cover printing two dates gives issue_date
  `conflict` for a correct pick. Don't take coordinates from an org's own pin (one was about
  3 km off).
- **eCatholic** (about 14 sites): most answered plain `probe url` here; those behind
  Cloudflare answer 403 and load with `visit.py`, and `issues.py ecatholic` reads the files
  without a browser. The weekly issues are `/<id>/bulletins/YYYYMMDD.pdf` on the /bulletins
  page, often up before their Sunday (`fetch:check` freshness `future`); a home page's first PDF link can be a Mass insert under `/documents/`. Some sites host
  no eCatholic bulletins and link John Patrick, FATA Online or ParishesOnline instead: pin
  that listing with `page-pdfs` and leave the eCatholic id out of `publication`. A parish on
  eCatholic and LPi can serve one issue on both (St. Joseph on the Brandywine): compare the
  issues and record both ids on one row. A file can carry a sister parish's pages (St. Ann's
  holds St. Thomas's): read page 1. A /bulletins list can stop months early: before calling
  it stale, check the home page's bulletin link, which can be only an image link to another
  publisher (Bonventure); the `?t=<ms>` upload stamps on the file links show whether a
  parish posts in batches. When a parish domain fails TLS in curl and Chrome
  (ERR_CERT_COMMON_NAME_INVALID), its Wayback copy still shows the eCatholic id, and the
  bulletin's letterhead can name the working domain.
- **J.S. Paluch on Discover Mass** (`discovermass:<church slug>`): a listing can serve the
  same issue as the parish's own copy, re-laid-out (12 pages against 10, the text oddly
  spaced): when the parish site carries the issue, pin that copy and keep the listing in
  `publication` only. Discover Mass caps downloads per IP per day: a 134-byte "Maximum number
  of files downloaded today" reply, which `fetch:check` reports as `not_pdf`, is the cap, not
  the row; retry after the reset.
- **Bonventure** (`sponsors.bonventure.net`, from OSV/Duda, eCatholic and GoDaddy sites, the
  last a stub page with one "CLICK HERE" button): `probe url` misses the link and some sites
  answer 403; `visit.py --text --links` shows "Bulletin" going to
  `sponsors.bonventure.net/?page=<n>`, with issues at `/pdfs/<n>/<YYYY-MM-DD>.pdf` whose page
  1 names the parish (text layer). The https host fails TLS verification from Python but
  loads in Chrome: use `http://` in recipes and evidence (`page-pdfs
  http://sponsors.bonventure.net/?page=<n>`), and `tools/browser_download.py` for the https
  file. A Bon Venture ad footer ("D86910 (JB) - <parish>") only means it sells the ads; the
  PDF can be self-hosted.
- **FATA Online** (`fataonline.com/bulletins/<code>`, linked from an eCatholic site): record
  `page-pdfs http://fataonline.com/bulletins/<code>`. File names carry no date, so
  `fetch:check` reports `unverified`: take identity and date from the cover. The Mass boxes'
  church names can be in an image layer, leaving only the times in the text: render page 1 to
  see the churches, and quote trustee or calendar lines.
- **Self-hosted:** Duda sites list weekly PDFs on /bulletins as
  `irp.cdn-website.com/<site>/files/uploaded/<date>.pdf`, newest first, so `page-pdfs
  <bulletins page>` needs no filter; but a Duda bulletins page can be abandoned while the home
  page links the live bulletin elsewhere (St. Hedwig's stops in December 2024; it is John
  Patrick). A page linking `/images/Bulletin_<M.D.YY>.pdf` lists them oldest first; `page-pdfs`
  with `filename=Bulletin_*.pdf` still picks the newest. A WordPress archive that also lists
  forms and calendars needs a filename filter (`filename=Bulletin-*.pdf`). A WordPress page
  can list dated posts that each wrap the PDF in an iframe, with no PDF link on the listing:
  record `dated-post <bulletins page>`, not `page-pdfs`, and confirm the uploads with
  `/wp-json/wp/v2/media?mime_type=application/pdf`; a check run while the newest post is
  going up can fail once with `NoBulletin`, so rerun it before recording a block. A site that
  answers 403 to curl can list the same dated files in the browser (holycrossdover.org).
- **HTML-only bulletins:** a "Bulletin" menu item can lead to a page whose slug doesn't say
  bulletin (a Wix `/fr-dan-s-corner`), so read the menu labels and hrefs in the page source,
  not only links named for bulletins. Weekly announcements as HTML text with no PDF or image
  are `bulletin_provider: unsupported` with `fetch_gap` kind `html-only-bulletin` (README,
  *What to flag*), not `no_bulletin`.
- **Sites that fail in the browser too:** many roster websites are dead old domains; read
  the parish's working domain or its publisher instead. A site down in one session can load
  later the same day (visitstfrancis.org, map 024): try again before recording a block, then
  look for the bulletin on a publisher (parish-site-access skill).

## New lessons

Lessons map jobs reported, as written, for the next `integrate` to merge into *Bulletin publishers here* and *Rules settled*. Every map job reads them.

## Rules settled for this diocese

Decisions that apply to more than one record, and who made them.

- **Eastern Catholic churches** (St. Nicholas, Wilmington and St. Basil the Great, Chesapeake City, both Ukrainian) are excluded as `other-jurisdiction`, as in every other diocese here. (accepted by survey-review, 002-survey-review, 2026-10-27) Confirm the jurisdiction on the eparchy's or ordinariate's own list (Archeparchy of Philadelphia: ukrcatholic.org/parishes, formerly ukrarcheparchy.us; the Archdiocese for the Military Services is milarch.org, not archmil.org, which is Milwaukee) and on GCatholic's 'Jurisdiction:' line, which names the Military Services archdiocese for the Dover AFB chapel; dover.af.mil answers 403 to curl but loads with `visit.py` (map 027, batch `other-jurisdiction`, 2026-10-27; whether a base chapel is better `no-public-mass` is flagged to the owner).
- **Shared pastors don't make shared bulletins.** A pair under one pastor (St. Ann and St. Thomas the Apostle; Holy Child and St. Helena; St. John the Beloved and St. Catherine of Siena; St. Polycarp and St. Dennis; Immaculate Conception, Elkton and St. Thomas More Oratory) is one row only when one current bulletin covers both. (accepted by survey-review, 002-survey-review, 2026-10-27) Both outcomes occur: Holy Child and St. Helena print two bulletins under Fr. Carrier (map 003, 2026-10-27); St. Ann's eCatholic file has carried St. Thomas's pages since at least 26 July 2026 while sainttom.org's own bulletins page went stale in June (map 004, 2026-10-27). Check the sister parish's homepage "bulletins" link, not only its own bulletins page, and read page 1 of the file. A shared associate printed on both covers is no different: Holy Family and Resurrection (Rev. Francis Okorie) print separate John Patrick bulletins, 308 and 310 (map 008, batch `newark-hockessin`, 2026-10-27). Immaculate Conception, Elkton and St. Thomas More Oratory (Fr. Jasper) are separate too: the Newman Center publishes only a semester newsletter and limits Mass to the university community, and Immaculate Conception's bulletin never mentions it (map 012, batch `elkton-newark-oratory`, 2026-10-27; whether its Mass counts as public is the owner's call, flagged by that batch). St. Polycarp and St. Dennis print separate John Patrick bulletins (301 and 732) although St. Dennis's cover gives St. Polycarp's office and livestream as contacts: compare mastheads and Mass schedules, not contact lines (map 016, batch `smyrna-galena-chestertown`, 2026-10-27). Holy Cross, Dover and Immaculate Conception, Marydel are one row: one cover headed by both names with a Mass box each, one staff list, and a pastor's column to one "collaborative Parish community" (map 018, batch `dover-milford`, 2026-10-27). St. Mary Refuge of Sinners, Cambridge and Our Lady of Good Counsel, Secretary share a pastor but print separately (map 020, batch `talbot-dorchester`, 2026-10-27).
- **A seasonal worship site keeps its church row** with a dated `revisit` for its next season: St. Andrew, Ocean City ('seasonal mission of St. Luke – open May 23 – Sept. 6'), St. Mary Star of the Sea, Church Creek ('Memorial Day weekend through late September'), and St. Mary Star of the Sea, Ocean City if its Sunday Mass is summer-only. (accepted by survey-review, 002-survey-review, 2026-10-27) Sources can disagree on the season: for Church Creek the bulletin says Memorial Day through Labor Day weekend, the parish site to the last Sunday in September; record each source's dates and don't pick (map 020, batch `talbot-dorchester`, 2026-10-27). A summer-guide season note can be wrong: it marks St. Mary Star of the Sea, Ocean City's Sunday 7 AM '(Memorial Day – Labor Day)', but the November bulletin and the parish's Mass-times page show it year-round, so that church is not seasonal. Read an off-season bulletin before making a church seasonal (map 026, batch `ocean-city`, 2026-10-27).
- **A directory Mass time is not proof of a weekly Mass.** A chapel's single time in the `directory` roster can be one annual Mass (St. Patrick Chapel, Conowingo: 'Sat 10:00' is the 12 September annual Mass; the bulletin says 'As Announced'), so check the bulletin before recording a time as weekly. (map 014, batch `cecil-good-shepherd`, 2026-10-27; whether such a chapel stays a church with no weekly times is flagged to the owner by that batch) The roster's other per-church details are no better: a two-church parish's entry can merge both churches' Mass slots (St. Benedict, Ridgely lists St. Elizabeth's Friday and Saturday times), a reopened mission can show none (St. Peter, Queenstown; map 019, batch `mid-shore-north`, 2026-10-27), and a mission's ZIP can be the parent's, in the directory and in GCatholic (St. Michaels given Easton's 21601 by both, Cordova by GCatholic; map 020, batch `talbot-dorchester`, 2026-10-27). Take each church's Mass times and ZIP from the bulletin's schedule block, which prints each church's address. Read the heading over each time there: a bulletin's devotions list can give a mission a weekly service that is not Mass (Our Lady of Guadalupe, Frankford: a Friday 6:30 PM Spanish prayer service and rosary; map 022, batch `sussex-beaches`, 2026-10-27).

## Seeding precedents

Seed questions `seed-review` settled that no rule covered: the situation, the choice and the parishes. Later reviews in this diocese follow them; only the owner turns one into a rule.

- Add the website's December 1 Penance Service at 6:00 PM? → Dec 1, 2026 6:00 PM. Went with the lean (include). Only the homepage banner gives it: 'Penance Service will be December 1st at 6:00p.m.' The Nov 29 bulletin (a2905e6c) doesn't mention it, and neither do the three older issues, in their text or their images. Under R6 a missing mention is not a conflict. The homepage's Mass and confession times match the bulletin, and Dec 1 falls in the first week of Advent 2026, after as_of. What made this hard: the banner names no year, and the bulletin printed two days earlier is silent, so it could be a stale 2025 banner. (immaculate-heart-of-mary-wilmington s17; 004-seed-review, 2026-12-02)
- Add the Dec 14 Advent confessions (12-2 PM, 5-7 PM) at St. Thomas too? → Yes, at St. Thomas. Lean kept. a83904a8 p6, under the St. Thomas News heading: 'ADVENT CONFESSIONS. On Monday, December 14, 2026, special Advent confession times will be offered in the Church from 12:00 p.m. to 2:00 p.m., and from 5:00 p.m. to 7:00 p.m.' The p4 St. Ann copy adds Dec 17, and the p6 copy drops it, so the notice was edited for St. Thomas rather than repeated by accident. What made this hard: no page says 'St. Thomas' in the notice itself, and sainttom.org is silent. (st-ann-st-thomas-wilmington s28; 026-seed-review, 2026-12-02)
- Add St. Peter's Christmas Midnight Mass as Dec 25, 12:00 AM? → Dec 25, 2026 12:00 AM. Lean kept. f4b62a19 p1 lists 'St. Peter the Apostle-MIDNIGHT MASS' between the Dec 24 Christmas Eve Masses and the Dec 25 Christmas Day Mass, so it is the night of Dec 24-25, which is 00:00 on Dec 25. That is how St. Ann's Midnight Mass (st-ann-st-thomas s32) is recorded in this chunk. Missing: any clock time. If the parish starts it earlier, update mode will catch the printed time. (holy-spirit-st-peter-the-apostle-new-castle s22; 026-seed-review, 2026-12-02)
- Add the Young Adults Group's Dec 6 Exposition after the 11:00 AM Mass at St. Peter? → Leave out. Lean kept. f4b62a19 p5: 'YOUNG ADULTS GROUP AGES 20-40 ... CHURCH MEETING ROOM Following 11:00AM Mass December 6 Exposition of the Blessed Sacrament Guided Advent Meditation ... Meal/fellowship to follow'. It is a program for an age group, held in a meeting room, with Exposition as one part and no time of its own, so it is not public Adoration. (holy-spirit-st-peter-the-apostle-new-castle s23; 026-seed-review, 2026-12-02)
- Spanish Saturday Mass at 7:30 PM (bulletins) or 7:00 PM (website)? → Sat 7:30 PM. Lean kept. All four issues print the Spanish Saturday Mass at 7:30PM in the schedule box, and the newest intentions (8448716a p4) give 'Saturday, December 5 ... 7:30PM'. Only the homepage gives 7:00, and its footer is dated 2024. (our-lady-of-fatima-new-castle s4; 026-seed-review, 2026-12-02)
- Thursday weekday Mass at 8:30 AM or 9:00 AM? → Thu 8:30 AM. Lean kept. 8448716a p4 prints 'Thursday, Deember 3 / 9:00AM'. The 9:00 is the time the Nov 26 Thanksgiving line used, and the misspelled date suggests only the date was retyped over that template (R39). Nov 12 and Nov 19 were 8:30AM, the homepage gives Thursday 8:30am, and Mon/Tue/Fri stay at 8:30. What made this hard: the newest issue gives 9:00 with no reason. A one-day 9:00 on Dec 3 is possible, and no option can record it. (our-lady-of-fatima-new-castle s8; 026-seed-review, 2026-12-02)
- Tuesday Adoration: ends at 6:00 PM (Sacraments box) or 6:30 PM with Benediction (Hispanic ministry box)? → Tuesdays 3:00-6:30 PM, Benediction. Lean kept. 2fac2653 p4 (Ministerio Hispano): 'ADORACION AL SANTISIMO TODOS LOS MARTES 3 pm - 6:30 pm - Exposicion del Santisimo 6:30 - Bendicion 7 pm - Misa'. This is the detailed timetable. The p2 Sacraments box ('Tuesdays, 3:00-6:00 PM') is a short summary, and the Hispano website page agrees with p4. (st-catherine-of-siena-wilmington s13; 026-seed-review, 2026-12-02)
- Corpus Christi Saturday Confession: the bulletins' 3:00-3:45 PM or the website's 3:15 PM? → Saturdays 3:00-3:45 PM. Lean kept. All four issues' CC box (2ac8dd62, a4fd38f2, ffe16482, b94256da p1) print 'CONFESSIONS Saturday | 3:00pm - 3:45pm'. The website's 3:15 PM sits on a page whose St. Matthew confession wording is already out of date against the newest issue. (st-matthew-corpus-christi-wilmington s17; 026-seed-review, 2026-12-02)
- Christmas Eve (Thu Dec 24): the Thursday Nights list says 'regular holiday Masses'. Cancel that night's 6 PM Adoration and 7 PM Mass at St. John's? → Cancel on Dec 24. Lean kept. 44453a43 p5, the Thursday Nights flyer (Adoration 6:00 pm and Mass 7:00 pm at St. John's), lists 'December 24 - regular holiday Masses'. The Thursday Nights program gives way to the Christmas Eve schedule that night, which counts as a replacement under R17. The risk is that a Christmas Eve Mass happens to be at 7 PM at St. John's; update mode will add the holiday Masses when they are printed. (st-john-the-baptist-holy-angels-newark s16; 026-seed-review, 2026-12-02)
- Holy Angels Sunday confession is 'durante las misas a 11AM y 1PM' (during the 11 AM and 1 PM Spanish Masses). Record it at those Masses' start times with no end? → At 11:00 AM and 1:00 PM, no end. Lean kept. 44453a43 p1, Holy Angels box: 'Sunday-Domingo ----- durante las misas a 11AM y 1PM (Espanol)'. The clock times are printed and it recurs in both issues, so it is recorded at the Masses' start times with no end, with the note. What made this hard: POLICY has no rule for confession heard during Mass. (st-john-the-baptist-holy-angels-newark s29; 026-seed-review, 2026-12-02)
- Holy Angels' Adoration chapel is open 24 hours, doors unlocked 7 AM-9 PM, 'Overnight: Please ring doorbell for admittance.' Which access? → Code after hours, unlocked 7 AM-9 PM. Lean kept. 44453a43 p1: 'Chapel now open 24 hours ... Doors unlocked 7 AM-9 PM. Overnight: Please ring doorbell for admittance.' Entry is restricted outside 7 AM-9 PM, which is closest to code-after-hours with open=07:00-21:00, and the note says a doorbell is used, not a code. 'Not stated' would be false, because the bulletin does state the access. What made this hard: R46 has no doorbell value. (st-john-the-baptist-holy-angels-newark s31; 026-seed-review, 2026-12-02)
- Add a weekly Saturday 6:00 PM Mass at Holy Angels (beyond the last-Saturday Children's Mass)? → Leave out. Lean kept (C1 lean). Both schedule boxes (44453a43, 64f90be5 p1) give Saturday 6:00 pm only as the Last Saturday Children's Mass. A weekly 6 PM appears only in the intentions for Nov 7 and Nov 14, and the Nov 21 intentions have none. (st-john-the-baptist-holy-angels-newark s32; 026-seed-review, 2026-12-02)
- Add Thursday Spanish/bilingual Adoration at Holy Angels after the 7 PM Mass? → Thursdays 7:30 PM. Lean kept. Only the older issue gives it: the flyer at 64f90be5 p6 ('Thursdays at 7pm Holy Angels Church (Spanish)') and its calendar (7:30 PM). 7:30 is the calendar's clock time and also POLICY's time after the 7 PM weekday Mass. Missing: the newest (Nov 15) calendar for Nov 19 does not list it, and the Nov 22 and Nov 29 issues are not stored. (st-john-the-baptist-holy-angels-newark s33; 026-seed-review, 2026-12-02)
- Add the First Friday 9:00 PM Spanish Mass at Holy Angels? → First Fridays 9 PM. Lean kept. 64f90be5 p6, the parish Adoration flyer: 'First Friday of Month - After the 9 pm Spanish Mass until 6 am Spanish Mass - Holy Angels Church and then St. Michael Chapel'. This is a named monthly service printed by the parish, and neither read week holds a first Friday (R12). The schedule boxes are silent but do not contradict it. (st-john-the-baptist-holy-angels-newark s34; 026-seed-review, 2026-12-02)
- Add First Friday overnight Adoration at Holy Angels, from after the 9 PM Spanish Mass until the 6 AM Mass? → First Fridays from 9:30 PM, no end. Lean kept. Same flyer (64f90be5 p6): overnight Adoration on first Fridays after the 9 pm Spanish Mass, starting 21:30 under R10, with no end because it runs into the next day (R33). Decided the same way as s34, since both rest on the same flyer. (st-john-the-baptist-holy-angels-newark s35; 026-seed-review, 2026-12-02)
- Add Sunday Confession a half hour before each Sunday Mass (website only)? → Leave out. AGAINST THE LEAN. 858db32d p4: 'Reminder: The Sacrament of Reconciliation is offered at St. Hedwig Church - Monday - Friday between 5:30-6:30pm (during Eucharistic Adoration) in the Chapel and on Saturday from 3-3:45pm before the 4pm Mass in the church.' This is a full list of confession times, and it leaves out Sunday. The website footnote '*One-half hour before each weekend Mass' does not match Saturday either (it implies 3:30-4:00, the bulletin gives 3:00-3:45), so it reads as a generic or older line rather than a current Sunday schedule. This differs from the immaculate-heart s17 precedent: there the bulletin was only silent, while here its own complete confession list leaves Sunday out. (st-hedwig-wilmington s26; 026-seed-review, 2026-12-02)
- Cathedral Friday confession: the bulletin's 11:30 AM-12 noon or the website's 11-11:45 AM? → Fridays 11:30 AM-12 noon (bulletin). Lean kept. All four issues (9dfa9b75, 4c99c3ad, d167e49b, d6362ca0 p1) print 'Cathedral of Saint Peter Monday, Wednesday & Friday 11:30 am-12 noon'. The website's Friday 11-11:45 comes from an undated page. (downtown-catholic-wilmington s23; 026-seed-review, 2026-12-02)
- Add the website's Friday 11 AM-12 noon Adoration for Priestly Vocations at the Cathedral? → Fridays 11 AM-12 noon. Lean kept. Website only: 'Adoration for Priestly Vocations Fridays: 11 am-12 noon'. No bulletin prints a Cathedral Adoration schedule, so the website is not contradicted (R6; same reasoning as the immaculate-heart s17 precedent), and the page's Mass and Mon/Wed confession times match. What made this hard: the same Friday block's confession time disagrees with the bulletin (s23), so the block may be out of date. (downtown-catholic-wilmington s24; 026-seed-review, 2026-12-02)
- Add the Saturday 7:00 PM Spanish Mass at St. Agnes that only the website's schedule widget gives? → Leave out. Lean kept. No bulletin (p1 boxes or calendars of e832b3d7, 60ed3098, 4104b774) lists a Spanish or 7 PM St. Agnes Mass, and the parish's own /mass-times page omits it. The widget that gives it also says 'Daily Mass Mon Fri 9:00 AM' and Dec 8 6:30 AM, both against the bulletin (Tue-Thu 9 a.m.; Dec 8 6:30pm at St. Agnes), so it is stale. (good-shepherd s25; 026-seed-review, 2026-12-02)
- Add first-Friday Adoration 9:30-11:00 AM with Benediction, which only the website's schedule widget gives? → Leave out. Lean kept. The same stale widget is the only source and names no church. The Nov 1 issue's calendar covers first Friday Nov 6 and lists no Adoration. (good-shepherd s26; 026-seed-review, 2026-12-02)
- Add confession on request after each weekday Mass (30 min after it starts)? → After each daily Mass. Lean kept (C5). c21f751e p1, and all four issues: 'Sat. 3:15pm or upon request after daily Mass'. Timed 30 minutes after each weekday Mass starts (R10), with an on-request note. (st-elizabeth-ann-seton-bear s10; 026-seed-review, 2026-12-02)
- Cancel the 1st Friday 9:00 AM Mass on Jan 1, 2027, since the 10:00 AM holy-day Mass 'will also be our 1st Friday Mass'? → Cancel Jan 1 9:00 AM. Lean kept. c21f751e p2: 'Friday January 1 at 10:00am. This will also be our 1st Friday Mass with multiple intentions.' The 10:00 Mass replaces the 9:00 first-Friday Mass that day, which is a replacement under R17, so the 9:00 is cancelled. (st-elizabeth-ann-seton-bear s24; 026-seed-review, 2026-12-02)
- Mon & Sat 8:30 AM Masses at Sacred Heart run 'only during November, Advent and Lent'. Record them with season Nov 1-Dec 24 (Lent can't be expressed)? → Season Nov 1-Dec 24. Lean kept. 78875e74 p1: 'Mon., Tues., Wed., Fri. and Sat. Mass at 8:30 am (Monday & Saturday only during November, Advent and Lent)'. November through Advent is always Nov 1 to Dec 24; Lent can't be expressed, and update mode will read it. The website's daily list leaves out Mon/Sat, which fits a seasonal Mass. (sacred-heart-chestertown s8; 046-seed-review, 2026-12-02)
- Thanksgiving Mass 'will be at 8:30 A.M. at Sacred Heart'. Cancel St. John's usual Thursday 8:30 AM Mass on Nov 26? → Cancel Nov 26 at St. John. Lean kept. 78875e74 p4: 'THANKSGIVING MASS ON THURSDAY NOVEMBER 26TH WILL BE AT 8:30 A.M. AT SACRED HEART.' The parish's only Thursday Mass is St. John's 8:30. The same hour in the other town moves it, which is a replacement under R17/R40. (sacred-heart-chestertown s14; 046-seed-review, 2026-12-02)
- Monthly Thursday 5:30-6:30 PM Adoration with Benediction at Sacred Heart: first Thursday or third Thursday? → Leave out. AGAINST THE LEAN (leave out). Website only, and the page contradicts itself: 'every First Thursday at Sacred Heart' twice, but 'The Third-Thursday adoration is always at Sacred Heart Church' once. The homepage calendar (saved site page, checked 2026-12-02) lists Wed Dec 2, the First Friday Adoration at St. John on Fri Dec 4, and Tue Dec 8, but nothing on Thu Dec 3, so the recurring calendar does not back 'first Thursday'. No bulletin mentions it (78875e74 covers third Thursday Nov 19 and prints none). Recording the wrong week would send people to a closed church. What made this hard: either week may be true, and update mode will add it when a bulletin prints it. (sacred-heart-chestertown s16; 046-seed-review, 2026-12-02)
- Friday morning Adoration in the Sacred Heart chapel after the 8:30 AM Mass: 9:30 AM-12 noon or 9:00 AM-12 noon? → Fridays 9:30 AM-12 noon. Lean kept. The website prose is specific: 'exposed on the altar in the chapel at Sacred Heart every Friday after Mass from 9:30 AM until around Noon'. 78875e74 p1: 'Rosary and Divine Mercy Chaplet following daily masses' fills 9:00-9:30. The widget's 9:00 is the less specific statement. (sacred-heart-chestertown s17; 046-seed-review, 2026-12-02)
- Spanish confession 'de 10 a 10:30 am' names no day. Record it on Sundays, before the 11 AM Spanish Mass? → Sundays 10:00-10:30 AM. Lean kept. b502c863 p1 (and e5ee7adf, e0f6bfa9): 'RECONCILIATION: Sunday 7:00-7:30 am or by appointment / Confesiones en Español de 10 a 10:30 am'. The line continues the Sunday entry and ends just before the Sunday 11 AM Spanish Mass. gpt-6-luna read it the same way. Missing: a printed day. (st-dennis-galena s6; 046-seed-review, 2026-12-02)
- Add Holy Cross's First Friday Communion for Reparation Vigil (8 PM confessions, 9 PM Mass, Oct-June), which only the website gives? → Leave out. Lean kept (leave out). Website only and undated. The Nov 1 issue's week holds first Friday Nov 6, and its intentions list only the 8:00 AM Friday Mass, with no 9 PM or midnight Mass. The same site's homepage confession time (8:45) is contradicted by the bulletins (8:30). Decided like good-shepherd s26, where a read issue covering the first Friday showed nothing. (holy-cross-immaculate-conception-dover-marydel s33; 046-seed-review, 2026-12-02)
- Add Reconciliation Monday confessions Dec 21, 3-7 PM, at Our Mother of Sorrows? → Dec 21 3-7 PM at Our Mother of Sorrows. Lean kept. 44ecd4e7 p2, the pastor's letter: 'we will have another Reconciliation Monday here on 21 December. Confessions from 3 pm to 7 pm.' The p4 calendar's Dec 21 cell lists 'Reconciliation Monday ... 4:45p Adoration', and the Monday Adoration and confession are at Our Mother of Sorrows (p1, p3). What made this hard: 'here' names no church. (our-mother-of-sorrows-st-peter-centreville s23; 046-seed-review, 2026-12-02)
- Add a Dec 7 Adoration at 4:30 PM (calendar) at Our Mother of Sorrows? → Dec 7 4:30 PM Adoration. Lean kept. 44ecd4e7 p4 calendar, Dec 7: '4:30p Adoration / 5:00p Mass-STP'. Dec 14 and 28 instead read '4:45p Confession and Adoration', so Dec 7 is a dated variation on the Immaculate Conception vigil night (R40). The weekly 4:45 slot stays, since nothing cancels it (R17). (our-mother-of-sorrows-st-peter-centreville s24; 046-seed-review, 2026-12-02)
- First Saturday Exposition & Benediction 'after Mass': after which Mass? → After the 4:00 PM Mass at St. Elizabeth (5:00 PM). Lean kept. 86ba7d37 p2, Dec 5 list: 'First Saturday Mass – 9:00a.m. – SB Church / First Saturday Rosary – 3:30p.m. – SE Church / Confessions – 3:00-3:45p.m./Mass – 4:00p.m. – St. Elizabeth Church / First Saturday Exposition & Benediction after Mass'. It follows the St. Elizabeth First Saturday Rosary and 4 PM Mass, so 5:00 PM by R10. What made this hard: gpt-6-luna read it as after the 9 AM Mass at St. Benedict, and the list isn't strictly in time order. (st-benedict-st-elizabeth-ridgely s21; 046-seed-review, 2026-12-02)
- Star of the Sea summer Sunday 9 AM Mass: season ends Labor Day weekend (bulletin) or the last Sunday in September (website)? → Memorial Day wknd - last Sunday of Sept (5/24-9/30). AGAINST THE LEAN (5/24-9/30). The two website pages agree with each other: /mass-schedule 'From Memorial Day to the last Sunday in September', and the homepage 'Memorial Day weekend through September 27, 2026', a date someone wrote this year. The bulletin line 'Memorial Day Weekend though Labor Day Weekend' (a849f7aa p1) is a fixed box reprinted in November, out of season. The bulletin-over-website precedents (st-matthew s17, downtown s23) rested on undated or stale pages, which this site isn't. What made this hard: no summer-time bulletin is stored to settle it. (st-mary-refuge-of-sinners-cambridge s10; 046-seed-review, 2026-12-02)
- Cancel the weekly Friday 8:00 AM Mass on Christmas Day and New Year's Day, when the 9:00 AM holiday Mass is printed? → Cancel 8:00 AM on Dec 25 and Jan 1. Lean kept. Homepage: 'Daily Masses which fall on a national holiday will be celebrated at 9:00 AM', which is a stated move (R17). e31ada27 p1 prints only 9:00 a.m. on Dec 25 and Jan 1, and the Thanksgiving intentions (3bce5c7a p3) show only 9:00. (st-jude-the-apostle-lewes s28; 046-seed-review, 2026-12-02)
- Add the Advent Sunday Adoration, 2-7 PM at St. Michael, as a seasonal weekly slot (Nov 29-Dec 24)? → Advent Sundays 2-7 PM (season 11/29-12/24). Lean kept. 0ae5d824 p4: 'Advent of Adoration Sundays from 2:00 PM to 7:00 PM at Saint Michael the Archangel', and the p10 calendar lists it on Nov 29 and Dec 6. The fixed 11/29-12/24 season is exact for 2026; update mode can correct later years. (st-michael-mary-mother-of-peace-georgetown s24; 046-seed-review, 2026-12-02)
- The schedule box says 'Regular scheduled times exclude Holy Days'. Cancel Mary Mother of Peace's Friday 9 AM Mass on the Friday holy days, Dec 25 and Jan 1, whose holy-day lists give other times? → Cancel. Lean kept. 0ae5d824 p2, printed in the Mass schedule box: 'Regular scheduled times exclude Holy Days.' p9 gives Mary Mother of Peace 7:30 & 11:00 AM on Christmas and 11:00 AM on Jan 1. The parish says the regular 9 AM does not apply, which is a stated replacement (R17; like st-elizabeth-ann-seton-bear s24). (st-michael-mary-mother-of-peace-georgetown s47; 046-seed-review, 2026-12-02)
- Cancel the first-Friday Adoration (9:30-10:30) and Confession (9:30-10:00) at Mary Mother of Peace on Jan 1, 2027, since both follow the 9 AM Mass that the holy-day schedule leaves out? → Cancel Jan 1. Lean kept. 0ae5d824 p2: 'first Friday of every month following the 9 am Mass ... Regular scheduled times exclude Holy Days.' Both are regular scheduled times tied to the 9 AM Mass, which is not held on Jan 1 (s47). (st-michael-mary-mother-of-peace-georgetown s49; 046-seed-review, 2026-12-02)
- Cancel St. Michael's Thursday 7 PM Spanish Mass on Christmas Eve (Dec 24), when the parish lists 6 PM English and 8 PM Spanish Christmas Eve Masses there? → Cancel Dec 24 7 PM. Lean kept. 0ae5d824 p9: 'CHRISTMAS EVE MASSES ST. MICHAEL THE ARCHANGEL ... 6:00 PM - ENGLISH 8:00 PM - SPANISH'. A 7 PM Spanish Mass between them, an hour before the 8 PM Spanish one, isn't credible: the Christmas Eve schedule replaces it, as with the newark s16 Christmas Eve precedent. What made this hard: Dec 24 is not itself a holy day, and no line cancels it. (st-michael-mary-mother-of-peace-georgetown s51; 046-seed-review, 2026-12-02)


## Log

Newest first: date, what was done, and the `pnpm diocese coverage` numbers after it.

- 2026-11-07: Hand refresh of Run wilmington-map-1 (PR #170) against main: merged main and
  reran reconcile and integrate by hand under main's current rules. Records: 50 parish rows
  (48 with a bulletin `fetch` collects; St. Thomas More Oratory `no_bulletin`; Holy Name of
  Jesus, Pocomoke now `unsupported`, `fetch_gap` `html-only-bulletin`: its "Bulletin" is a
  weekly HTML page), 77 churches, 6 excluded, 1 open. Our Lady of the Highways, Childs went
  from open/ to excluded (`other`): the Oblates' pages show it is a roadside statue on I-95.
  Coverage: directory 79/79 accounted for (72/76 modelled), GCatholic 80/80 (70/74),
  summer guide 34/34 (34/34); one church in no roster (St. John the Baptist, Newark). No
  merges or moves. Audit with today's pairing: 116 candidate pairs, 16 with content-supported
  `separate` reviews; the other 100 come only from the deanery `group`s (no publisher-account
  or host pairs), which share programmes here, not bulletins, so no reviews were written for
  them. `fetch:check` on all 48 rows (`scratch/wilmington-map-1/refresh/`): 39 picked the 8
  November issue (St. Joseph, Wilmington current again) and St. Luke the 15 November one;
  Holy Cross/Marydel, Our Lady of Lourdes, St. Elizabeth and Good Shepherd the 1 November
  one; St. Ann, Bethany Beach the 8 November one now that Discover Mass's cap reset; St.
  Paul, Delaware City failed once and picked the 8 November issue on a rerun. Not current: St. Paul, Wilmington (2 August, 97 days; no other channel
  found) and Holy Child (18 October; the container has posted nothing since), each with a
  dated `research` retry.

- 2026-10-27: Reconciled (job 028, Run wilmington-map-1) after 19 map batches (6 to 18
  roster entries each, usually 8 to 10). Records: 50 parish rows (48 with a bulletin; St.
  Thomas More Oratory and Holy Name of Jesus, Pocomoke `no_bulletin`), 77 churches, 5
  excluded, 2 open. Coverage: directory 79/79 accounted for (72/76 modelled), GCatholic
  80/80 (70/75), summer guide 34/34 (34/34); one church in no roster (St. John the Baptist,
  Newark, explained in its record). No merges or moves: every batch flag was an owner
  question or already recorded. The audit's real candidates (shared-pastor pairs and the
  four Bonventure-hosted parishes) are now 16 content-supported `separate` reviews; its
  other 1,112 pairs come only from the deanery `group`s and GCatholic's empty group (`,` on
  all 80 entries). `fetch:check` on all 48 rows: 48 distinct files; 38 this week's issue,
  five next week's (`future`), St. Luke's two-date cover (`conflict`), Good Shepherd
  undated (24-25 October on the cover); not current: St. Paul, Wilmington (2 August, 86
  days), St. Joseph, Wilmington (11 October, 16 days), and St. Ann, Bethany Beach (Discover
  Mass daily cap; retry from 2026-10-28).

- 2026-10-27: Initialised (factory survey, Run wilmington-map-1). Rosters: GCatholic (80
  entries), the cdow.org parish map as `directory` (79), the Summer Vacation Mass Guide as
  `summer-guide` (34). Planned 19 map batches in `batches.json` (193 entries, none excluded).
  No records yet.
