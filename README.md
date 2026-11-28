# Astoria home map

Interactive map of rental and for-sale listings in Astoria, Queens, for Josh's home search.
Live page: https://jpp1187-dotcom.github.io/astoria-home-map/

## How it's built
- `build/data.py` holds every listing row (rentals and sales) and turns them into `build/data.json`.
- `build/geo.txt` holds map coordinates for each address (`address|lat|lon|H/S`).
- `build/layers.py` holds the street, shoreline and park outlines.
- `build/template.html` is the page; `python3 build/build.py` writes `index.html`.

## Updating
1. Edit the listing rows in `build/data.py` (add new listings, change prices, mark removed ones "Off market" or delete them).
2. Add coordinates for any new address to `build/geo.txt`.
3. Run `python3 build/build.py`, commit, and push to `main`. GitHub Pages republishes in about a minute.

## Search rules
Must-haves: dishwasher, in-unit washer/dryer, central air/heat or mini-splits (no window units), within about 0.25 mi of an N/W or M/R stop (0.25–0.45 mi is "Borderline walk").
Include buildings with and without gyms; record "Gym in building" Yes/No for every listing (the map has a gym filter). Preferences: small landlords, 2BR/1BA+, parking with price noted.
Areas: Astoria (rentals + sales); Midtown East, Greenpoint, Upper East Side, Sunnyside and Jackson Heights (rentals; tabs on the map, `ar` field "mid"/"gp"/"ues"/"sun"/"jh", rows in build/areas.py, coordinates in build/geo2.txt, streets in build/layers2.py and build/layers3.py). Price ceiling used for the new areas: about $7,000/mo.
Bloomfield baseline for comparison: $2,590/mo ($2,500 rent + $90 parking).
