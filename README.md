# Wall of Archives

[![Wall of Archives: a world map of the archives in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-archives/)

**The world's archives on one wall and one map, with the festivals, exhibitions, open days and volunteer projects where anyone can meet them.**

It is a sister of **[Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/)**, **[Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/)** and **[Wall of Libraries](https://servantsofknowledge.github.io/wall-of-libraries/)**, and is built the same way: one static site, no account, no ads, works offline after the first visit.

## What you can do with it

| You want to… | Where to go |
|---|---|
| Browse archives by region, as a wall of boxes | **Wall** |
| Filter by kind: film, national, community and memory, sound, science, art, libraries, digital | The chips under the tabs |
| See every archive on a world map, zoom into a city, see what's in view | **Map** |
| Find what's on this month and next: festivals, exhibitions, global archive days | **Events** |
| Find ways to take part any time: transcribe, tag, write a diary, visit a reading room | **Events → Any time** |
| Open an archive: what it holds, how to meet it, its site | Tap a box or a dot |

Links are shareable: `#map`, `#events`, and `#a-bologna` opens one archive.

## Two layers

- **The wall** (`data/archives.json`, built by `tools/archives.py`): a hand-checked list of 95 archives in 37 countries, including the digital archives at ODAC 2026 (Servants of Knowledge, Granthappura, Noolaham, Roja Muthiah Research Library, NEIIPA and others), from the National Archives of India, NFAI, Film Heritage Foundation and the HOSCI Archives at NCBS to Cineteca di Bologna, Arolsen Archives, the Library of Congress, Cinemateca Brasileira, District Six Museum and Ngā Taonga. Each has a short description and its events. Event months are the usual month; a date is shown only where it was checked against the organiser's page.
- **The world map** (`data/world-archives.json`, built by `tools/world_archives.py`): every item on Wikidata that is an archive (Q166118 or any subclass) and has coordinates, refreshed weekly by `.github/workflows/world-archives.yml`. It ships empty: run the workflow once to fill it.

## Run it

Any static server: `python3 -m http.server` in this folder, then open http://localhost:8000. To publish, turn on GitHub Pages from the root of the main branch.

## Add an archive or an event

Add a row to `A` (or an event to `DAYS`) in `tools/archives.py`, run `python3 tools/archives.py`, and open a pull request. Archives added on Wikidata reach the map at the next weekly refresh.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).
