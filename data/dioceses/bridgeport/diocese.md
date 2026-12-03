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
- Record the federal-holiday cancellation of St. Patrick's 7:00 AM Mass on Thanksgiving, Thu Nov 26? → Cancel Nov 26 7:00 AM at St. Patrick. Both issues' standing line (1ef9677a p2, 4335398c p2) says 'FEDERAL HOLIDAYS: 12:10 pm St. Augustine - NO Mass at St. Patrick', which is a stated cancellation (R17), and 4335398c p9 names Nov 26 as Thanksgiving. The date is on or after as_of, so R16 keeps it. Hard because the bulletin pairs a standing rule with a named date, much as st-mark-stratford s37 did, but not exactly the same case. (cathedral-parish-bridgeport s39; 029-seed-review, 2026-12-03)
- Add a 10:00 PM Mass for the Holy Souls on the second Friday of each month, at St. Charles? → Second Fridays 10:00 PM at St. Charles. 1042e210 p7 Special Monthly Masses box (all three issues) names no church, but every other entry I can check is at a St. Charles time (2nd/3rd Sunday 12:45 PM, last Sunday 8:45 AM; St. George has neither). The Dec 11 second-Friday 10:00 pm Mass is at Parroquia St. Charles Borromeo (p4). Hard because of R32: the church is inferred, not printed. See the advisory flag on the s30 duplicate. (st-charles-borromeo-bridgeport s34; 029-seed-review, 2026-12-03)
- Add the 24-hour St. Padre Pio Perpetual Adoration Chapel, and at which church? → Leave out. 1042e210 p7 (a fundraising box) and the website say only that the chapel is open. I read all of p1-7 and found no address or church. The parish has two churches, so POLICY leaves out a chapel whose location is unclear. Lean kept. (st-charles-borromeo-bridgeport s35; 029-seed-review, 2026-12-03)
- Add weekly Tuesday and Wednesday 7:30 PM Masses that appear only in the intentions? → Leave out. Leaning per C1. The schedule box in all three issues (1042e210 p7) gives Tue 7:00 pm Haitian and Wed 7:00 pm Spanish, with no Tue/Wed 7:30. The newest intentions list Tue Dec 1 at 7:00 PM and no 7:30, so the older 7:30s look like mistyped 7:00s. (st-charles-borromeo-bridgeport s36; 029-seed-review, 2026-12-03)
- First Friday 6:00 PM Mass and Benediction are marked '{except summer months}' with no months given. How to record the season? → Every first Friday, no season. bc5a39de p1 names no months. POLICY's season takes 'the months it gives', and September-May would be invented. The next months are correct either way, and update mode reads the summer issues. Lean kept. (sts-cyril-methodius-bridgeport s10; 029-seed-review, 2026-12-03)
- Confession '30 minutes before Mass every day', which the welcome page says ends 'approximately 7 minutes before Mass begins': what end time? → Ends 7 min before Mass. bc5a39de p4: 'available every day 30 minutes before the start of Mass (ending approximately 7 minutes before Mass begins)'. POLICY uses an end time when the bulletin gives one, and the earlier end won't send anyone too late. Lean kept. (sts-cyril-methodius-bridgeport s13; 029-seed-review, 2026-12-03)
- Does 'Confessions 30 minutes before Mass every day' cover the First Friday 6:00 PM Mass (listed under Regular Devotions, not Mass Times)? → Leave out. POLICY, Times: a general 'before Mass' line covers the regular weekly Masses, not a once-a-month Mass, unless that Mass gets its own Confession. The First Friday Mass is under Regular Devotions (bc5a39de p1) and has none. Hard because 'every day' is broad and gpt-6-luna included it. Lean kept. (sts-cyril-methodius-bridgeport s21; 029-seed-review, 2026-12-03)
- Add the one-off 9:00 AM Mass on First Friday, December 4? → Dec 4 9:00 AM. 57988a96 p4 states it as fact: 'Due to Mass on Friday at 9:00 AM the Blessed Sacrament will be reposed from 8:45 to 10:00 AM'. Nothing limits it to the school, and POLICY treats a Mass as open unless the bulletin limits it. The weekly 7:30 stays (R17). Lean kept. (our-lady-of-the-assumption-fairfield s22; 029-seed-review, 2026-12-03)
- Add the Saturday Dec 5 8:45 AM Mass (monthly Cursillo Mass)? → Dated Dec 5, 8:45 AM. 6f0eb9e2 p5 intentions: 'SAT. DEC. 5 ... 8:45am Isabel Tonacatl (living)', an ordinary parish intention with no limit. The website calendar gives the same 8:45 Saturday Mass on Nov 7 as the monthly Cursillo Mass. No bulletin names the week, so it is dated, not first-Saturday weekly (POLICY rule 2). Lean kept. (st-ann-bridgeport s28; 029-seed-review, 2026-12-03)
- Add the Immaculate Conception vigil Mass, Monday Dec 7 at 5:30 PM? The bulletin prints 'Monday, Nov. 7 (vigil)'. → Mon Dec 7 5:30 PM. 8a121ebc p2: 'The Mass on Monday, Nov. 7 (vigil) is 5:30 and Tuesday, Dec. 8 the Masses are 9 am and 12:15pm'. Monday, '(vigil)' and the Dec 8 context pin down Mon Dec 7 (Nov 7, 2026 is a Saturday), and a vigil is an evening Mass. Hard because the printed date is a typo. Lean kept. (our-lady-of-fatima-wilton s15; 029-seed-review, 2026-12-03)
- Record the Adoration Chapel (open 24 hours, 7 days) as continuous Adoration at St. Francis of Assisi church? → Yes, 24h chapel at the church. 3a0e1c26 p4: 'ADORATION CHAPEL Open 24 Hours a day and 7 days a week', listed among the parish's own devotions, with the Wednesday chaplet 'in the Adoration Chapel' and an 'Adoration Chapel Candle'. The parish has one church and no other address is given. Hard because no source says where the chapel is (POLICY leaves out an unclear location); this differs from st-charles s35, where there are two churches. Lean kept. (st-francis-of-assisi-weston s14; 029-seed-review, 2026-12-03)
- Add the website's Wednesday 12:30-3:00 PM Adoration? → Wednesdays 12:30-3:00 PM. The website's mass-times page ('Wed : 12:30 PM to 3:00 PM - Divine Mercy Chaplet 2:30 PM') fits the bulletin's 'Every Wednesday at 2:30pm in the Adoration Chapel' (3a0e1c26 p4), and its Confession times match the bulletin (R6). The stale 2021 text is on a different page (/adoration). Lean kept. (st-francis-of-assisi-weston s15; 029-seed-review, 2026-12-03)
- Add the website's Saturday 9:00-10:00 AM Adoration? → Leave out. Only the website lists it, and nothing in the bulletins backs it up. It overlaps the bulletins' Saturday 9:00 AM Mass (p1), and the Third Saturday line beside it leaves the recurrence unclear. Lean kept. (st-francis-of-assisi-weston s16; 029-seed-review, 2026-12-03)
- Add Immaculate Conception (Tue Dec 8) Masses at 12:00 PM and 7:00 PM from the website? → Leave out. None of the three bulletins mentions Dec 8 or holy-day times. Only the website's undated 'Upcoming Holy Days' widget gives 7:30 AM/12:00 PM/7:00 PM. Hard because, unlike st-joseph-shelton s18, the website does name Dec 8, and its 7:30 AM fits 2026's Tuesday. But with no bulletin support and the widget's year unknown, I followed the lean. The owner may include it if the site is known to be current. (st-francis-of-assisi-weston s17; 029-seed-review, 2026-12-03)
- Record the Christmas Eve 4:00 PM 'Christmas Pageant followed by Mass' as a 4:00 PM Mass? → Dec 24 4:00 PM Mass. 573df7d4 p7 lists '4:00pm Christmas Pageant followed by Mass' under Christmas Eve Masses. 4:00 is when to arrive, and the note says the pageant comes first. This matches our-lady-of-fatima-wilton s16 (4:00 Christmas Eve pageant Mass). Lean kept. (st-thomas-aquinas-fairfield s26; 029-seed-review, 2026-12-03)
- Add the Latino community's Spanish Mass on Saturday, December 5 at 7:00 PM at St. Thomas Aquinas? → Dec 5 7:00 PM Spanish Mass. 573df7d4 p9 flyer: 'La Comunidad Latina de Saint Thomas Aquinas te invita a nuestra misa ... Sábado 5 Diciembre 7:00PM Fairfield ... ¡Invita a tus familiares y amigos!' It is open to all and is the parish's own community; the parish's only church is in Fairfield. Lean kept. (st-thomas-aquinas-fairfield s27; 029-seed-review, 2026-12-03)
- Record the Advent Tuesday Adoration and Confession as 6-9 PM on Dec 1, 15 and 22? → Dated 6-9 PM on Dec 1, 15, 22. a5cf0bc1 p4 Advent 2026: 'ADORATION TUE, DEC 1, 15, 22: 6-9pm' and 'CONFESSION TUE, DEC 1, 15, 22: 6-9pm'; the p2 intentions give the same for Dec 1. R40: dated exceptions sit beside the standing 6-8 PM slot. Lean kept. (st-catherine-of-siena-trumbull s17; 029-seed-review, 2026-12-03)
- First Friday Adoration: which time? → First Fridays 12-3 PM (website update). a5cf0bc1 p2/p4 give Dec 4 10am-3pm. The website, read later, says '**SCHEDULE UPDATE** Next Adoration: December 4, 12pm-3pm'. 12-3 PM falls inside both readings, so nobody arrives to find no Adoration. Hard because it is unclear whether the update is permanent (C8). Lean kept. (st-catherine-of-siena-trumbull s25; 029-seed-review, 2026-12-03)
- Record the website's 'No Adoration on Jan 1' (First Friday) as a cancellation? → Cancel Jan 1, 2027 12-3 PM. The parish website states 'No Adoration on Jan 1' (R6, a stated cancellation, in scope per R16). Its 12-3 PM time matches the s25 answer. Lean kept. (st-catherine-of-siena-trumbull s26; 029-seed-review, 2026-12-03)
- Record the Christmas Eve 4 PM Mass in the Family Center at St. Catherine's? → Include (Family Center). a5cf0bc1 p5 'Christmas Eve THU, DEC 24 4pm (Family Center)', and the website gives the same. The Family Center is the parish's own building. POLICY puts an event in a room of a listed church at that church, with a note. Hard because no source gives its address. Lean kept. (st-catherine-of-siena-trumbull s29; 029-seed-review, 2026-12-03)
- Add the Lay Missionaries of Charity's third-Monday 7 PM Holy Hour in the church? → Third Mondays 7 PM. 5bb24964 p4 (all three issues): 'Holy Hour Third Monday of month 7:00PM. Church.' It is in the church, nothing limits it to members, and the directory lists other groups' public events the same way (cf. C7). Lean kept. (st-rose-of-lima-newtown s23; 029-seed-review, 2026-12-03)
- Sunday Confession: 20 minutes before each Mass (bulletin) or the website's earlier start times? → Bulletin: 20 min before each Mass. All three issues' p1 Penance box (4563ee53, 2540f898, 37a3a28d) says 'Sunday | 20 minutes before all Masses'. The website's 30-minutes-before schedule is a single page against the newest, repeated bulletin, and R10 times the bulletin's wording. Lean kept. (st-theresa-trumbull s28; 029-seed-review, 2026-12-03)
- Add a weekly Friday 9:30 AM Mass, shown only in the Masses for the Week lists? → Fridays 9:30 AM. Masses for the Week lists 'Friday Dec. 4 8:00 a.m. / 9:30 a.m. For the Parish' (5719a485 p2), and the Nov 20 list gives the same, with no special marking. Under R35 two weeks of matching times make it weekly. The p1 box gives the 8:00 daily Mass and does not rule out a second Friday Mass, and nothing limits the 9:30 to the school. Hard because it may be a school-year Mass and gpt-6-luna left it out. Lean kept. (st-gregory-the-great-danbury s10; 053-seed-review, 2026-12-03)
- Add the Immaculate Conception Masses (Mon Dec 7 4:00 PM vigil; Tue Dec 8 9:00 AM, 4:15 PM, 7:30 PM) from the website calendar? → Include. The newest bulletin itself announces the Mass (d5f3ee52 p5 'Please join us on Tuesday, December 8, for the Holy Mass for the Feast of the Immaculate Conception'), and the parish's current December 2026 calendar gives the times (R6). This differs from weston s17, where the year was unknown and no bulletin mentioned the day. Lean kept. (st-joseph-danbury s20; 053-seed-review, 2026-12-03)
- Record the Thanksgiving Thu Nov 26 9:00 AM Mass at St. Peter Church? → Nov 26 9:00 AM at St. Peter. 79513ede p5: 'Thanksgiving. Mass at 9:00 a.m. only.' It names no church, but every weekday Mass is at St. Peter (p1), and gpt-6-luna placed it there too. Hard because of R32: the church is inferred. The date is after as_of (Nov 24). Lean kept. (st-peter-danbury s28; 053-seed-review, 2026-12-03)
- Record the Immaculate Conception Masses (Mon Dec 7 vigil, Tue Dec 8) from the parish website's dated event? → Include the website times. 3e387d00 p5 names the holy day and says 'see schedule'. The parish's event page dated 'Tuesday, December 8, 2026' gives the schedule, and its 7:30 and 12:10 Masses match the weekly slots (R6). The bulletin points to this schedule, unlike weston s17. Lean kept. (st-peter-danbury s29; 053-seed-review, 2026-12-03)
- Add the Deceased Children's Mass, Sat Dec 19 9:00 AM, at St. Edward? → Dec 19 9:00 AM at St. Edward. b40a104f p6: 'Deceased Children's Mass and Reception Saturday, December 19, 2026 9:00 AM Mass Followed by a Breakfast Brunch Reception in the Hall'. The hall is St. Edward's (21 Brush Hill Road), and Holy Trinity Chapel has only Sunday 10 AM. It is a parish-wide Mass for many families, with no limit stated. Hard because no church is printed (R32). Lean kept. (st-edward-the-confessor-new-fairfield s27; 053-seed-review, 2026-12-03)
- Record the standing 'Christmas Mass Schedule' box as this year's Christmas Masses (Thu Dec 24 4:00, 6:00, 7:30, 9:30 PM; Fri Dec 25 8:00, 9:30, 11:30 AM)? → Include. The Advent issue 6c3eabfb p1 prints 'Christmas Eve: 4:00, 6:00, 7:30, 9:30 p.m. Christmas Day: 8:00, 9:30, 11:30 a.m.', and Christmas fixes the dates. The website gives the same times and adds a 9:00pm concert, which suggests a current listing. The Easter box beside it is a template, but Easter's date moves and Christmas's does not. Hard because no issue names 2026. Lean kept. (st-elizabeth-seton-ridgefield s22; 053-seed-review, 2026-12-03)
- Add the Immaculate Conception (Tue Dec 8) 7:00 PM Mass from the website's Holy Days times? → Dec 8 7:00 PM. The homepage gives a standing 'Holy Days of Obligation 7:45am & 7:00pm' in a Mass Times block that matches the bulletin, and its December 2026 calendar names Dec 8 the Feast of the Immaculate Conception. That is st-mark-stratford s37's pattern (a standing holy-day line plus a current source naming the day), here on the website (R6). Hard because no bulletin mentions it. Lean kept. (st-joseph-brookfield s19; 053-seed-review, 2026-12-03)
- Add the Adoration Chapel, open daily 5:00 AM-9:00 PM, at St. Joseph church? → Daily 5:00 AM-9:00 PM. 1ab575e5 p6 (Nov 22): 'Adoration Chapel: Year 2 Stats to Date ... The Adoration Chapel is open daily from 5:00 a.m. to 9:00 p.m.', a standing chapel in its second year (R38, no exposition claimed). The parish has one church and gives no other address, so it is placed there as in st-francis-of-assisi-weston s14. Hard because it is printed in only one issue and its location is not stated. Keep s18, the Tue 7-8 PM Holy Hour with Confession, as its own slot. Lean kept. (st-joseph-brookfield s20; 053-seed-review, 2026-12-03)
- Is the 'Hall' / 'School Hall' where St. Mary holds Masses part of the church (55 Catoonah St)? → Include at St. Mary, in the School Hall. Every issue's p1 Mass Schedule (fd3c7cb8 p1 'SUNDAY ... 10:30 AM (HALL)') lists it among the parish's own Masses. St. Mary School at 183 High Ridge Ave is on the same parish campus as the church at the Catoonah/High Ridge corner, so this is the church grounds, not a drive elsewhere. Hard because the addresses differ (POLICY, Churches). Lean kept. (st-mary-ridgefield s25; 053-seed-review, 2026-12-03)
- First Friday morning Adoration: end at 11:00 AM or 11:15 AM? → First Fridays 9:00-11:00 AM. 3e6d1d90 p2 says '9:00AM to 11:15AM' and p3 says 'from 9-11 AM'; the website says 9-11:30. 9-11 falls inside every reading, so nobody arrives to find no Adoration (as in st-catherine-of-siena-trumbull s25). Lean kept. (st-mary-norwalk s31; 053-seed-review, 2026-12-03)
- Record the Dec 17 Southern Connecticut Young Adult Traditional Latin Mass (7:00 PM, 'Ages 21-35') and its Confession from 6:30 PM? → Include both. 3e6d1d90 p5 advertises a High Mass in the parish church at 7:00pm with 'Confession ... beginning at 6:30pm'. 'Ages 21-35' names the young adults the event and the social afterwards are for, and nothing bars others from the Mass (cf. C7). This differs from st-john-the-evangelist-stamford s32, where the Adoration is only the opening of a group meeting. Lean kept. (st-mary-norwalk s38; 053-seed-review, 2026-12-03)
- Add First Friday Adoration 8 AM-1 PM in the Chapel at St. Philip (and its moved date, Fri Dec 11)? → First Fridays 8 AM-1 PM, in the Chapel. 6772f920 p3 confirms the devotion exists ('First Friday Adoration moved to December 11'). The website gives 'Every First Friday of the month from 8:00 am to 1:00 pm in the Chapel' and 'Friday, December 11 from 8am-1pm', and its Mass and Confession times match all three bulletins (R6). The parish has one church, so the chapel is placed there as in st-francis-of-assisi-weston s14. Lean kept. (st-philip-norwalk s14; 053-seed-review, 2026-12-03)
- Add Christmas Day (Fri Dec 25) Masses at 7:30 AM and 9:00 AM from the parish's Christmas ministry schedule? → Include. The parish's own Christmas-Mass-Schedule-2026 PDF (uploaded 2026/11) gives 'CHRISTMAS DAY DECEMBER 25, 2026 ... 7:30 AM ... 9:00 AM ... 11:30 AM', and its 11:30 matches the bulletin (R6). Dated this year, unlike weston s17. Lean kept. (st-thomas-the-apostle-norwalk s20; 053-seed-review, 2026-12-03)
- Add Immaculate Conception (Tue Dec 8) Masses at 12:10 PM and 6:00 PM from the website? → Include. The parish's Immaculate-Conception-Mass-Schedule-2026 PDF says 'TUESDAY DECEMBER 8TH 7:00 AM ... 12:10 PM ... 6:00 PM', matching the homepage's standing 'Holy Days of Obligation at 7 am, 12:10 pm & 6 pm'. The 7:00 AM is the weekly Tuesday Mass. Lean kept. (st-thomas-the-apostle-norwalk s22; 053-seed-review, 2026-12-03)
- Add New Year's Day (Fri Jan 1, 2027) Masses at 9:00 AM and 11:00 AM from the website? → Include. NewYearsDayMassSchedule2026rev.pdf (uploaded 2026/11) gives 'JANUARY 1, 2027 9:00 AM ... 11:00 AM', and the parish's December 2026 schedule refers to it. A specific dated schedule beats the generic holy-day line (R40). Hard because it prints 'WEDNESDAY' (Jan 1, 2025 was a Wednesday, so this may be a reused template); the year and the 'rev' upload carry it. Lean kept. (st-thomas-the-apostle-norwalk s24; 053-seed-review, 2026-12-03)
- Christmas Day's third Mass (Fri Dec 25): 11:00 AM or 12:00 PM? → 11:00 AM. 9e24e899 p3, the box devoted to Christmas Masses, says 'Christmas Day: 7:30, 9:00 & 11:00 am', while p2 has the impossible '12:00 am'. 11:00 fits the 'am' and the Sunday 11:00 pattern, and gpt-6-luna read 11:00. Lean kept. (our-lady-star-of-the-sea-stamford s17; 053-seed-review, 2026-12-03)
- Add the Young Adult Group's Adoration, Mon Dec 14 at 7:30 PM in the church? → Leave out. afb64721 p4: the group's 'monthly meeting ... will begin in the church with Adoration ... All young adults (ages of 21-35) are welcome'. The Adoration only opens a group meeting and has no time of its own (POLICY, Final source checks). Lean kept. (st-john-the-evangelist-stamford s32; 053-seed-review, 2026-12-03)
- Wednesday evening Spanish Mass at St. Benedict/OLOM: 7:00 PM (schedule box, website) or 7:30 PM (intentions of all three issues)? → Wed 7:00 PM. The p1 box of all three issues (09be2d4b p1 'Monday -Friday 7:00 PM (Spanish)') and the website say 7:00, but every issue's intentions put Wednesday at 7:30pm (09be2d4b p3 'Wednesday December 02, 2026 ... 7:30pm'). Hard because the 7:30 repeats three weeks running and may be real. 7:00 is the stated schedule and the safer error: an early arrival still attends. Lean kept. (st-mary-stamford s17; 053-seed-review, 2026-12-03)
- Add the website's Adoration times at St. Mary Church (Sundays after the 12 PM Mass to 4:30 PM; First Friday after the 9 AM Mass to 10:30 AM and 8 PM to 6:45 AM Saturday)? No bulletin mentions them. → Leave out. Against the lean. As in st-francis-of-assisi-weston s16, only the website lists these, and nothing in three bulletins backs them up. The newest issue's own First Friday flyer (09be2d4b p6) gives the 7 PM Mass and Rosary with no Adoration. The mass-times page still carries a 'Lent 2026' banner (R6 staleness), and the parish has just opened a perpetual chapel at St. Benedict/OLOM, so these hours may be replaced. Weston s15, which the lean cites, had a bulletin line backing the website. (st-mary-stamford s33; 053-seed-review, 2026-12-03)
- Friday Adoration 7:30 AM-5:15 PM in the Chapel: every Friday, or September-June only? → Every Friday, no season. Both 8c717cfc p1 and p3 give 'Fridays 7:30 AM-5:15 PM in the Chapel' with no months, and so does the website's current schedule block (the one with the Advent 2026 confessions). '(September - June)' appears only in a second, hidden block on the page, next to a stale Thursday 4:00-5:15 block. That is the sts-cyril-methodius s10 reasoning: the months ahead are right either way, and update mode reads the summer issues. Hard because one parish page does give months. Lean kept. (st-aloysius-new-canaan s19; 062-seed-review, 2026-12-03)
- Add the Tue Dec 15 7 PM 'Holy Hour for Teens with Confessions'? → Dec 15 7:00 PM. Against the lean. The homepage (starcc.com, read 2026-12-03) lists 'Tuesday, December 15th — 7pm Holy Hour for Teens with Confessions' under THE SACRAMENT OF RECONCILIATION (CONFESSION), among the parish's public Advent confession times. It is a service in its own right, not the opening of a group meeting, so st-john-the-evangelist-stamford s32 does not fit. 'For Teens' names who it is meant for but bars no one (POLICY: closed only if limited; cf. st-mary-norwalk s38). Hard because it is aimed at minors and gives no end time. (st-aloysius-new-canaan s25; 062-seed-review, 2026-12-03)
- Add the Sat Dec 19 7-8 PM 'Holy Hour for Young Adults with Confessions'? → Dec 19 7-8 PM. Against the lean, for the same reason as s25. The homepage's Reconciliation list gives 'Saturday, December 19th ... 7pm – 8pm Holy Hour for Young Adults with Confessions' among the public confession times. Like the young-adult Mass in st-mary-norwalk s38, it names its audience without barring others. (st-aloysius-new-canaan s27; 062-seed-review, 2026-12-03)
- Add a Thursday 6:30 PM Mass at St. Gabriel (Notre Dame du Perpetuel Secours 'Mass & Exposition, Thursdays 6:30-8:30 PM')? → Thursdays 6:30 PM Mass. All three issues' p1 (e4c9f88d, 207530f3, 9e9ed033) give 'Mass & Exposition of the Blessed Sacrament Thursdays from 6:30 p.m. - 8:30 p.m.' at St. Gabriel. The Mass is named first, so 6:30 is its start. The Exposition stays excluded (s20, POLICY Final source checks). Lean kept. (st-cecilia-st-gabriel-stamford s19; 062-seed-review, 2026-12-03)
- Add Advent Sunday Confession at 9:30 AM (before the 10 AM Mass) on the remaining Advent Sundays, Nov 29, Dec 6, 13 and 20? → Dated Advent Sundays. 58ceb033 p3: 'During Advent Confessions are available at 9:30am on Sundays prior to the 10am Mass', and the website agrees ('during Lent and Advent'). Advent 2026's Sundays are exactly Nov 29 and Dec 6, 13 and 20, all on or after as_of. Hard because the dates come from the season, not from print. Lean kept. (st-leo-stamford s26; 062-seed-review, 2026-12-03)
- Add First Friday Adoration and Benediction, 9:00-10:15 AM after the 8:30 AM Mass, from the website? → First Fridays 9:00-10:15 AM. The website's dated event 'First Friday Adoration ... 12/04/2026 9:00 am - 10:15 am' matches its devotions page ('exposition and Benediction every First Friday, following the 8:30 am mass'), and its Mass times match both bulletins (R6). Neither bulletin's week holds a first Friday, so their silence is no conflict (R11). This differs from st-mary-stamford s33, where the bulletin's own First Friday flyer omitted Adoration. Lean kept. (st-leo-stamford s30; 062-seed-review, 2026-12-03)
- Where is the weekday 5:15 PM Mass 'CHAPEL' (website: 'St. Agnes Chapel')? → At St. Catherine, St. Agnes Chapel. The c73112d0 p1 box labels Masses 'STC' or 'STA' (the Italian Mass is 'STA'), but this one 'CHAPEL', a third place. The website contrasts 'St. Agnes Chapel' with 'Main Church', and its devotions page says 'following the 5:15 pm daily Mass in the chapel' beside 'in the main church', which reads as one campus. Hard because of R32: the chapel's name could also mean the Stanwich Road church (see the advisory flag). Lean kept. (st-catherine-of-siena-st-agnes-riverside-ct s14; 062-seed-review, 2026-12-03)
- Record the stated 'NO MASS' at the 5:15 PM chapel Mass on Thu Nov 26 and Fri Nov 27? → Cancel at St. Catherine. c73112d0 p2 intentions: Thursday Nov 26 and Friday Nov 27 '5:15PM ... NO MASS', a stated cancellation on or after as_of (R16, R17). Its church follows the s14 answer. Lean kept. (st-catherine-of-siena-st-agnes-riverside-ct s19; 062-seed-review, 2026-12-03)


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
