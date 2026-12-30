# Changelog

All notable changes to the YesNeat open-data repository are recorded here.
Dates are UTC; `last_verified` in the datasets uses YYYY-MM-DD.

## v1.12.0 — 2026-12-30

- Mirrored 23 material comparison guides (sheets, pillows, towels, mats, liners, baskets, heaters, fans, caddies, brushes, stoves, rug sets, organizers) plus the small-apartment guide.
- Price rows (Budget / Typical price) are removed on mirror copies; 97 guides mirrored, 98 URLs in sitemap.xml.

## v1.11.0 — 2026-12-30

- Mirrored all 21 room setup guides (living room, kitchen and dining, bedroom, bathroom, home office, kids and nursery, outdoor), each carrying its own measurements table.
- 73 guides mirrored, 74 URLs in sitemap.xml; the index list and ItemList are generated from the files themselves.

## v1.10.0 — 2026-12-30

- Added four more: twin vs twin XL, queen mattress up the stairs, bathroom rug sizes, and the rug size for an 8-seat dining table.
- 52 guides mirrored, 53 URLs in sitemap.xml.

## v1.9.0 — 2026-12-30

- Added five more: air mattress sizes, crib sheet sizes, fireplace TV stand sizing, wingback chair slipcover sizing, and cabinet depth for a countertop microwave.
- 48 guides mirrored, 49 URLs in sitemap.xml.

## v1.8.0 — 2026-12-30

- Added six more guides: queen comforter size, shower curtain liner sizes, window fan CFM by room, vanity mirror size and height, dining chair clearance behind a table, and space heater wattage.
- Index ItemList and sitemap.xml now cover 43 guides (44 URLs).

## v1.7.0 — 2026-12-30

- Added three editorial size guides (source type: `editorial_guide`): mattress size chart for Twin, Twin XL, Full, Queen, King and California King with frame and bedding fit; air purifier sizing by room square footage and ceiling height; ceiling fan size by room, including blade span, downrod drop and clearance.
- Rebuilt the index `ItemList` to 37 guides; `sitemap.xml` now lists 38 URLs.

## v1.6.0 — 2026-12-30

- Added `sitemap.xml` (35 URLs) and `robots.txt` (explicit allow for GPTBot, PerplexityBot, Google-Extended and ClaudeBot, with the sitemap reference), plus JSON-LD on every page: `WebSite` + `CollectionPage` with a 34-item `ItemList` on the index, `WebPage` + `BreadcrumbList` on each guide.
- Added four editorial size guides (source type: `editorial_guide`): light bulb base and shape sizes (E26/E12/GU10/G24 and A19/A15/T8), trash can and bag sizes, water filter pitcher and faucet fit, and wine glass and stemware capacity.
- Updated the index page guide list to 34 guides.

## v1.5.0 — 2026-12-22

- Added three editorial size guides (source type: `editorial_guide`): decorative pillow insert and cover pairing for square, lumbar, body and pouf pillows; mattress protector versus six-sided zippered encasement and depth fit; and rug pad sizing by floor and rug, including hard-floor, carpet and grip-tape cases.
- Updated the index page and README guide list to include the three new guides.
- The `category-coverage.csv` dataset is unchanged at 824 rows, verified 2026-12-21.

## v1.4.0 — 2026-12-21

- Added three editorial size guides (source type: `editorial_guide`): bed skirt drop length and deck size, picture frame and mat opening for art or prints, and patio furniture cover measurement.
- Updated the index page and README guide list to include the three new guides.
- The `category-coverage.csv` dataset is unchanged at 824 rows, verified 2026-12-21.

## v1.3.0 — 2026-12-21

- Added six editorial size guides (source type: `editorial_guide`): blanket and throw sizing by bed, mattress pad and topper fit, living room tables/ottomans/benches proportions, bath towel and mat sizes, fan choice by room and mount, and futon/sofa-bed/daybed dimensions.
- Updated the index page and README guide list to include the six new guides.
- The `category-coverage.csv` dataset is unchanged at 824 rows, verified 2026-12-21.

## v1.2.0 — 2026-12-21

- Added seven editorial size guides (source type: `editorial_guide`): tablecloth and runner sizing, mirror sizing over furniture and vanity, cookware and bakeware capacity, slipcover fit, light fixture height by room, storage bins and boxes by size, and crib/toddler/kids bedding sizes.
- Updated the index page and README guide list to include the seven new guides.
- The `category-coverage.csv` dataset is unchanged at 824 rows, verified 2026-12-21.

## v1.1.0 — 2026-12-21

- Added five editorial size guides (source type: `editorial_guide`): bed/mattress/sheet fit, bedroom furniture proportions, pillow sizes by bed, home office desk and chair fit, and patio furniture set sizes.
- Updated the index page and README guide list to include the five new guides.
- The `category-coverage.csv` dataset is unchanged at 824 rows, verified 2026-12-21.

## v1.0.0 — 2026-12-21

- Added `data/category-coverage.csv`: 824 storefront collections with `product_count` membership counts, catalog export, verified against the live YesNeat catalog.
- Added README dataset index, column/field spec, citation file (`CITATION.cff`) and attribution statement.
- Kept the existing editorial size guides (HTML) unchanged.
- Linked the repository to the storefront open-data hub: https://yesneat.com/pages/open-data

### Notes

- `product_count` is per-collection membership; collections overlap and are not a unique SKU total.
- No public-standard (`public_standard`) rows are included in this release; future guides that rely on an outside industry standard will carry the standard reference in `source_ref` / `source_url`.
