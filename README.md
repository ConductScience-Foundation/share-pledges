# SHARE Pledge Registry

Version `0.5.0` binds every SHARE `2.0.0-beta.1` repository mapping to the
production-keyed rich re-harvest used by ShareScore score release `0.3.0`. It
replaces the normalized-snapshot capability profile from registry `0.4.0` while
preserving the frozen rubric and all historical SHARE 1.x artifacts.

> **Release boundary:** These files are community assessments of the executable
> ShareScore adapter, not repository attestations. A repository capability says
> that its native harvest exposes enough evidence to evaluate a signal. The
> corresponding record still earns points only when its own evidence passes the
> commit-pinned scorer.

## Versioned artifacts

| Artifact | Version | Purpose |
|---|---:|---|
| Registry | `0.5.0` | Native rich re-harvest mappings for score release `0.3.0` |
| SHARE rubric | `2.0.0-beta.1` | Frozen 25-signal semantic contract |
| Production adapter | `2.0.0` | Native field and terminal-state contract |
| Rich fixture schema | `1.0.0` | Repository capability projection format |
| Historical pledge schema | `v1` | Preserved SHARE 1.x format |

- Rubric contract: [`contracts/share-rubric-2.0.0-beta.1.json`](contracts/share-rubric-2.0.0-beta.1.json)
- Pledge schema: [`schema/pledge-v2.0.0-beta.1.json`](schema/pledge-v2.0.0-beta.1.json)
- Rich capability schema: [`schema/rich-reharvest-mapping-fixture-v1.json`](schema/rich-reharvest-mapping-fixture-v1.json)
- Adapter contract: [`docs/adapter-contract-2.0.0-beta.1.md`](docs/adapter-contract-2.0.0-beta.1.md)
- Native pledges: [`pledges/v2.0.0-beta.1/`](pledges/v2.0.0-beta.1/)
- Capability projections: [`fixtures/v2.0.0-beta.1/`](fixtures/v2.0.0-beta.1/)
- Migration inventory: [`migration/share-2.0.0-beta.1-status.json`](migration/share-2.0.0-beta.1-status.json)
- Deterministic builder: [`scripts/build_native_pledges.py`](scripts/build_native_pledges.py)

The vendored contract file SHA-256 is
`18a10ca798eacf502519933a08c68ab35457e301580b855471862816c47f638b`.
Its semantic contract SHA-256 is
`f0560741d2014d541a6a5f322985613e92b5c997d4128145f64c7b915e9438a8`.

## Native capability matrix

All eleven repository labels in the frozen `76,402,788`-record production
universe have an explicit terminal mapping for each of the 25 signals.
Unsupported and not-evaluable signals score zero; the denominator remains 25.

| Repository | Supported signals | Ceiling | Frozen IDs without native membership |
|---|---|---:|---:|
| ClinicalTrials.gov | S1, S2, S4, S5, H1, H4, H5, A1, E1, E3 | 40 | 8 |
| Dryad | S1, S3, S4, H2, H3, H4, H5, A1, A2, A3, E1, E2, E3 | 52 | 60 |
| EDI | S1-S5, H1-H5, A1-A3, A5, E2-E4 | 68 | 0 |
| Figshare | None; native snapshot unavailable | 0 | 0 |
| GEO | S2, S4, H4, H5, A5, E1, E2 | 28 | 43 |
| NASA | S1, S4, H5, A1-A3, A5 | 28 | 186 |
| OpenAIRE | S4, H5, A1-A3, A5 | 24 | 0 |
| OpenNeuro | S3-S5, H1, H5, A1-A3, E1, E3, E5 | 44 | 299 |
| OSF | None; native snapshot unavailable | 0 | 0 |
| SRA | S4, H1, H5, A1, E1-E3 | 28 | 782 |
| Zenodo | S1-S4, H1, H4, H5, A1-A3, E1-E4 | 56 | 0 |

The six partial native joins contain exactly `1,378` frozen record IDs without
a rich-harvest membership match. Those individual records receive an all-zero
`unsupported` result. They do not fabricate evidence and do not alter the
repository-level capability sets or ceilings.

OpenAIRE has three provenance-rejected fields: S1 (`has_geoLocations`), S3
(`has_contributors`), and E4 (`has_version`). They are explicitly
`not_evaluable`, not supported or silently absent. All other non-supported
mappings are `unsupported`.

R1-R5 remain unsupported in score release `0.3.0`; native file-evidence
evaluation is reserved for the separately versioned `0.4.0` score release.

## Evidence and execution

The capability matrix is a direct projection of
`scoring/tier1_score.py` and the audited supported-set records at
share-implementation commit
`6d34d989ea34904ee23c2c244342f2350e6e5d69`. The builder stores only stable,
commit-pinned HTTPS evidence. It does not read local harvest databases or
machine-specific paths.

The fixture JSON files are repository capability projections, not synthetic
records and not positive attestations. Each fixture records the production
record count, captured signal IDs, exact terminal sets, field evaluation
semantics, and native-membership miss count.

`supported` means the native mapping can evaluate the signal. An observed
absence is a valid negative result when the scorer has source-native presence
semantics. A null source field remains source-missing where the scorer defines
that boundary. `not_evaluable` is reserved for a captured field whose
provenance or meaning cannot establish the SHARE signal.

The historical OpenAIRE adapter `1.1.0` normalized-snapshot receipt remains at
[`receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json`](receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json).
It is retained for audit history and is not an executable dependency of the
native `2.0.0` adapter.

## Updating a native pledge

1. Update the audited constants in `scripts/build_native_pledges.py` from a
   commit-pinned production scorer and audit record.
2. Keep the rubric version and semantic hashes unchanged unless a separate
   rubric release is approved.
3. Run `python scripts/build_native_pledges.py` to regenerate fixtures,
   mappings, canonical digests, ceilings, and migration notes.
4. Confirm every URL is immutable or official, every mapping has a terminal
   state, and no local path or mutable branch reference was introduced.
5. Run the full dependency-free test suite.

```powershell
python -m unittest discover -s tests -v
```

## Full URLs

- SHARE implementation source: https://github.com/ConductScience-Foundation/share-implementation/tree/6d34d989ea34904ee23c2c244342f2350e6e5d69
- Commit-pinned scorer: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/6d34d989ea34904ee23c2c244342f2350e6e5d69/scoring/tier1_score.py
- Commit-pinned supported sets: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/6d34d989ea34904ee23c2c244342f2350e6e5d69/docs/plans/tier1/tier1-pledge-supported-sets.json
- Registry repository: https://github.com/ConductScience-Foundation/share-pledges
- Versioned pledge schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.5.0/schema/pledge-v2.0.0-beta.1.json
- Versioned rich fixture schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.5.0/schema/rich-reharvest-mapping-fixture-v1.json
- Frozen rubric contract: https://github.com/ConductScience-Foundation/share-pledges/blob/v0.3.0/contracts/share-rubric-2.0.0-beta.1.json
- Historical OpenAIRE receipt: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.4.0/receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json
- Live ShareScore platform: https://sharescore.org/

## License

The software is licensed under the [MIT License](LICENSE). Pledge files are
public domain (CC0).
