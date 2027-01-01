# yesneat-size-guides

**YesNeat** is a US-based online home-goods retailer (storefront: https://yesneat.com). This public repository holds YesNeat's machine-readable catalog coverage data and editorial size guides: the categories it carries, the items listed in each collection, and reference sizes for common home goods. Every figure traces back to its source collection or buying guide; no third-party ratings, laboratory tests, or other parties' data are published here.

## Open-data hub

The authoritative dataset catalog, field definitions, citation string and version history live on the storefront:

- Open Data hub: https://yesneat.com/pages/open-data
- Live agent index: https://yesneat.com/agents.md and https://yesneat.com/llms.txt

## Storefront buying guides

Answer-first category purchase guides on the storefront, each grounded in the live catalogue:

- [Affordable Washable Runner Rugs for Hallways: Size, Backing and Care](https://yesneat.com/blogs/news/affordable-washable-runner-rugs-for-hallways)
- [Best Queen Bedding Sets Under $50: What the Price Actually Buys](https://yesneat.com/blogs/news/best-queen-bedding-sets-under-50)
- [Fabric Storage Bins With Lids for Closet Shelves: Sizing, Lids and Materials](https://yesneat.com/blogs/news/fabric-storage-bins-with-lids-for-closet-shelves)

- [Washable Bathroom Runner Rugs: Length, Absorbency and Non-Slip Backing](https://yesneat.com/blogs/news/washable-bathroom-runner-rugs-length-absorbency)
- [Queen Sheet and Mattress Protector Sets Under $50: Pocket Depth and Fit](https://yesneat.com/blogs/news/queen-sheet-and-protector-sets-under-50)
- [Fabric vs Plastic Storage Bins With Lids for Closet Shelves: Sizing and Stackability](https://yesneat.com/blogs/news/fabric-vs-plastic-storage-bins-with-lids-closet-shelves)

Full guide index: https://yesneat.com/pages/all-articles

## Datasets

| Dataset | File | Answers | Rows | Source type | Last verified |
| --- | --- | --- | ---: | --- | --- |
| category-coverage | [`data/category-coverage.csv`](data/category-coverage.csv) | Which categories YesNeat carries, and how many items are listed in each collection. | 824 | Catalog export (storefront collections) | 2026-12-21 |

### Columns

| Column | Meaning |
| --- | --- |
| `id` | Stable row identifier (`yn-cat-####`). |
| `handle` | Collection handle; the storefront URL is built from it. |
| `title` | Collection title as shown in the storefront. |
| `product_count` | Items listed in that collection. Collections overlap, so this is a per-collection membership count, **not** a unique SKU total. |
| `source_type` | `catalog_export` (exported from the live storefront), `editorial_guide` (YesNeat's own buying guidance), or `public_standard` (an outside industry standard; none in this release). |
| `source_ref` | Where the figure was sourced. |
| `source_url` | Link back to the source collection or guide. |
| `last_verified` | Date the row was last checked against the live catalog (YYYY-MM-DD). |

## Editorial size guides

Static, answer-first size references published by YesNeat (source type: `editorial_guide`):

- [Rug sizes, room by room](rug-sizes.html)
- [Dining table size and chair clearance](dining-table-clearance.html)
- [Sofa and doorway clearance](sofa-door-clearance.html)
- [Closet and cabinet depth](storage-depth.html)
- [Bathroom wall heights](bathroom-wall-heights.html)
- [Curtain panel sizes](curtain-panel-sizes.html)
- [Bed, mattress and sheet fit](bed-mattress-sheet-fit.html)
- [Bedroom furniture proportions](bedroom-furniture-proportions.html)
- [Pillow sizes by bed](pillow-sizes.html)
- [Home office desk and chair fit](home-office-desk-chair.html)
- [Patio furniture set sizes](patio-furniture-sizes.html)
- [Tablecloth and runner sizes](table-linen-sizes.html)
- [Mirror size over furniture and vanity](mirror-sizes.html)
- [Pot, pan and bakeware sizes](cookware-bakeware-sizes.html)
- [Slipcover fit by seating piece](slipcover-fit.html)
- [Light fixture height by room](light-fixture-height.html)
- [Storage bins and boxes by size](storage-bin-capacity.html)
- [Crib, toddler and kids bedding sizes](kids-nursery-bedding.html)
- [Blanket and throw sizes by bed](blanket-throw-sizes.html)
- [Mattress pad and topper fit](mattress-pad-topper-fit.html)
- [Living room tables, ottomans and benches](living-room-tables-ottomans.html)
- [Bath towel, hand towel and mat sizes](bath-towel-mat-sizes.html)
- [Choosing a fan by room and mount](fan-size-by-room.html)
- [Futon, sofa bed and daybed dimensions](futon-sofa-bed-daybed.html)
- [Bed skirt drop length and deck size](bed-skirt-drop-length.html)
- [Picture frame size and mat opening](picture-frame-mat-opening.html)
- [Patio furniture cover fit](patio-furniture-cover-fit.html)
- [Decorative pillow insert and cover sizing](decorative-pillow-insert-cover.html)
- [Mattress protector vs encasement fit](mattress-protector-encasement-fit.html)
- [Rug pad sizing by floor and rug](rug-pad-size-by-floor.html)
- [Light bulb base and shape sizes](light-bulb-base-and-shape-sizes.html)
- [Trash can and bag sizes](trash-can-and-bag-sizes.html)
- [Water filter pitcher and faucet fit](water-filter-pitcher-and-faucet-sizes.html)
- [Wine glass and stemware capacity](wine-glass-and-stemware-capacity.html)
- [Mattress size chart](mattress-sizes-chart.html)
- [Air purifier room size](air-purifier-room-size.html)
- [Ceiling fan size by room](ceiling-fan-size-by-room.html)
- [Queen comforter size](queen-comforter-size.html)
- [Shower curtain liner sizes](shower-curtain-liner-sizes.html)
- [Window fan CFM by room](window-fan-cfm-room-size.html)
- [Vanity mirror size and height](vanity-mirror-size-and-height.html)
- [Dining chair clearance](dining-chair-clearance-behind-table.html)
- [Space heater wattage](space-heater-wattage-1500w.html)
- [Air mattress sizes](air-mattress-sizes-twin-full-queen.html)
- [Crib sheet sizes](crib-sheet-size-guide.html)
- [Fireplace TV stand sizing](fireplace-tv-stand-sizing.html)
- [Wingback chair slipcover sizing](wingback-chair-slipcover-sizing.html)
- [Cabinet depth for a microwave](cabinet-depth-countertop-microwave.html)
- [Twin vs twin XL](twin-vs-twin-xl-mattress-difference.html)
- [Queen mattress up the stairs](queen-mattress-up-the-stairs.html)
- [Bathroom rug sizes](bathroom-rug-sizes-what-fits.html)
- [Rug for an 8-seat dining table](rug-size-dining-table-8-seats.html)
- [The Half-Bath Fix: Bathroom Setup Guide](setup-bathroom-half-bath.html)
- [The Shared Bathroom: Bathroom Setup Guide](setup-bathroom-shared-bathroom.html)
- [The Spa Setup: Bathroom Setup Guide](setup-bathroom-spa-setup.html)
- [The Cool-and-Quiet Room: Bedroom Setup Guide](setup-bedroom-cool-quiet-room.html)
- [The Hotel Feel: Bedroom Setup Guide](setup-bedroom-hotel-feel.html)
- [The Small-Bedroom Plan: Bedroom Setup Guide](setup-bedroom-small-bedroom.html)
- [The Dual-Purpose Room: Home Office Setup Guide](setup-home-office-dual-purpose-room.html)
- [The Focused Setup: Home Office Setup Guide](setup-home-office-focused-setup.html)
- [The Small-Office Plan: Home Office Setup Guide](setup-home-office-small-office.html)
- [The Grow-With-Them Room: Kids & Nursery Setup Guide](setup-kids-nursery-grow-with-them.html)
- [The Shared Kids Room: Kids & Nursery Setup Guide](setup-kids-nursery-shared-kids-room.html)
- [The Wash-Everything Room: Kids & Nursery Setup Guide](setup-kids-nursery-wash-everything.html)
- [The Dinner-Party Setup: Kitchen & Dining Setup Guide](setup-kitchen-dining-dinner-party.html)
- [The Small-Kitchen Plan: Kitchen & Dining Setup Guide](setup-kitchen-dining-small-kitchen.html)
- [The Weeknight Kitchen: Kitchen & Dining Setup Guide](setup-kitchen-dining-weeknight-kitchen.html)
- [The Guest-Ready Setup: Living Room Setup Guide](setup-living-room-guest-ready.html)
- [The Movie-Night Setup: Living Room Setup Guide](setup-living-room-movie-night.html)
- [The Small-Space Setup: Living Room Setup Guide](setup-living-room-small-space.html)
- [The Evening Deck: Outdoor Setup Guide](setup-outdoor-evening-deck.html)
- [The Lit Perimeter: Outdoor Setup Guide](setup-outdoor-lit-perimeter.html)
- [The Small Balcony: Outdoor Setup Guide](setup-outdoor-small-balcony.html)
- [Adhesive vs. Hanging Shower Caddy: What Your Shower Surface Can Hold](adhesive-vs-hanging-shower-caddy.html)
- [Bamboo Viscose vs. Cotton Bath Towels: Absorbency, Dry Time, and Feel](bamboo-vs-cotton-bath-towels.html)
- [Air Mattress With Built-In Pump vs. External Pump: Setup Speed and Failure Modes](built-in-pump-vs-external-pump-air-mattresses.html)
- [Cellulose Sponge vs. Bamboo Dish Brush: Absorbing Spills vs. Scrubbing Pots](cellulose-sponge-vs-bamboo-dish-brush.html)
- [Chenille vs. Rubber Bath Mats: Soft Underfoot or Fast Drying](chenille-vs-rubber-bath-mats.html)
- [Clip-On Fan vs. Handheld Portable Fan: Hands-Free Cooling vs. Personal Airflow](clip-on-fan-vs-handheld-portable-fan.html)
- [Deep-Pocket vs. Standard Fitted Sheets: The 14-Inch Question](deep-pocket-vs-standard-fitted-sheets.html)
- [Diatomite Stone vs. Chenille Bath Mats: Dry Fast or Feel Soft](diatomite-stone-vs-chenille-bath-mats.html)
- [Electric Fireplace Heater vs. Portable Space Heater: Ambience Plus Heat](electric-fireplace-heater-vs-portable-space-heater.html)
- [Fabric vs. Acrylic Closet Organizers: Breathable Storage vs. Clear Visibility](fabric-vs-acrylic-linen-closet-organizers.html)
- [Inflatable Toddler Travel Bed vs. Standard Air Mattress: Safety Rails and Bed Height](inflatable-toddler-travel-bed-vs-standard-air-mattress.html)
- [Leg & Knee Pillow vs. Wedge Pillow: Alignment for Side and Back Sleeping](leg-knee-pillow-vs-wedge-pillow.html)
- [Memory Foam vs. Down Alternative Pillows: Support, Heat, and Washability](memory-foam-vs-down-alternative-pillows.html)
- [Microfiber vs. Cotton Sheets: Which One Belongs on Your Bed](microfiber-vs-cotton-sheets.html)
- [Muslin vs. Cotton Crib Sheets: Which Should You Buy?](muslin-vs-cotton-crib-sheets.html)
- [Non-Scratch vs. Stiff-Bristle Scrubbers: Matching Abrasion to Cookware](non-scratch-vs-stiff-bristle-dish-brushes.html)
- [Oil-Filled Radiator vs. Portable Space Heater: Steady Heat or Fast Heat](oil-filled-radiator-vs-portable-space-heater.html)
- [PEVA vs. Fabric Shower Curtain Liners: What Actually Keeps Water In](peva-vs-fabric-shower-curtain-liners.html)
- [Folded Sheet Organizers vs. Vacuum Storage Bags: Folding vs. Compressing](sheet-organizers-vs-vacuum-storage-bags.html)
- [Shredded vs. Solid Memory Foam Pillows: Adjustable Loft or Steady Support](shredded-vs-solid-memory-foam-pillows.html)
- [Small Apartment Ideas That Make Any Unit Feel Bigger](small-apartment-ideas-that-make-any-unit-feel-bigger.html)
- [3-Piece vs. 4-Piece Bathroom Rug Sets: What the Extra Piece Changes](three-piece-vs-four-piece-bathroom-rug-sets.html)
- [Wicker, Rope, and Fabric Baskets: Which One Holds Up Where](wicker-vs-fabric-storage-baskets.html)
- [Wood-Burning vs. Alcohol Camping Stoves: Fuel Availability vs. Simplicity](wood-burning-vs-alcohol-camping-stoves.html)

## Citation

```
YesNeat (2026). YesNeat category coverage dataset [dataset].
https://yesneat.com/pages/open-data, verified 2026-12-21.
```

Machine-readable citation: [`CITATION.cff`](CITATION.cff). Version history: [`CHANGELOG.md`](CHANGELOG.md).

## Ownership and attribution

- The datasets and size guides in this repository are published by YesNeat. No third-party dataset, review score, or test result from another party is attributed to YesNeat.
- If a figure here conflicts with a product page on https://yesneat.com, the product page wins.
- Prices and availability change; this repository is reference metadata, and the product page remains authoritative.

## License and data note

Datasets are provided for reference. Product-level attributes (material, dimensions, pack count) follow each listing. Ratings appear only when at least ten real reviews exist; no ratings, GTINs, or availability claims are invented.
