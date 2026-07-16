#!/usr/bin/env python3
"""Build the registry 0.5.0 rich re-harvest fixtures and pledges.

The constants below are the reviewable projection of the production scorer at
share-implementation commit 6d34d989ea34904ee23c2c244342f2350e6e5d69.
The script deliberately does not read local harvest databases or absolute paths.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PLEDGE_DIR = ROOT / "pledges" / "v2.0.0-beta.1"
FIXTURE_DIR = ROOT / "fixtures" / "v2.0.0-beta.1"
FIXTURE_SCHEMA_PATH = ROOT / "schema" / "rich-reharvest-mapping-fixture-v1.json"
MIGRATION_PATH = ROOT / "migration" / "share-2.0.0-beta.1-status.json"

REGISTRY_VERSION = "0.5.0"
RUBRIC_VERSION = "2.0.0-beta.1"
SCORE_RELEASE = "0.3.0"
SOURCE_SNAPSHOT_REF = "sharescore-rich-reharvest-20260715"
IMPLEMENTATION_COMMIT = "6d34d989ea34904ee23c2c244342f2350e6e5d69"
REGISTRY_RAW = (
    "https://raw.githubusercontent.com/ConductScience-Foundation/"
    f"share-pledges/v{REGISTRY_VERSION}/"
)
IMPLEMENTATION_RAW = (
    "https://raw.githubusercontent.com/ConductScience-Foundation/"
    f"share-implementation/{IMPLEMENTATION_COMMIT}/"
)
SCORER_URL = IMPLEMENTATION_RAW + "scoring/tier1_score.py"
SUPPORTED_SETS_URL = (
    IMPLEMENTATION_RAW
    + "docs/plans/tier1/tier1-pledge-supported-sets.json"
)
AUDIT_URL = IMPLEMENTATION_RAW + "docs/plans/tier1/executor-build-log.md"
PLEDGE_SCHEMA_URL = REGISTRY_RAW + "schema/pledge-v2.0.0-beta.1.json"
FIXTURE_SCHEMA_URL = (
    REGISTRY_RAW + "schema/rich-reharvest-mapping-fixture-v1.json"
)


def repo(
    database_label: str,
    production_records: int,
    supported: list[str],
    fields: dict[str, str],
    rules: dict[str, str],
    *,
    snapshot_present: bool = True,
    not_evaluable: dict[str, str] | None = None,
    membership_missing: int = 0,
    semantics: str = "canonical-present-or-source-missing",
    semantics_by_signal: dict[str, str] | None = None,
    capability_url: str = SUPPORTED_SETS_URL,
    official_documentation_url: str | None = None,
) -> dict[str, Any]:
    return {
        "database_label": database_label,
        "production_records": production_records,
        "supported": supported,
        "fields": fields,
        "rules": rules,
        "snapshot_present": snapshot_present,
        "not_evaluable": not_evaluable or {},
        "membership_missing": membership_missing,
        "semantics": semantics,
        "semantics_by_signal": semantics_by_signal or {},
        "capability_url": capability_url,
        "official_documentation_url": official_documentation_url,
    }


CANONICAL_FIELDS = {
    "S1": "geographic",
    "S2": "temporal",
    "S3": "contributors",
    "S4": "subjects",
    "S5": "ethics",
    "H1": "methods",
    "H2": "contributor_orcid",
    "H3": "org_pid",
    "H4": "references",
    "H5": "description",
    "A1": "access_status",
    "A2": "license",
    "A3": "license",
    "A5": "formats",
    "E1": "related_publication",
    "E2": "related_data",
    "E3": "funding",
    "E4": "version",
    "E5": "community_standard",
}
CANONICAL_RULES = {
    "S1": "rich.geographic.present.v1",
    "S2": "rich.temporal.present.v1",
    "S3": "rich.contributors.present.v1",
    "S4": "rich.subjects.present.v1",
    "S5": "rich.ethics.present.v1",
    "H1": "rich.methods.present.v1",
    "H2": "rich.contributor-orcid.present.v1",
    "H3": "rich.organization-pid.present.v1",
    "H4": "rich.references.present.v1",
    "H5": "rich.description.present.v1",
    "A1": "rich.access-status.present.v1",
    "A2": "rich.license.present.v1",
    "A3": "rich.license.present.v1",
    "A5": "rich.formats.present.v1",
    "E1": "rich.related-publication.present.v1",
    "E2": "rich.related-data.present.v1",
    "E3": "rich.funding.present.v1",
    "E4": "rich.version.present.v1",
    "E5": "rich.community-standard.present.v1",
}


def select(source: dict[str, str], ids: list[str]) -> dict[str, str]:
    return {signal_id: source[signal_id] for signal_id in ids}


REPOSITORIES: dict[str, dict[str, Any]] = {
    "clinicaltrials": repo(
        "ClinicalTrials.gov",
        570_636,
        ["S1", "S2", "S4", "S5", "H1", "H4", "H5", "A1", "E1", "E3"],
        select(CANONICAL_FIELDS, ["S1", "S2", "S4", "S5", "H1", "H4", "H5", "A1", "E1", "E3"]),
        select(CANONICAL_RULES, ["S1", "S2", "S4", "S5", "H1", "H4", "H5", "A1", "E1", "E3"]),
        membership_missing=8,
        capability_url=SCORER_URL,
    ),
    "dryad": repo(
        "dryad",
        108_768,
        ["S1", "S3", "S4", "H2", "H3", "H4", "H5", "A1", "A2", "A3", "E1", "E2", "E3"],
        select(CANONICAL_FIELDS, ["S1", "S3", "S4", "H2", "H3", "H4", "H5", "A1", "A2", "A3", "E1", "E2", "E3"]),
        select(CANONICAL_RULES, ["S1", "S3", "S4", "H2", "H3", "H4", "H5", "A1", "A2", "A3", "E1", "E2", "E3"]),
        membership_missing=60,
        capability_url=SCORER_URL,
        official_documentation_url="https://datadryad.org/api",
    ),
    "edi": repo(
        "edi",
        46_710,
        ["S1", "S2", "S3", "S4", "S5", "H1", "H2", "H3", "H4", "H5", "A1", "A2", "A3", "A5", "E2", "E3", "E4"],
        {signal_id: signal_id for signal_id in ["S1", "S2", "S3", "S4", "S5", "H1", "H2", "H3", "H4", "H5", "A1", "A2", "A3", "A5", "E2", "E3", "E4"]},
        {signal_id: f"rich.edi.flag-{signal_id.lower()}.v1" for signal_id in ["S1", "S2", "S3", "S4", "S5", "H1", "H2", "H3", "H4", "H5", "A1", "A2", "A3", "A5", "E2", "E3", "E4"]},
        semantics="audited-binary-presence-or-absence",
    ),
    "figshare": repo(
        "Figshare", 63, [], {}, {}, snapshot_present=False
    ),
    "geo": repo(
        "geo",
        273_676,
        ["S2", "S4", "H4", "H5", "A5", "E1", "E2"],
        select(CANONICAL_FIELDS, ["S2", "S4", "H4", "H5", "A5", "E1", "E2"]),
        select(CANONICAL_RULES, ["S2", "S4", "H4", "H5", "A5", "E1", "E2"]),
        membership_missing=43,
    ),
    "nasa": repo(
        "nasa",
        27_051,
        ["S1", "S4", "H5", "A1", "A2", "A3", "A5"],
        select(CANONICAL_FIELDS, ["S1", "S4", "H5", "A1", "A2", "A3", "A5"]),
        select(CANONICAL_RULES, ["S1", "S4", "H5", "A1", "A2", "A3", "A5"]),
        membership_missing=186,
    ),
    "openaire": repo(
        "openaire",
        73_442_068,
        ["S4", "H5", "A1", "A2", "A3", "A5"],
        {
            "S4": "has_subjects",
            "H5": "has_descriptions",
            "A1": "best_access_right_label",
            "A2": "license",
            "A3": "license",
            "A5": "formats",
        },
        {
            "S4": "rich.openaire.subjects-observed.v1",
            "H5": "rich.openaire.description-observed.v1",
            "A1": "rich.openaire.access-stated.v1",
            "A2": "rich.openaire.license-stated.v1",
            "A3": "rich.openaire.license-stated.v1",
            "A5": "rich.openaire.formats-stated.v1",
        },
        not_evaluable={
            "S1": "has_geoLocations",
            "S3": "has_contributors",
            "E4": "has_version",
        },
        semantics_by_signal={
            "S4": "observed-presence-or-absence",
            "H5": "observed-presence-or-absence",
        },
    ),
    "openneuro": repo(
        "OpenNeuro",
        1_873,
        ["S3", "S4", "S5", "H1", "H5", "A1", "A2", "A3", "E1", "E3", "E5"],
        select(CANONICAL_FIELDS, ["S3", "S4", "S5", "H1", "H5", "A1", "A2", "A3", "E1", "E3", "E5"]),
        select(CANONICAL_RULES, ["S3", "S4", "S5", "H1", "H5", "A1", "A2", "A3", "E1", "E3", "E5"]),
        membership_missing=299,
    ),
    "osf": repo("OSF", 1, [], {}, {}, snapshot_present=False),
    "sra": repo(
        "sra",
        644_492,
        ["S4", "H1", "H5", "A1", "E1", "E2", "E3"],
        select(CANONICAL_FIELDS, ["S4", "H1", "H5", "A1", "E1", "E2", "E3"]),
        select(CANONICAL_RULES, ["S4", "H1", "H5", "A1", "E1", "E2", "E3"]),
        membership_missing=782,
        capability_url=SCORER_URL,
    ),
    "zenodo": repo(
        "zenodo",
        1_287_450,
        ["S1", "S2", "S3", "S4", "H1", "H4", "H5", "A1", "A2", "A3", "E1", "E2", "E3", "E4"],
        {
            "S1": "locations",
            "S2": "dates",
            "S3": "authors",
            "S4": "keywords",
            "H1": "method",
            "H4": "reference",
            "H5": "description",
            "A1": "access_right",
            "A2": "license_id",
            "A3": "license_id",
            "E1": "related_identifiers",
            "E2": "related_identifiers|supplement_tie",
            "E3": "grants",
            "E4": "version",
        },
        {
            "S1": "rich.zenodo.locations-observed.v1",
            "S2": "rich.zenodo.dates-observed.v1",
            "S3": "rich.zenodo.authors-observed.v1",
            "S4": "rich.zenodo.keywords-observed.v1",
            "H1": "rich.zenodo.method-observed.v1",
            "H4": "rich.zenodo.references-observed.v1",
            "H5": "rich.zenodo.description-observed.v1",
            "A1": "rich.zenodo.access-observed.v1",
            "A2": "rich.zenodo.license-stated.v1",
            "A3": "rich.zenodo.license-stated.v1",
            "E1": "rich.zenodo.related-identifiers-observed.v1",
            "E2": "rich.zenodo.related-or-supplement-observed.v1",
            "E3": "rich.zenodo.grants-observed.v1",
            "E4": "rich.zenodo.version-observed.v1",
        },
        semantics="observed-presence-or-absence",
    ),
}


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def canonical_sha256(value: Any) -> str:
    payload = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def fixture_for(
    repository_id: str, config: dict[str, Any], signal_ids: list[str]
) -> dict[str, Any]:
    fields: dict[str, dict[str, Any]] = {}
    for signal_id, field in {
        **config["fields"],
        **config["not_evaluable"],
    }.items():
        semantics = (
            "provenance-rejected-not-evaluable"
            if signal_id in config["not_evaluable"]
            else config["semantics_by_signal"].get(
                signal_id, config["semantics"]
            )
        )
        binding = fields.setdefault(
            field,
            {"signals": [], "evaluation_semantics": semantics},
        )
        binding["signals"].append(signal_id)
    supported = config["supported"]
    not_evaluable = list(config["not_evaluable"])
    unsupported = [
        signal_id
        for signal_id in signal_ids
        if signal_id not in supported and signal_id not in not_evaluable
    ]
    return {
        "$schema": FIXTURE_SCHEMA_URL,
        "fixture_version": "1.0.0",
        "fixture_kind": "audited-repository-capability-projection",
        "source_kind": "rich re-harvest",
        "source_snapshot_ref": SOURCE_SNAPSHOT_REF,
        "score_release": SCORE_RELEASE,
        "rubric_version": RUBRIC_VERSION,
        "repository": repository_id,
        "database_label": config["database_label"],
        "production_record_count": config["production_records"],
        "record_id_key": "production records.id",
        "snapshot_present": config["snapshot_present"],
        "captured_signal_ids": supported,
        "not_evaluable_signal_ids": not_evaluable,
        "unsupported_signal_ids": unsupported,
        "fields": fields,
        "membership_missing_record_count": config["membership_missing"],
        "membership_missing_terminal_state": "unsupported",
        "provenance": {
            "implementation_commit": IMPLEMENTATION_COMMIT,
            "scorer_url": SCORER_URL,
            "supported_sets_url": SUPPORTED_SETS_URL,
            "capability_evidence_url": config["capability_url"],
        },
    }


def mapping_digest(pledge: dict[str, Any]) -> str:
    projection = {
        "adapter_id": pledge["adapter"]["id"],
        "adapter_version": pledge["adapter"]["version"],
        "repository_id": pledge["repository"]["id"],
        "signals": {
            signal_id: {
                key: mapping[key]
                for key in ("field", "provenance", "rule", "support_status")
            }
            for signal_id, mapping in pledge["signals"].items()
        },
    }
    return canonical_sha256(projection)


def signal_mapping(
    repository_id: str,
    config: dict[str, Any],
    signal_id: str,
    official_documentation_url: str,
) -> dict[str, Any]:
    fixture_url = (
        REGISTRY_RAW + f"fixtures/v2.0.0-beta.1/{repository_id}.json"
    )
    if signal_id in config["supported"]:
        field = config["fields"][signal_id]
        return {
            "supported": True,
            "support_status": "supported",
            "provenance": "mixed",
            "field": field,
            "rule": config["rules"][signal_id],
            "evidence": [
                {
                    "kind": "api_documentation",
                    "url": official_documentation_url,
                    "summary": f"The official repository interface documents the native metadata harvested into {field}.",
                },
                {
                    "kind": "adapter_contract",
                    "url": SCORER_URL,
                    "summary": f"The commit-pinned production scorer maps {field} to {signal_id} with the declared terminal-state semantics.",
                },
                {
                    "kind": "source_fixture",
                    "url": fixture_url,
                    "summary": f"The registry capability projection binds {signal_id} to {field} for the frozen rich re-harvest.",
                },
            ],
            "notes": (
                "Missing membership in the rich harvest is handled at the record boundary as all-zero unsupported; it does not change this repository capability."
                if config["membership_missing"]
                else "Record-level missing and observed-absence semantics follow the commit-pinned scorer."
            ),
        }
    if signal_id in config["not_evaluable"]:
        field = config["not_evaluable"][signal_id]
        reason = {
            "S1": "The field was an importer default and does not establish geographic coverage.",
            "S3": "The field tracks creator/author presence rather than the required contributor-role evidence.",
            "E4": "The field was an importer default and does not establish source-native version identity.",
        }[signal_id]
        return {
            "supported": False,
            "support_status": "not_evaluable",
            "provenance": "system",
            "field": field,
            "rule": None,
            "evidence": [
                {
                    "kind": "sample_audit",
                    "url": AUDIT_URL,
                    "summary": reason,
                },
                {
                    "kind": "adapter_contract",
                    "url": SCORER_URL,
                    "summary": f"The production scorer explicitly assigns {signal_id} not_evaluable for OpenAIRE.",
                },
                {
                    "kind": "source_fixture",
                    "url": fixture_url,
                    "summary": f"The capability projection records {field} as provenance-rejected evidence.",
                },
            ],
            "notes": "No score is inferred from an importer default or semantically mismatched field.",
        }
    notes = (
        "Reusability signals are deliberately deferred to score release 0.4.0."
        if signal_id.startswith("R")
        else (
            "No native snapshot was available for this repository in score release 0.3.0."
            if not config["snapshot_present"]
            else "This signal is outside the audited native supported set."
        )
    )
    return {
        "supported": False,
        "support_status": "unsupported",
        "provenance": "unverified",
        "field": None,
        "rule": None,
        "evidence": [
            {
                "kind": "adapter_contract",
                "url": config["capability_url"],
                "summary": f"The commit-pinned production mapping leaves {signal_id} unsupported under the audited {repository_id} captured set.",
            },
            {
                "kind": "source_fixture",
                "url": fixture_url,
                "summary": f"The frozen capability projection assigns {signal_id} the unsupported terminal mapping.",
            },
        ],
        "notes": notes,
    }


def pledge_for(
    repository_id: str,
    prior: dict[str, Any],
    config: dict[str, Any],
    fixture: dict[str, Any],
    fixture_schema_sha256: str,
    signal_ids: list[str],
) -> dict[str, Any]:
    repository = json.loads(json.dumps(prior["repository"]))
    official_url = config["official_documentation_url"]
    if not official_url:
        official_url = repository["api"].get("documentation_url")
    if not official_url:
        official_url = repository["url"]
    elif config["official_documentation_url"]:
        repository["api"]["documentation_url"] = official_url
    signals = {
        signal_id: signal_mapping(
            repository_id, config, signal_id, official_url
        )
        for signal_id in signal_ids
    }
    membership_note = (
        f"Exactly {config['membership_missing']:,} frozen production record IDs are absent from the current rich harvest membership and receive an all-zero record-level unsupported result."
        if config["membership_missing"]
        else (
            "Every frozen production record ID has a native membership match."
            if config["snapshot_present"]
            else "No native snapshot was available; record-level results use the explicit unsupported terminal state."
        )
    )
    pledge = {
        "$schema": PLEDGE_SCHEMA_URL,
        "pledge_version": RUBRIC_VERSION,
        "status": "community_assessed",
        "contract": prior["contract"],
        "repository": repository,
        "adapter": {
            "id": f"sharescore.records.{repository_id}",
            "version": "2.0.0",
            "snapshot_scope": "rich-reharvest-2026-07-15",
            "source_schema": {
                "url": FIXTURE_SCHEMA_URL,
                "sha256": fixture_schema_sha256,
            },
            "fixture": {
                "url": REGISTRY_RAW
                + f"fixtures/v2.0.0-beta.1/{repository_id}.json",
                "sha256": canonical_sha256(fixture),
            },
            "mapping_digest": {
                "algorithm": "sha256",
                "canonicalization": "json-sort-keys-v1",
                "value": "0" * 64,
            },
        },
        "metadata": {
            "created_on": prior["metadata"]["created_on"],
            "updated_on": "2026-07-16",
            "maintainer": prior["metadata"]["maintainer"],
            "notes": [
                "This community assessment is bound to the production-keyed rich re-harvest for ShareScore score release 0.3.0; it is not repository attestation.",
                f"The executable mapping is pinned to share-implementation commit {IMPLEMENTATION_COMMIT}.",
                membership_note,
                "Repository capability and per-record terminal state are separate: a missing native membership never fabricates evidence or lowers the audited capability ceiling.",
                "R1-R5 remain unsupported in 0.3.0 and are reserved for the separately versioned 0.4.0 file-evidence release.",
            ],
        },
        "attestation": prior["attestation"],
        "signals": signals,
        "ceiling": {
            "denominator": 25,
            "points_per_signal": 4,
            "supported_signal_ids": config["supported"],
            "supported_signal_count": len(config["supported"]),
            "max_possible_score": len(config["supported"]) * 4,
            "calculation": "supported_signal_count * 4",
            "verified": True,
        },
    }
    pledge["adapter"]["mapping_digest"]["value"] = mapping_digest(pledge)
    return pledge


def update_migration() -> None:
    migration = read_json(MIGRATION_PATH)
    migration["registry_version"] = REGISTRY_VERSION
    migration["score_release"] = SCORE_RELEASE
    migration["source_kind"] = "rich re-harvest"
    migration["status"] = "native_rich_reharvest_mapped"
    migration["as_of"] = "2026-07-16"
    migration["baseline"]["scope"] = (
        "Exact frozen production records.id universe mapped against the audited rich re-harvest for score release 0.3.0. Repository capability ceilings are distinct from record-level membership misses."
    )
    migration["summary"]["membership_missing_records"] = sum(
        config["membership_missing"] for config in REPOSITORIES.values()
    )
    migration["summary"]["membership_missing_terminal_state"] = "unsupported"
    for item in migration["repositories"]:
        config = REPOSITORIES[item["repository"]]
        supported = ", ".join(config["supported"]) or "none"
        membership_note = (
            f"Native-membership misses: {config['membership_missing']}; those records are all-zero unsupported."
            if config["membership_missing"]
            else (
                "All frozen production record IDs matched native membership."
                if config["snapshot_present"]
                else "No native snapshot was available; records are unsupported."
            )
        )
        item["notes"] = (
            f"Rich re-harvest mapping supports {supported}; ceiling "
            f"{len(config['supported']) * 4}. "
            f"{membership_note} No repository attestation is asserted."
        )
    write_json(MIGRATION_PATH, migration)


def main() -> int:
    manifest = read_json(ROOT / "contracts" / "share-rubric-2.0.0-beta.1.json")
    signal_ids = [
        signal["id"]
        for bucket in manifest["contract"]["buckets"]
        for signal in bucket["signals"]
    ]
    fixture_schema = read_json(FIXTURE_SCHEMA_PATH)
    fixture_schema_sha256 = canonical_sha256(fixture_schema)
    prior_pledges = {
        path.stem: read_json(path) for path in PLEDGE_DIR.glob("*.json")
    }
    if set(prior_pledges) != set(REPOSITORIES):
        raise RuntimeError("repository inventory moved")

    fixtures: dict[str, dict[str, Any]] = {}
    for repository_id, config in REPOSITORIES.items():
        fixture = fixture_for(repository_id, config, signal_ids)
        fixtures[repository_id] = fixture
        write_json(FIXTURE_DIR / f"{repository_id}.json", fixture)

    for repository_id, config in REPOSITORIES.items():
        pledge = pledge_for(
            repository_id,
            prior_pledges[repository_id],
            config,
            fixtures[repository_id],
            fixture_schema_sha256,
            signal_ids,
        )
        write_json(PLEDGE_DIR / f"{repository_id}.json", pledge)

    update_migration()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
