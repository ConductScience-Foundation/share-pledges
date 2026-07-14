# SHARE Pledge Registry

Version `0.2.0` adds an evidence-bound pledge format for the SHARE
`2.0.0-beta.1` rubric candidate while preserving every existing SHARE 1.x
pledge as historical data.

> **Release status:** SHARE `2.0.0-beta.1` is a validated candidate. It is not
> adopted, not live, and not yet represented by production pledges in this
> registry. The nine files under `pledges/` remain legacy v1 artifacts and must
> not be interpreted as SHARE 2.0 mappings.

## Versioned artifacts

| Artifact | Version | Purpose |
|---|---:|---|
| Registry | `0.2.0` | Additive beta registry release |
| SHARE rubric | `2.0.0-beta.1` | Fixed 25-signal semantic contract |
| Beta pledge schema | `2.0.0-beta.1` | Strict repository mapping and evidence format |
| Historical pledge schema | `v1` | Preserved legacy format; not a v2 input |

- Authoritative beta contract:
  [`contracts/share-rubric-2.0.0-beta.1.json`](contracts/share-rubric-2.0.0-beta.1.json)
- Human-readable beta signals:
  [`docs/signals-2.0.0-beta.1.md`](docs/signals-2.0.0-beta.1.md)
- Strict beta schema:
  [`schema/pledge-v2.0.0-beta.1.json`](schema/pledge-v2.0.0-beta.1.json)
- Synthetic example:
  [`examples/pledge-v2.0.0-beta.1.json`](examples/pledge-v2.0.0-beta.1.json)
- Migration status:
  [`migration/share-2.0.0-beta.1-status.json`](migration/share-2.0.0-beta.1-status.json)

The vendored contract file's SHA-256 is
`18a10ca798eacf502519933a08c68ab35457e301580b855471862816c47f638b`.
Its semantic contract SHA-256 is
`f0560741d2014d541a6a5f322985613e92b5c997d4128145f64c7b915e9438a8`.

## SHARE 2.0 beta scoring contract

SHARE 2.0 has 25 signals: five each in Stewardship, Harmonization, Access,
Reusability, and Engagement. Each signal is worth four points. Unsupported and
non-evaluable signals score zero, and the denominator always remains 25.

The Reusability bucket is:

| ID | Signal |
|---|---|
| R1 | Documentation Artifact |
| R2 | Analysis Code Shipped |
| R3 | Package Manifest |
| R4 | Transparent Packaging |
| R5 | Meaningful Filenames |

Views, downloads, citations, derivatives, and mentions remain reportable
outcomes but do not earn SHARE 2.0 score points.

## Migration status

No production pledge has been migrated in this release.

| Repository | Legacy file | v2 beta status |
|---|---|---|
| ClinicalTrials.gov | [`pledges/clinicaltrials.json`](pledges/clinicaltrials.json) | Not started |
| Dryad | [`pledges/dryad.json`](pledges/dryad.json) | Not started |
| EDI | [`pledges/edi.json`](pledges/edi.json) | Not started |
| GEO | [`pledges/geo.json`](pledges/geo.json) | Not started |
| NASA | [`pledges/nasa.json`](pledges/nasa.json) | Not started |
| OpenAIRE | [`pledges/openaire.json`](pledges/openaire.json) | Not started |
| OpenNeuro | [`pledges/openneuro.json`](pledges/openneuro.json) | Not started |
| SRA | [`pledges/sra.json`](pledges/sra.json) | Not started |
| Zenodo | [`pledges/zenodo.json`](pledges/zenodo.json) | Not started |

The machine-readable migration inventory records line-ending-independent SHA-256
hashes and the current structure of those files. Eight contain 24 legacy signal keys and NASA contains
25; all use historical identifiers. The committed v1 schema describes bucketed
signals while the pledge files use flat signal objects. Several historical
README counts also differ from the counts stored inside pledge files. These are
recorded inconsistencies, not values corrected by assumption.

## Why v1 is preserved separately

SHARE 1.x and 2.0 reuse short identifiers such as `R1`-`R5` for different
concepts. A consumer must use `rubric_version` and
`semantic_contract_sha256` before interpreting any mapping or score. Renaming a
legacy key would destroy historical meaning and could turn a usage outcome into
a deposit-time Reusability claim without evidence.

The beta schema therefore requires:

- valid Semantic Versions for pledge and rubric identity;
- explicit candidate/review status;
- the exact rubric semantic hash and signal-set fingerprint;
- all 25 signal objects, each with support, provenance, and evidence;
- exact repository fields and measurement rules for supported signals;
- a fixed-denominator ceiling with auditable arithmetic;
- separate repository attestation state.

## Drafting a beta pledge

1. Read the [migration guide](docs/migrations/share-2.0.0-beta.1.md).
2. Copy the [synthetic beta example](examples/pledge-v2.0.0-beta.1.json) to a
   new, version-explicit path. Do not edit a v1 file in place.
3. Verify all 25 mappings from current public repository documentation.
4. Cite full HTTPS evidence for every supported, unsupported, or unverified
   decision.
5. Calculate the ceiling as `supported_signal_count * 4`.
6. Run the dependency-free validation tests.
7. Submit the pledge and migration-status change together for review.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for review requirements.

## Validation

The registry tests use only the Python standard library:

```powershell
python -m unittest discover -s tests -v
```

They validate the beta example against the committed schema subset, verify the
contract and semantic hashes, cross-check the exact 25 signal IDs, check ceiling
arithmetic and provenance rules, and protect the recorded legacy hashes.

## Full URLs

- Live ShareScore platform: https://sharescore.org/
- SHARE 2.0 public status page: https://sharescore.org/framework/share-2
- ShareScore source evidence: https://github.com/ShuhanCS/sharescore/tree/codex/share2-founding-validation
- SHARE framework: https://github.com/ConductScience-Foundation/share-framework
- SHARE implementation: https://github.com/ConductScience-Foundation/share-implementation
- SHARE pledge registry: https://github.com/ConductScience-Foundation/share-pledges
- Raw beta schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/master/schema/pledge-v2.0.0-beta.1.json
- ConductScience Foundation: https://conductscience.org/foundation

## License

MIT License. Pledge files are public domain (CC0).
