---
name: Roman Catholic Diocese of San José in California
state: CA
website: https://www.dsj.org
status: promoted
gcatholic: zjos2
promoted: 2026-12-19
---

Santa Clara County, California: San Jose, and the towns around it from Palo Alto and Mountain
View to Gilroy. **Only eight parishes are mapped so far** (2026-12-19): Sunnyvale's three and the
nearest in Santa Clara, Cupertino and Mountain View. They were mapped by hand, outside the
factory, because the owner wanted that area first. Everything else in the rosters is unresearched,
not ruled out, so `coverage` is low on purpose. Whoever maps the rest should extend this folder
(`diocese init` refuses one that exists), keep these records, and leave their roster entries out
of the batches or check them again.

**How it is organised.** The diocese's fact sheet gives 49 parishes, 3 missions and 1 pastoral
center (https://www.dsj.org/wp-content/uploads/Diocese-of-San-Jose-in-California-—-Fact-Sheet.pdf,
quoted from a search result on 2026-12-19, not read itself); its finder lists 57 places. It has
deaneries, which say nothing about shared bulletins. Each of the eight parishes publishes its own
bulletin and names no partner in it. No family or cluster list was looked for.

## Sources

- **Parish directory (`rosters/directory.json`, 57 entries):** https://www.dsj.org/find-parish,
  scraped 2026-12-19 from the list in the page: name, address, city, ZIP, phone and website, no
  coordinates. Its addresses matched the bulletins for all eight parishes. Some websites are old:
  St. Martin, Sunnyvale's is given as smswww.dsj.org, and the live site is www.smsdsj.org.
- **GCatholic (`rosters/gcatholic.json`, key `zjos2`, 68 entries):** Plus Codes per building. It
  gives St. Cyprian's office as its address, lists Our Lady of Peace twice (parish and shrine),
  has dead websites (stjoscup.org, resparish.org), and includes Eastern Catholic churches, a
  monastery and a former church that is now SSPX (Our Mother of Perpetual Help, Santa Clara).
- **Clusters / families of parishes:** not looked for.
- **Mass times:** the directory page has a search form by day and time; not used.
- **Closed parishes and where their records went:** not looked for.
- **Pastoral plan:** the site has a "Pastoral Planning" page (https://www.dsj.org/about-us/pastoral-planning/);
  not read.

### Bulletin publishers here

From the eight parishes mapped on 2026-12-19:

- **eCatholic** (St. Cyprian, St. Lawrence the Martyr, St. Joseph of Cupertino): the sites opened
  without a bot check, and `issues.py ecatholic` reads the issues. The coming Sunday's issue may
  not be up by Saturday.
- **ParishesOnline / LPi** (Our Lady of Peace, St. Justin, and St. Joseph, Mountain View): a
  parish's own eCatholic archive can be dead while LPi is current (St. Justin's stops in November
  2025). A ParishesOnline organization can also be empty (St. Martin's).
- **Solutio** (St. Joseph, Mountain View): answers `probe url` with 403 and opens in `visit.py`;
  its bulletin page links the LPi PDFs, which `page-pdfs` reads.
- **Wix** (St. Martin, Church of the Resurrection): hash-named PDFs. `page-pdfs` dates them by the
  cover image's `alt`; a viewer in an iframe needs the `framed-pdfs` recipe.
- **Image-only issues:** St. Lawrence the Martyr and Our Lady of Peace. Read them with `render.py`.

## Rules settled for this diocese

None yet.

## Log

- **2026-12-19:** folder created; both rosters fetched; eight parishes and eight churches mapped
  by hand from their 13 and 20 December 2026 bulletins, each checked with `fetch:check`. Coverage:
  directory 8 of 57, GCatholic 9 of 68 (Our Lady of Peace is two entries).
