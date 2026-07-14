# SHARE 2.0 Beta Pledge Registry Plan

**Date:** 2026-07-13
**Registry release:** `0.2.0`
**Rubric target:** `2.0.0-beta.1` (`validated_candidate`, not adopted, not live)

## Audience and outcome

This plan is for repository operators, registry maintainers, and scoring-engine
implementers. It adds an explicit SHARE 2.0 beta contract and a strict pledge
format without changing the meaning of any existing SHARE 1.x pledge.

## Version decision

The registry moves from an unversioned repository state to `0.2.0`. This is a
minor pre-1.0 release because it adds an opt-in beta contract while preserving
all existing v1 files. The rubric, pledge schema, and registry have separate
version namespaces:

- registry: `0.2.0`;
- rubric: `2.0.0-beta.1`;
- v2 pledge files: independent SemVer values, initially `2.0.0-beta.1` in the
  example.

## Scope

1. Vendor the frozen semantic manifest supplied by the ShareScore 2.0 evidence
   worktree into `contracts/` without modifying its bytes, and verify its
   SHA-256.
2. Add a strict JSON Schema for beta pledges. Require explicit rubric identity,
   status, semantic hash, all 25 signal decisions, provenance and evidence, and
   a fixed-denominator ceiling declaration.
3. Add one clearly synthetic, schema-valid beta example. It must not be
   presented as a migrated or verified production pledge.
4. Add a machine-readable migration-status inventory for all nine legacy v1
   pledges, including their current hashes and structural inconsistencies. Do
   not invent v2 mappings or imply migration completion.
5. Add offline standard-library validation that checks the strict beta example,
   cross-checks the 25 signals against the vendored contract, verifies ceiling
   arithmetic, and protects the recorded v1 hashes.
6. Update maintainer and contributor documentation with versioned links,
   migration boundaries, and honest validation/adoption language.

## Compatibility rules

- Existing files in `pledges/`, `schema/pledge-v1.json`, and
  `examples/template.json` remain unchanged historical v1 artifacts.
- The reused identifiers `R1`-`R5` are interpreted only together with an
  explicit rubric version. In SHARE 2.0 they mean Reusability file-contract
  signals, not v1 usage outcomes.
- A v1 pledge is never accepted as a v2 pledge by inference or filename alone.
- Unsupported and non-evaluable v2 signals score zero; the denominator remains
  25 and each supported signal contributes four ceiling points.
- Beta documents must not say SHARE 2.0 is adopted, live, or fully migrated.

## Verification

- Parse every JSON artifact with Python's standard library.
- Run the offline registry validation tests.
- Confirm the vendored contract hash is
  `18a10ca798eacf502519933a08c68ab35457e301580b855471862816c47f638b`.
- Confirm the working tree changes contain no edits to legacy v1 pledge,
  schema, or template files.
