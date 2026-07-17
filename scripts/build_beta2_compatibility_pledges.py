#!/usr/bin/env python3
"""Build registry 0.6.0 SHARE 2.0 beta.2 compatibility pledges.

The beta.2 policy is the medium-broad projection from share-implementation
commit 265c49d3a9d6a991a78b219fe482b0b4c0448e29. This builder reads only
committed contracts and existing beta.1 repository metadata.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
REGISTRY_VERSION = "0.6.0"
RUBRIC_VERSION = "2.0.0-beta.2"
PREVIOUS_RUBRIC_VERSION = "2.0.0-beta.1"
IMPLEMENTATION_COMMIT = "265c49d3a9d6a991a78b219fe482b0b4c0448e29"
IMPLEMENTATION_RAW = (
    "https://raw.githubusercontent.com/ConductScience-Foundation/"
    f"share-implementation/{IMPLEMENTATION_COMMIT}/"
)
REGISTRY_RAW = (
    "https://raw.githubusercontent.com/ConductScience-Foundation/"
    f"share-pledges/v{REGISTRY_VERSION}/"
)

POLICY_PATH = ROOT / "contracts" / "rich-reharvest-policies-2.0.0.json"
RUBRIC_PATH = ROOT / "contracts" / "share-rubric-2.0.0-beta.2.json"
INTERPRETABILITY_PATH = ROOT / "contracts" / "share2-interpretability-map-1.0.0.json"
PLEDGE_DIR = ROOT / "pledges" / "v2.0.0-beta.2"
FIXTURE_DIR = ROOT / "fixtures" / "v2.0.0-beta.2"
PRIOR_PLEDGE_DIR = ROOT / "pledges" / "v2.0.0-beta.1"
SCHEMA_PATH = ROOT / "schema" / "pledge-v2.0.0-beta.2.json"
MIGRATION_PATH = ROOT / "migration" / "share-2.0.0-beta.2-status.json"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def canonical_sha256(value: Any) -> str:
    payload = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def signal_ids(rubric: dict[str, Any]) -> list[str]:
    return [
        signal["id"]
        for bucket in rubric["contract"]["buckets"]
        for signal in bucket["signals"]
    ]


def schema_for(
    ids: list[str],
    rubric: dict[str, Any],
    policy: dict[str, Any],
    interpretability: dict[str, Any],
) -> dict[str, Any]:
    signal_properties = {
        signal_id: {"$ref": "#/$defs/signal_mapping"} for signal_id in ids
    }
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": REGISTRY_RAW + "schema/pledge-v2.0.0-beta.2.json",
        "title": "SHARE 2.0 Beta.2 Compatibility Repository Pledge",
        "description": (
            "Strict beta.2 schema for medium-broad repository mappings. "
            "Supported signals must identify approved beta.2 evidence forms."
        ),
        "type": "object",
        "additionalProperties": False,
        "required": [
            "$schema",
            "pledge_version",
            "status",
            "contract",
            "repository",
            "adapter",
            "metadata",
            "attestation",
            "signals",
            "ceiling",
        ],
        "properties": {
            "$schema": {
                "const": REGISTRY_RAW + "schema/pledge-v2.0.0-beta.2.json"
            },
            "pledge_version": {"const": RUBRIC_VERSION},
            "status": {
                "enum": [
                    "draft",
                    "community_assessed",
                    "repository_attested",
                    "verified",
                    "deprecated",
                ]
            },
            "contract": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "rubric_version",
                    "rubric_status",
                    "manifest_url",
                    "semantic_contract_sha256",
                    "evaluation_signal_id_sha256",
                    "interpretability_map",
                    "policy_contract",
                ],
                "properties": {
                    "rubric_version": {"const": RUBRIC_VERSION},
                    "rubric_status": {
                        "const": rubric["contract"]["status"],
                    },
                    "manifest_url": {
                        "const": REGISTRY_RAW
                        + "contracts/share-rubric-2.0.0-beta.2.json"
                    },
                    "semantic_contract_sha256": {
                        "const": rubric["fingerprints"][
                            "semantic_contract_sha256"
                        ]
                    },
                    "evaluation_signal_id_sha256": {
                        "const": rubric["fingerprints"][
                            "evaluation_signal_id_sha256"
                        ]
                    },
                    "interpretability_map": {
                        "$ref": "#/$defs/digest_bound_resource"
                    },
                    "policy_contract": {
                        "$ref": "#/$defs/digest_bound_resource"
                    },
                },
            },
            "repository": {"$ref": "#/$defs/repository"},
            "adapter": {"$ref": "#/$defs/adapter"},
            "metadata": {"$ref": "#/$defs/metadata"},
            "attestation": {"$ref": "#/$defs/attestation"},
            "signals": {
                "type": "object",
                "additionalProperties": False,
                "required": ids,
                "properties": signal_properties,
            },
            "ceiling": {"$ref": "#/$defs/ceiling"},
        },
        "$defs": {
            "semver": {
                "type": "string",
                "pattern": (
                    "^(0|[1-9]\\d*)\\.(0|[1-9]\\d*)\\."
                    "(0|[1-9]\\d*)(?:-[0-9A-Za-z-]+"
                    "(?:\\.[0-9A-Za-z-]+)*)?$"
                ),
            },
            "https_uri": {"type": "string", "pattern": "^https://[^\\s]+$"},
            "iso_date": {"type": "string", "pattern": "^\\d{4}-\\d{2}-\\d{2}$"},
            "sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
            "digest_bound_resource": {
                "type": "object",
                "additionalProperties": False,
                "required": ["url", "sha256"],
                "properties": {
                    "url": {"$ref": "#/$defs/https_uri"},
                    "sha256": {"$ref": "#/$defs/sha256"},
                },
            },
            "repository": {
                "type": "object",
                "additionalProperties": False,
                "required": ["id", "name", "url", "operator", "api"],
                "properties": {
                    "id": {
                        "type": "string",
                        "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$",
                    },
                    "name": {"type": "string", "minLength": 1},
                    "url": {"$ref": "#/$defs/https_uri"},
                    "operator": {"type": "string", "minLength": 1},
                    "api": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["base_url", "documentation_url"],
                        "properties": {
                            "base_url": {
                                "type": ["string", "null"],
                                "pattern": "^https://",
                            },
                            "documentation_url": {
                                "type": ["string", "null"],
                                "pattern": "^https://",
                            },
                        },
                    },
                },
            },
            "adapter": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "id",
                    "version",
                    "snapshot_scope",
                    "source_profile",
                    "scorer_profile",
                    "policy_contract",
                    "interpretability_map",
                    "evidence_schema",
                    "fixture",
                    "mapping_digest",
                ],
                "properties": {
                    "id": {
                        "type": "string",
                        "pattern": "^sharescore\\.records\\.[a-z0-9]+(?:-[a-z0-9]+)*$",
                    },
                    "version": {"$ref": "#/$defs/semver"},
                    "snapshot_scope": {
                        "const": policy["eligibility"]["snapshot_ref"]
                    },
                    "source_profile": {"type": "string", "minLength": 1},
                    "scorer_profile": {"type": "string", "minLength": 1},
                    "policy_contract": {
                        "$ref": "#/$defs/digest_bound_resource"
                    },
                    "interpretability_map": {
                        "$ref": "#/$defs/digest_bound_resource"
                    },
                    "evidence_schema": {
                        "$ref": "#/$defs/digest_bound_resource"
                    },
                    "fixture": {"$ref": "#/$defs/digest_bound_resource"},
                    "mapping_digest": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["algorithm", "canonicalization", "value"],
                        "properties": {
                            "algorithm": {"const": "sha256"},
                            "canonicalization": {"const": "json-sort-keys-v1"},
                            "value": {"$ref": "#/$defs/sha256"},
                        },
                    },
                },
            },
            "metadata": {
                "type": "object",
                "additionalProperties": False,
                "required": ["created_on", "updated_on", "maintainer", "notes"],
                "properties": {
                    "created_on": {"$ref": "#/$defs/iso_date"},
                    "updated_on": {"$ref": "#/$defs/iso_date"},
                    "maintainer": {"type": "string", "minLength": 1},
                    "notes": {
                        "type": "array",
                        "items": {"type": "string", "minLength": 1},
                        "uniqueItems": True,
                    },
                },
            },
            "attestation": {
                "type": "object",
                "additionalProperties": False,
                "required": ["status", "method", "evidence_url", "attested_at"],
                "properties": {
                    "status": {
                        "enum": [
                            "not_requested",
                            "pending",
                            "repository_attested",
                            "independently_verified",
                        ]
                    },
                    "method": {"type": ["string", "null"]},
                    "evidence_url": {"type": ["string", "null"], "pattern": "^https://"},
                    "attested_at": {
                        "type": ["string", "null"],
                        "pattern": "^\\d{4}-\\d{2}-\\d{2}T",
                    },
                },
            },
            "evidence": {
                "type": "object",
                "additionalProperties": False,
                "required": ["kind", "url", "summary"],
                "properties": {
                    "kind": {
                        "enum": [
                            "api_documentation",
                            "metadata_schema",
                            "repository_policy",
                            "repository_attestation",
                            "sample_audit",
                            "migration_note",
                            "source_fixture",
                            "adapter_contract",
                            "interpretability_map",
                            "evidence_contract",
                        ]
                    },
                    "url": {"$ref": "#/$defs/https_uri"},
                    "summary": {"type": "string", "minLength": 1},
                },
            },
            "signal_mapping": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "supported",
                    "support_status",
                    "provenance",
                    "field",
                    "rule",
                    "form_ids",
                    "field_forms",
                    "source_completeness",
                    "decision_input",
                    "evidence_required",
                    "evidence",
                    "notes",
                ],
                "properties": {
                    "supported": {"type": "boolean"},
                    "support_status": {
                        "enum": ["supported", "unsupported", "not_evaluable"]
                    },
                    "provenance": {
                        "enum": ["depositor", "system", "mixed", "unverified"]
                    },
                    "field": {"type": ["string", "null"]},
                    "rule": {"type": ["string", "null"]},
                    "form_ids": {
                        "type": "array",
                        "items": {"type": "string", "minLength": 1},
                        "uniqueItems": True,
                    },
                    "field_forms": {"type": "object"},
                    "source_completeness": {
                        "enum": ["complete", "partial", "unavailable", "unsupported"]
                    },
                    "decision_input": {"type": "string", "minLength": 1},
                    "evidence_required": {"type": "boolean"},
                    "evidence": {
                        "type": "array",
                        "items": {"$ref": "#/$defs/evidence"},
                        "minItems": 1,
                        "uniqueItems": True,
                    },
                    "notes": {"type": "string", "minLength": 1},
                },
                "allOf": [
                    {
                        "if": {
                            "properties": {"supported": {"const": True}},
                            "required": ["supported"],
                        },
                        "then": {
                            "properties": {
                                "support_status": {"const": "supported"},
                                "provenance": {"enum": ["depositor", "mixed"]},
                                "field": {"type": "string", "minLength": 1},
                                "rule": {"type": "string", "minLength": 1},
                                "evidence_required": {"const": True},
                            }
                        },
                    },
                    {
                        "if": {
                            "properties": {"supported": {"const": False}},
                            "required": ["supported"],
                        },
                        "then": {
                            "properties": {
                                "support_status": {
                                    "enum": ["unsupported", "not_evaluable"]
                                },
                                "evidence_required": {"const": False},
                            }
                        },
                    },
                ],
            },
            "ceiling": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "denominator",
                    "points_per_signal",
                    "supported_signal_ids",
                    "supported_signal_count",
                    "max_possible_score",
                    "calculation",
                    "verified",
                ],
                "properties": {
                    "denominator": {"const": 25},
                    "points_per_signal": {"const": 4},
                    "supported_signal_ids": {
                        "type": "array",
                        "items": {"enum": ids},
                        "maxItems": 25,
                        "uniqueItems": True,
                    },
                    "supported_signal_count": {
                        "type": "integer",
                        "minimum": 0,
                        "maximum": 25,
                    },
                    "max_possible_score": {
                        "type": "integer",
                        "minimum": 0,
                        "maximum": 100,
                        "multipleOf": 4,
                    },
                    "calculation": {"const": "supported_signal_count * 4"},
                    "verified": {"type": "boolean"},
                },
            },
        },
    }


def forms_by_signal(interpretability: dict[str, Any]) -> dict[str, set[str]]:
    return {
        rule["signal_id"]: {form["id"] for form in rule["forms"]}
        for rule in interpretability["map"]["rules"]
    }


def source_state(repo_policy: dict[str, Any], signal_id: str) -> str:
    for group in ("metadata", "files"):
        group_policy = repo_policy["source_completeness"][group]
        if signal_id in group_policy["complete_signals"]:
            return group_policy["state"]
    if signal_id.startswith("R"):
        return repo_policy["source_completeness"]["files"]["state"]
    return repo_policy["source_completeness"]["metadata"]["state"]


def mapping_digest(pledge: dict[str, Any]) -> str:
    projection = {
        "adapter_id": pledge["adapter"]["id"],
        "adapter_version": pledge["adapter"]["version"],
        "repository_id": pledge["repository"]["id"],
        "rubric_version": pledge["pledge_version"],
        "signals": {
            signal_id: {
                key: mapping[key]
                for key in (
                    "field",
                    "rule",
                    "support_status",
                    "form_ids",
                    "field_forms",
                    "source_completeness",
                )
            }
            for signal_id, mapping in pledge["signals"].items()
        },
    }
    return canonical_sha256(projection)


def signal_mapping(
    repo_policy: dict[str, Any],
    signal_id: str,
    fixture_url: str,
) -> dict[str, Any]:
    status = (
        "supported"
        if signal_id in repo_policy["supported_signals"]
        else (
            "not_evaluable"
            if signal_id in repo_policy["always_not_evaluable_signals"]
            else "unsupported"
        )
    )
    if status == "supported":
        field_forms = repo_policy["field_map"][signal_id]
        form_ids = sorted({form for forms in field_forms.values() for form in forms})
        fields = sorted(field_forms)
        return {
            "supported": True,
            "support_status": "supported",
            "provenance": "mixed",
            "field": "|".join(fields),
            "rule": repo_policy["rule_map"][signal_id],
            "form_ids": form_ids,
            "field_forms": field_forms,
            "source_completeness": source_state(repo_policy, signal_id),
            "decision_input": repo_policy["decision_input"],
            "evidence_required": True,
            "evidence": [
                {
                    "kind": "adapter_contract",
                    "url": IMPLEMENTATION_RAW
                    + "contracts/rich-reharvest-policies-2.0.0.json",
                    "summary": (
                        f"The beta.2 policy maps {signal_id} to native field "
                        f"{'|'.join(fields)} for this repository."
                    ),
                },
                {
                    "kind": "interpretability_map",
                    "url": IMPLEMENTATION_RAW
                    + "contracts/share2-interpretability-map-1.0.0.json",
                    "summary": (
                        "The mapped form IDs are approved medium-broad "
                        "equivalence forms for this SHARE signal."
                    ),
                },
                {
                    "kind": "source_fixture",
                    "url": fixture_url,
                    "summary": (
                        f"The generated beta.2 fixture records the {signal_id} "
                        "field/form binding and terminal-state partition."
                    ),
                },
            ],
            "notes": (
                "Positive record-level scoring requires a sidecar receipt for "
                "one approved form ID; the repository-level pledge does not "
                "assert that every record is positive."
            ),
        }
    return {
        "supported": False,
        "support_status": status,
        "provenance": "system" if status == "not_evaluable" else "unverified",
        "field": None,
        "rule": None,
        "form_ids": [],
        "field_forms": {},
        "source_completeness": source_state(repo_policy, signal_id),
        "decision_input": repo_policy["decision_input"],
        "evidence_required": False,
        "evidence": [
            {
                "kind": "adapter_contract",
                "url": IMPLEMENTATION_RAW
                + "contracts/rich-reharvest-policies-2.0.0.json",
                "summary": (
                    f"The beta.2 policy assigns {signal_id} to {status} for "
                    f"{repo_policy['adapter_repository_id']}."
                ),
            },
            {
                "kind": "source_fixture",
                "url": fixture_url,
                "summary": (
                    f"The generated beta.2 fixture records {signal_id} as "
                    f"{status} for this repository."
                ),
            },
        ],
        "notes": (
            "The adapter captures a source surface but the SHARE concept is not "
            "evaluable for this repository."
            if status == "not_evaluable"
            else "No approved beta.2 policy mapping is available for this signal."
        ),
    }


def fixture_for(repo_policy: dict[str, Any], ids: list[str]) -> dict[str, Any]:
    unsupported = repo_policy["unsupported_signals"]
    not_evaluable = repo_policy["always_not_evaluable_signals"]
    supported = repo_policy["supported_signals"]
    return {
        "fixture_version": "2.0.0",
        "fixture_kind": "beta2-compatibility-policy-projection",
        "rubric_version": RUBRIC_VERSION,
        "registry_version": REGISTRY_VERSION,
        "score_release": "0.4.0",
        "repository": repo_policy["adapter_repository_id"],
        "database_label": repo_policy["database_label"],
        "eligible_record_count": repo_policy["eligible_record_count"],
        "source_profile": repo_policy["source_profile"],
        "scorer_profile": repo_policy["scorer_profile"],
        "decision_input": repo_policy["decision_input"],
        "source_uri": repo_policy["source_uri"],
        "observed_at": repo_policy["observed_at"],
        "id_col": repo_policy["id_col"],
        "columns": repo_policy["columns"],
        "evidence_harvested": repo_policy["evidence_harvested"],
        "source_evidence_manifest": repo_policy.get("source_evidence_manifest"),
        "source_completeness": repo_policy["source_completeness"],
        "captured_signal_ids": supported,
        "not_evaluable_signal_ids": not_evaluable,
        "unsupported_signal_ids": unsupported,
        "field_map": repo_policy["field_map"],
        "rule_map": repo_policy["rule_map"],
        "binary_signals": repo_policy["binary_signals"],
        "binary_signal_form_map": repo_policy["binary_signal_form_map"],
        "terminal_partition_complete": (
            sorted(supported + not_evaluable + unsupported) == sorted(ids)
        ),
        "provenance": {
            "implementation_commit": IMPLEMENTATION_COMMIT,
            "policy_contract_url": IMPLEMENTATION_RAW
            + "contracts/rich-reharvest-policies-2.0.0.json",
            "interpretability_map_url": IMPLEMENTATION_RAW
            + "contracts/share2-interpretability-map-1.0.0.json",
        },
    }


def pledge_for(
    repo_policy: dict[str, Any],
    prior_pledge: dict[str, Any],
    rubric: dict[str, Any],
    policy: dict[str, Any],
    fixture: dict[str, Any],
    ids: list[str],
) -> dict[str, Any]:
    repo_id = repo_policy["adapter_repository_id"]
    fixture_url = REGISTRY_RAW + f"fixtures/v2.0.0-beta.2/{repo_id}.json"
    fixture_sha = canonical_sha256(fixture)
    policy_url = REGISTRY_RAW + "contracts/rich-reharvest-policies-2.0.0.json"
    map_url = REGISTRY_RAW + "contracts/share2-interpretability-map-1.0.0.json"
    signals = {
        signal_id: signal_mapping(repo_policy, signal_id, fixture_url)
        for signal_id in ids
    }
    pledge = {
        "$schema": REGISTRY_RAW + "schema/pledge-v2.0.0-beta.2.json",
        "pledge_version": RUBRIC_VERSION,
        "status": "community_assessed",
        "contract": {
            "rubric_version": RUBRIC_VERSION,
            "rubric_status": rubric["contract"]["status"],
            "manifest_url": REGISTRY_RAW
            + "contracts/share-rubric-2.0.0-beta.2.json",
            "semantic_contract_sha256": rubric["fingerprints"][
                "semantic_contract_sha256"
            ],
            "evaluation_signal_id_sha256": rubric["fingerprints"][
                "evaluation_signal_id_sha256"
            ],
            "interpretability_map": {
                "url": map_url,
                "sha256": file_sha256(INTERPRETABILITY_PATH),
            },
            "policy_contract": {
                "url": policy_url,
                "sha256": file_sha256(POLICY_PATH),
            },
        },
        "repository": prior_pledge["repository"],
        "adapter": {
            "id": f"sharescore.records.{repo_id}",
            "version": policy["policy_contract"]["implementation_version"],
            "snapshot_scope": policy["eligibility"]["snapshot_ref"],
            "source_profile": repo_policy["source_profile"],
            "scorer_profile": repo_policy["scorer_profile"],
            "policy_contract": {
                "url": policy_url,
                "sha256": file_sha256(POLICY_PATH),
            },
            "interpretability_map": {
                "url": map_url,
                "sha256": file_sha256(INTERPRETABILITY_PATH),
            },
            "evidence_schema": {
                "url": IMPLEMENTATION_RAW
                + "contracts/share-score-evidence-1.0.0.json",
                "sha256": policy["policy_contract"]["evidence_sidecar"][
                    "schema_sha256"
                ],
            },
            "fixture": {
                "url": fixture_url,
                "sha256": fixture_sha,
            },
            "mapping_digest": {
                "algorithm": "sha256",
                "canonicalization": "json-sort-keys-v1",
                "value": "0" * 64,
            },
        },
        "metadata": {
            "created_on": prior_pledge["metadata"]["created_on"],
            "updated_on": "2026-07-17",
            "maintainer": prior_pledge["metadata"]["maintainer"],
            "notes": [
                "This community assessment is bound to SHARE 2.0 beta.2 medium-broad compatibility mapping; it is not repository attestation.",
                f"The executable policy is pinned to share-implementation commit {IMPLEMENTATION_COMMIT}.",
                "Supported signals identify approved evidence form IDs from the beta.2 interpretability map.",
                "Record-level positive scoring still requires a sidecar evidence receipt for the matched form.",
                "Outcome fields such as views, downloads, citations, derivatives, and mentions remain unscored.",
            ],
        },
        "attestation": prior_pledge["attestation"],
        "signals": signals,
        "ceiling": {
            "denominator": 25,
            "points_per_signal": 4,
            "supported_signal_ids": repo_policy["supported_signals"],
            "supported_signal_count": len(repo_policy["supported_signals"]),
            "max_possible_score": repo_policy["support_ceiling"],
            "calculation": "supported_signal_count * 4",
            "verified": True,
        },
    }
    pledge["adapter"]["mapping_digest"]["value"] = mapping_digest(pledge)
    return pledge


def migration_for(policy: dict[str, Any]) -> dict[str, Any]:
    repos = []
    for repo_policy in policy["repositories"]:
        repo_id = repo_policy["adapter_repository_id"]
        repos.append(
            {
                "repository": repo_id,
                "database_label": repo_policy["database_label"],
                "eligible_record_count": repo_policy["eligible_record_count"],
                "v2_pledge": f"pledges/v2.0.0-beta.2/{repo_id}.json",
                "v2_fixture": f"fixtures/v2.0.0-beta.2/{repo_id}.json",
                "supported_signal_count": len(repo_policy["supported_signals"]),
                "support_ceiling": repo_policy["support_ceiling"],
                "not_evaluable_signals": repo_policy[
                    "always_not_evaluable_signals"
                ],
                "unsupported_signal_count": len(repo_policy["unsupported_signals"]),
                "source_profile": repo_policy["source_profile"],
                "scorer_profile": repo_policy["scorer_profile"],
                "evidence_harvested": repo_policy["evidence_harvested"],
            }
        )
    return {
        "registry_version": REGISTRY_VERSION,
        "rubric_version": RUBRIC_VERSION,
        "previous_registry_version": "0.5.0",
        "previous_rubric_version": PREVIOUS_RUBRIC_VERSION,
        "status": "beta2_compatibility_mapped",
        "as_of": "2026-07-17",
        "score_release": policy["policy_contract"]["score_release_version"],
        "implementation_version": policy["policy_contract"][
            "implementation_version"
        ],
        "implementation_commit": IMPLEMENTATION_COMMIT,
        "semantic_policy_sha256": policy["fingerprints"][
            "semantic_policy_sha256"
        ],
        "interpretability_map": policy["policy_contract"][
            "interpretability_map"
        ],
        "baseline": policy["eligibility"],
        "summary": {
            "repository_labels": len(repos),
            "supported_signal_instances": sum(
                item["supported_signal_count"] for item in repos
            ),
            "not_evaluable_signal_instances": sum(
                len(item["not_evaluable_signals"]) for item in repos
            ),
            "unsupported_signal_instances": sum(
                item["unsupported_signal_count"] for item in repos
            ),
            "outcome_fields_unscored": policy["global_policy"][
                "outcome_fields_never_scored"
            ],
        },
        "repositories": repos,
    }


def main() -> int:
    rubric = read_json(RUBRIC_PATH)
    policy = read_json(POLICY_PATH)
    interpretability = read_json(INTERPRETABILITY_PATH)
    ids = signal_ids(rubric)
    approved_forms = forms_by_signal(interpretability)
    prior_pledges = {
        path.stem: read_json(path) for path in sorted(PRIOR_PLEDGE_DIR.glob("*.json"))
    }
    policy_repos = {
        item["adapter_repository_id"]: item for item in policy["repositories"]
    }
    if set(policy_repos) != set(prior_pledges):
        raise RuntimeError("beta.2 policy and beta.1 repository inventory differ")
    for repo_id, repo_policy in policy_repos.items():
        if sorted(
            repo_policy["supported_signals"]
            + repo_policy["always_not_evaluable_signals"]
            + repo_policy["unsupported_signals"]
        ) != sorted(ids):
            raise RuntimeError(f"{repo_id} terminal partition is incomplete")
        for signal_id, field_map in repo_policy["field_map"].items():
            for forms in field_map.values():
                unknown = set(forms) - approved_forms[signal_id]
                if unknown:
                    raise RuntimeError(
                        f"{repo_id} {signal_id} has unapproved forms: {unknown}"
                    )

    write_json(SCHEMA_PATH, schema_for(ids, rubric, policy, interpretability))
    fixtures: dict[str, dict[str, Any]] = {}
    for repo_id, repo_policy in policy_repos.items():
        fixture = fixture_for(repo_policy, ids)
        fixtures[repo_id] = fixture
        write_json(FIXTURE_DIR / f"{repo_id}.json", fixture)

    for repo_id, repo_policy in policy_repos.items():
        pledge = pledge_for(
            repo_policy,
            prior_pledges[repo_id],
            rubric,
            policy,
            fixtures[repo_id],
            ids,
        )
        write_json(PLEDGE_DIR / f"{repo_id}.json", pledge)

    write_json(MIGRATION_PATH, migration_for(policy))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
