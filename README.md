# SHARE Pledge Registry

Version `0.4.0` adds an exact, production-audited mapping receipt for OpenAIRE
adapter `1.1.0` while preserving the executable mappings for every repository
label in the `76,402,788`-record frozen ShareScore baseline and every existing
SHARE 1.x pledge as historical data.

> **Release status:** SHARE `2.0.0-beta.1` is a validated candidate. It is not
> adopted and not live. The files under `pledges/v2.0.0-beta.1/` are
> production-profile community assessments of a frozen normalized snapshot;
> they are not repository attestations and do not claim that scoring has been
> executed or deployed. The nine JSON files directly under `pledges/` remain
> immutable legacy v1 artifacts.

## Versioned artifacts

| Artifact | Version | Purpose |
|---|---:|---|
| Registry | `0.4.0` | Snapshot-bound adapter, pledge, and mapping-receipt release |
| SHARE rubric | `2.0.0-beta.1` | Fixed 25-signal semantic contract |
| Beta pledge schema | `2.0.0-beta.1` | Strict repository mapping and evidence format |
| Historical pledge schema | `v1` | Preserved legacy format; not a v2 input |

- Authoritative beta contract:
  [`contracts/share-rubric-2.0.0-beta.1.json`](contracts/share-rubric-2.0.0-beta.1.json)
- Human-readable beta signals:
  [`docs/signals-2.0.0-beta.1.md`](docs/signals-2.0.0-beta.1.md)
- Strict beta schema:
  [`schema/pledge-v2.0.0-beta.1.json`](schema/pledge-v2.0.0-beta.1.json)
- Frozen normalized source schema:
  [`schema/normalized-record-v1.json`](schema/normalized-record-v1.json)
- Executable adapter contract:
  [`docs/adapter-contract-2.0.0-beta.1.md`](docs/adapter-contract-2.0.0-beta.1.md)
- OpenAIRE adapter 1.1.0 receipt:
  [`receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json`](receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json)
- Version-bound repository pledges:
  [`pledges/v2.0.0-beta.1/`](pledges/v2.0.0-beta.1/)
- Audited record projections:
  [`fixtures/v2.0.0-beta.1/`](fixtures/v2.0.0-beta.1/)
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

## Snapshot mapping status

All eleven repository labels in the exact frozen baseline have a terminal
mapping for every signal. This means the scoring engine can return an explicit
result for every record; it does not mean every record earns points.

| Repository | Version-bound pledge | Supported signals | Ceiling |
|---|---|---|---:|
| ClinicalTrials.gov | [`pledges/v2.0.0-beta.1/clinicaltrials.json`](pledges/v2.0.0-beta.1/clinicaltrials.json) | A1, E3 | 8 |
| Dryad | [`pledges/v2.0.0-beta.1/dryad.json`](pledges/v2.0.0-beta.1/dryad.json) | H5, A1-A4, E3 | 24 |
| EDI | [`pledges/v2.0.0-beta.1/edi.json`](pledges/v2.0.0-beta.1/edi.json) | H5, A1-A4 | 20 |
| Figshare | [`pledges/v2.0.0-beta.1/figshare.json`](pledges/v2.0.0-beta.1/figshare.json) | None retained with verified provenance | 0 |
| GEO | [`pledges/v2.0.0-beta.1/geo.json`](pledges/v2.0.0-beta.1/geo.json) | S4, H1, H5 | 12 |
| NASA | [`pledges/v2.0.0-beta.1/nasa.json`](pledges/v2.0.0-beta.1/nasa.json) | H5, A1-A4 | 20 |
| OpenAIRE | [`pledges/v2.0.0-beta.1/openaire.json`](pledges/v2.0.0-beta.1/openaire.json) | A1-A4 | 16 |
| OpenNeuro | [`pledges/v2.0.0-beta.1/openneuro.json`](pledges/v2.0.0-beta.1/openneuro.json) | A2, A3, R1, E4 | 16 |
| OSF | [`pledges/v2.0.0-beta.1/osf.json`](pledges/v2.0.0-beta.1/osf.json) | None retained with verified provenance | 0 |
| SRA | [`pledges/v2.0.0-beta.1/sra.json`](pledges/v2.0.0-beta.1/sra.json) | None retained | 0 |
| Zenodo | [`pledges/v2.0.0-beta.1/zenodo.json`](pledges/v2.0.0-beta.1/zenodo.json) | H5, A1-A4, E3 | 24 |

`supported` describes adapter capability, not an automatic positive result for
every record. The record-level rule still decides presence or absence; a missing
value remains non-evaluable. `unsupported` means the transform retained no
capable field. `not_evaluable` means a related field was retained but cannot
prove the exact signal.

All eleven ceilings are verified against the standalone executable-policy
receipt. The 45 mappings marked `not_evaluable` remain distinct from
`unsupported`; neither group increases a ceiling, which counts only mappings
with an executable versioned rule.

OpenAIRE adapter `1.1.0` changes vocabulary coverage, not pledge semantics. Its
exact receipt records 34 formal-license strings across `740,112` observed rows;
57 rows were already recognized by adapter `1.0.0`, leaving a projected net-new
license delta of `740,055`. With the `embargo` access alias, the projected net
not-evaluable-to-scored delta is `740,940`. The production run remains the final
authority. OpenAIRE still supports only A1-A4 with the same 16-point ceiling;
unlisted and governance-decision rights strings remain not evaluable.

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

The production profile therefore records:

- valid Semantic Versions for pledge and rubric identity;
- explicit candidate/review status;
- the exact rubric semantic hash and signal-set fingerprint;
- all 25 signal objects, each with support, provenance, and evidence;
- an explicit terminal support status for all 25 signals;
- exact repository fields and measurement rules for supported signals;
- a stable adapter identity plus source-schema, fixture, and mapping digests;
- a fixed-denominator ceiling with auditable arithmetic;
- separate repository attestation state.

## Updating a snapshot-bound pledge

1. Read the [migration guide](docs/migrations/share-2.0.0-beta.1.md).
2. Read the [adapter contract](docs/adapter-contract-2.0.0-beta.1.md).
3. Add or update a version-explicit file under `pledges/v2.0.0-beta.1/`. Never
   edit a v1 file in place.
4. Verify all 25 mappings against both the retained normalized field and the
   repository's official public documentation.
5. Cite a full HTTPS evidence URL for every decision and update the audited
   fixture when the source projection changes.
6. Recompute canonical resource and mapping digests, then calculate the ceiling
   as `supported_signal_count * 4`.
7. Run the dependency-free validation tests and update the migration inventory.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for review requirements.

## Validation

The registry tests use only the Python standard library:

```powershell
python -m unittest discover -s tests -v
```

They validate the beta example and all eleven production-profile pledges,
verify the contract and semantic hashes, cross-check the exact 25 signal IDs,
recompute resource and mapping digests, check terminal states and ceiling
arithmetic, cover all exact corpus labels, and protect every recorded v1 hash.

## Full URLs

- Live ShareScore platform: https://sharescore.org/
- SHARE 2.0 public status page: https://sharescore.org/framework/share-2
- ShareScore source evidence: https://github.com/ShuhanCS/sharescore/tree/codex/share2-founding-validation
- SHARE framework: https://github.com/ConductScience-Foundation/share-framework
- SHARE implementation: https://github.com/ConductScience-Foundation/share-implementation
- SHARE pledge registry: https://github.com/ConductScience-Foundation/share-pledges
- Raw beta schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.3.0/schema/pledge-v2.0.0-beta.1.json
- Frozen-record schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.3.0/schema/normalized-record-v1.json
- Adapter contract: https://github.com/ConductScience-Foundation/share-pledges/blob/v0.4.0/docs/adapter-contract-2.0.0-beta.1.md
- OpenAIRE adapter 1.1.0 receipt: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.4.0/receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json
- ConductScience Foundation: https://conductscience.org/foundation

## License

The software is licensed under the [MIT License](LICENSE). Pledge files are
public domain (CC0).
