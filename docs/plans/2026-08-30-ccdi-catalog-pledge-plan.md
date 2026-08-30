# CCDI Data Catalog collection pledge plan

Plan version: `1.0.0`

## Goal

Freeze the public field-to-signal mapping used to grade all 450 CCDI Data Catalog records.

## Contract

- Rubric: SHARE `2.0.0-beta.2`
- Adapter: `ccdi-data-catalog-public-metadata-v1`
- Supported signals: `S4`, `H1`, `H5`, `E1`, `E3`
- Fixed-denominator ceiling: 20 out of 100
- Status: community assessed, not repository attested

The pledge points to the exact implementation commit and profile digest. Its test requires a complete, non-overlapping partition of all 25 signals and exact score math.

## Verification

```bash
python -m unittest tests/test_ccdi_collection_pledge.py
```
