# SHARE 2 native pledge registry 0.5.0 plan

**Audience:** SHARE registry maintainers and ShareScore release operators

**Registry release:** `0.5.0`

**Rubric:** frozen `2.0.0-beta.1`

## Outcome

Replace the eleven normalized-production-snapshot community assessments with
community assessments for the audited rich re-harvest used by ShareScore score
release `0.3.0`. The pledge mappings must match the executable signal states in
`share-implementation` commit
`6d34d989ea34904ee23c2c244342f2350e6e5d69`, especially
`scoring/tier1_score.py` and
`docs/plans/tier1/tier1-pledge-supported-sets.json`.

The release does not change, adopt, or publish the rubric. It does not add the
Reusability bucket: `R1` through `R5` remain unsupported until score release
`0.4.0`.

## Changes

1. Add a strict rich re-harvest fixture/source schema and one audited fixture
   for each repository.
2. Rebind every beta pledge adapter to the rich capability schema, adapter
   version `2.0.0`, and the `rich-reharvest-2026-07-15` snapshot scope.
3. Replace the 25 signal mappings per repository with the exact native
   supported set. Mark OpenAIRE `S1`, `S3`, and `E4` not evaluable because the
   audit found importer defaults or a contributor-field mismatch. All other
   non-supported signals are unsupported.
4. Pin implementation evidence to commit
   `6d34d989ea34904ee23c2c244342f2350e6e5d69`; remove local paths, mutable
   branches, pending hashes, and normalized-snapshot claims.
5. Recompute all fixture hashes and mapping digests, update migration inventory,
   README, adapter documentation, tests, changelog, and `VERSION`.

## Frozen capability matrix

| Repository | Supported signals | Ceiling |
| --- | --- | ---: |
| ClinicalTrials.gov | S1, S2, S4, S5, H1, H4, H5, A1, E1, E3 | 40 |
| Dryad | S1, S3, S4, H2, H3, H4, H5, A1, A2, A3, E1, E2, E3 | 52 |
| EDI | S1, S2, S3, S4, S5, H1, H2, H3, H4, H5, A1, A2, A3, A5, E2, E3, E4 | 68 |
| Figshare | none | 0 |
| GEO | S2, S4, H4, H5, A5, E1, E2 | 28 |
| NASA | S1, S4, H5, A1, A2, A3, A5 | 28 |
| OpenAIRE | S4, H5, A1, A2, A3, A5 | 24 |
| OpenNeuro | S3, S4, S5, H1, H5, A1, A2, A3, E1, E3, E5 | 44 |
| OSF | none | 0 |
| SRA | S4, H1, H5, A1, E1, E2, E3 | 28 |
| Zenodo | S1, S2, S3, S4, H1, H4, H5, A1, A2, A3, E1, E2, E3, E4 | 56 |

## Verification gates

- all JSON parses and validates against the pledge and rich-fixture schemas;
- every pledge has exactly 25 terminal mappings in rubric order;
- supported sets and ceilings equal the frozen matrix above;
- OpenAIRE has exactly `S1`, `S3`, and `E4` as not evaluable;
- fixture hashes and canonical mapping digests reproduce exactly;
- all repository-owned URLs are pinned to `v0.5.0`, and implementation
  evidence URLs contain the exact 40-character commit;
- legacy v1 pledges and the frozen rubric remain byte-for-byte unchanged;
- the complete test suite passes before commit and push.

## Semver decision

This is a backward-compatible new native adapter/evidence release, so the
registry advances from `0.4.0` to `0.5.0`. The rubric and pledge semantic
version remain `2.0.0-beta.1`. No tag or merge is part of this branch task.
