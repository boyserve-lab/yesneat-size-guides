# Changelog

All notable changes to the YesNeat open-data repository are recorded here.
Dates are UTC; `last_verified` in the datasets uses YYYY-MM-DD.

## v1.0.0 — 2026-12-21

- Added `data/category-coverage.csv`: 824 storefront collections with `product_count` membership counts, catalog export, verified against the live YesNeat catalog.
- Added README dataset index, column/field spec, citation file (`CITATION.cff`) and attribution statement.
- Kept the existing editorial size guides (HTML) unchanged.
- Linked the repository to the storefront open-data hub: https://yesneat.com/pages/open-data

### Notes

- `product_count` is per-collection membership; collections overlap and are not a unique SKU total.
- No public-standard (`public_standard`) rows are included in this release; future guides that rely on an outside industry standard will carry the standard reference in `source_ref` / `source_url`.
