from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
import re
import unittest
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "contracts" / "share-rubric-2.0.0-beta.1.json"
SCHEMA_PATH = ROOT / "schema" / "pledge-v2.0.0-beta.1.json"
EXAMPLE_PATH = ROOT / "examples" / "pledge-v2.0.0-beta.1.json"
MIGRATION_PATH = ROOT / "migration" / "share-2.0.0-beta.1-status.json"

EXPECTED_MANIFEST_FILE_SHA256 = (
    "18a10ca798eacf502519933a08c68ab35457e301580b855471862816c47f638b"
)
EXPECTED_SEMANTIC_SHA256 = (
    "f0560741d2014d541a6a5f322985613e92b5c997d4128145f64c7b915e9438a8"
)
EXPECTED_SIGNAL_FINGERPRINT = (
    "2d71498895ccafbca8bcb80122f165222f9b7baa4809a41cf0903d099a29e012"
)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_text_sha256(path: Path) -> str:
    """Hash tracked text independently of the checkout's line endings."""
    payload = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(payload).hexdigest()


def signal_ids(manifest: dict[str, Any]) -> list[str]:
    return [
        signal["id"]
        for bucket in manifest["contract"]["buckets"]
        for signal in bucket["signals"]
    ]


def _resolve_ref(root_schema: dict[str, Any], ref: str) -> dict[str, Any]:
    if not ref.startswith("#/"):
        raise AssertionError(f"only local schema references are supported: {ref}")
    value: Any = root_schema
    for part in ref[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        value = value[part]
    if not isinstance(value, dict):
        raise AssertionError(f"schema reference is not an object: {ref}")
    return value


def _matches_type(instance: Any, expected: str) -> bool:
    if expected == "null":
        return instance is None
    if expected == "object":
        return isinstance(instance, dict)
    if expected == "array":
        return isinstance(instance, list)
    if expected == "string":
        return isinstance(instance, str)
    if expected == "boolean":
        return isinstance(instance, bool)
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    raise AssertionError(f"unsupported schema type in test validator: {expected}")


def schema_errors(
    instance: Any,
    schema: dict[str, Any],
    root_schema: dict[str, Any],
    path: str = "$",
) -> list[str]:
    """Validate the JSON Schema keywords used by this repository.

    The registry intentionally uses a dependency-free, auditable subset of JSON
    Schema. This helper is not advertised as a general JSON Schema engine.
    """

    if "$ref" in schema:
        return schema_errors(instance, _resolve_ref(root_schema, schema["$ref"]), root_schema, path)

    errors: list[str] = []

    for child_schema in schema.get("allOf", []):
        errors.extend(schema_errors(instance, child_schema, root_schema, path))

    conditional = schema.get("if")
    if conditional is not None:
        branch = "then" if not schema_errors(instance, conditional, root_schema, path) else "else"
        if branch in schema:
            errors.extend(schema_errors(instance, schema[branch], root_schema, path))

    expected_type = schema.get("type")
    if expected_type is not None:
        expected_types = expected_type if isinstance(expected_type, list) else [expected_type]
        if not any(_matches_type(instance, item) for item in expected_types):
            return [f"{path}: expected type {expected_types}, got {type(instance).__name__}"]

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: expected constant {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: {instance!r} is not in the allowed values")

    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{path}: string is shorter than minLength")
        pattern = schema.get("pattern")
        if pattern and re.search(pattern, instance) is None:
            errors.append(f"{path}: value does not match {pattern!r}")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: value is below minimum")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: value is above maximum")
        multiple = schema.get("multipleOf")
        if multiple is not None and instance % multiple != 0:
            errors.append(f"{path}: value is not a multiple of {multiple}")

    if isinstance(instance, dict):
        required = schema.get("required", [])
        for key in required:
            if key not in instance:
                errors.append(f"{path}: missing required property {key!r}")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in instance:
                if key not in properties:
                    errors.append(f"{path}: additional property {key!r} is not allowed")
        for key, value in instance.items():
            child_schema = properties.get(key)
            if child_schema is not None:
                errors.extend(
                    schema_errors(value, child_schema, root_schema, f"{path}.{key}")
                )

    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"{path}: array has too few items")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{path}: array has too many items")
        if schema.get("uniqueItems"):
            canonical = [
                json.dumps(item, sort_keys=True, separators=(",", ":"))
                for item in instance
            ]
            if len(canonical) != len(set(canonical)):
                errors.append(f"{path}: array items are not unique")
        item_schema = schema.get("items")
        if item_schema is not None:
            for index, item in enumerate(instance):
                errors.extend(
                    schema_errors(item, item_schema, root_schema, f"{path}[{index}]")
                )

    return errors


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = load_json(MANIFEST_PATH)
        cls.schema = load_json(SCHEMA_PATH)
        cls.example = load_json(EXAMPLE_PATH)
        cls.migration = load_json(MIGRATION_PATH)
        cls.signal_ids = signal_ids(cls.manifest)

    def assert_schema_valid(self, instance: Any) -> None:
        errors = schema_errors(instance, self.schema, self.schema)
        self.assertEqual([], errors, "\n".join(errors))

    def test_every_committed_json_file_parses(self) -> None:
        for path in ROOT.rglob("*.json"):
            with self.subTest(path=path.relative_to(ROOT)):
                load_json(path)

    def test_contract_copy_has_exact_source_hash(self) -> None:
        self.assertEqual(EXPECTED_MANIFEST_FILE_SHA256, sha256(MANIFEST_PATH))
        self.assertEqual("2.0.0-beta.1", self.manifest["contract"]["version"])
        self.assertEqual("validated_candidate", self.manifest["contract"]["status"])
        self.assertFalse(self.manifest["contract"]["adopted"])
        self.assertFalse(self.manifest["contract"]["live"])
        self.assertEqual(
            EXPECTED_SEMANTIC_SHA256,
            self.manifest["fingerprints"]["semantic_contract_sha256"],
        )
        self.assertEqual(
            EXPECTED_SIGNAL_FINGERPRINT,
            self.manifest["fingerprints"]["evaluation_signal_id_sha256"],
        )

    def test_contract_is_exact_fixed_25_signal_shape(self) -> None:
        self.assertEqual(25, len(self.signal_ids))
        self.assertEqual(25, len(set(self.signal_ids)))
        self.assertEqual(25, self.manifest["contract"]["denominator"])
        self.assertEqual(4, self.manifest["contract"]["points_per_signal"])
        self.assertEqual(0, self.manifest["contract"]["unsupported_signal_scores"])
        self.assertEqual(0, self.manifest["contract"]["non_evaluable_signal_scores"])
        for bucket in self.manifest["contract"]["buckets"]:
            self.assertEqual(5, len(bucket["signals"]), bucket["id"])

    def test_schema_requires_exact_contract_signal_set(self) -> None:
        signal_schema = self.schema["properties"]["signals"]
        self.assertFalse(signal_schema["additionalProperties"])
        self.assertEqual(self.signal_ids, signal_schema["required"])
        self.assertEqual(set(self.signal_ids), set(signal_schema["properties"]))
        self.assertFalse(self.schema["additionalProperties"])
        self.assertFalse(self.schema["$defs"]["signal_mapping"]["additionalProperties"])

    def test_beta_example_validates_against_schema(self) -> None:
        self.assert_schema_valid(self.example)

    def test_schema_rejects_invalid_semver_missing_evidence_and_extra_fields(self) -> None:
        invalid_semver = copy.deepcopy(self.example)
        invalid_semver["pledge_version"] = "2.0"
        self.assertTrue(schema_errors(invalid_semver, self.schema, self.schema))

        missing_evidence = copy.deepcopy(self.example)
        missing_evidence["signals"]["R1"].pop("evidence")
        self.assertTrue(schema_errors(missing_evidence, self.schema, self.schema))

        extra_field = copy.deepcopy(self.example)
        extra_field["signals"]["R1"]["assumed"] = True
        self.assertTrue(schema_errors(extra_field, self.schema, self.schema))

        unsupported_provenance = copy.deepcopy(self.example)
        unsupported_provenance["signals"]["R1"]["provenance"] = "unverified"
        self.assertTrue(
            schema_errors(unsupported_provenance, self.schema, self.schema)
        )

        empty_rule = copy.deepcopy(self.example)
        empty_rule["signals"]["R1"]["rule"] = ""
        self.assertTrue(schema_errors(empty_rule, self.schema, self.schema))

        system_generated = copy.deepcopy(self.example)
        system_generated["signals"]["R1"]["provenance"] = "system"
        self.assertTrue(schema_errors(system_generated, self.schema, self.schema))

    def test_example_contract_identity_and_ceiling_are_consistent(self) -> None:
        contract = self.example["contract"]
        self.assertEqual(self.manifest["contract"]["version"], contract["rubric_version"])
        self.assertEqual(self.manifest["contract"]["status"], contract["rubric_status"])
        self.assertEqual(EXPECTED_SEMANTIC_SHA256, contract["semantic_contract_sha256"])
        self.assertEqual(
            EXPECTED_SIGNAL_FINGERPRINT, contract["evaluation_signal_id_sha256"]
        )

        supported = [
            signal_id
            for signal_id, mapping in self.example["signals"].items()
            if mapping["supported"]
        ]
        ceiling = self.example["ceiling"]
        self.assertEqual(supported, ceiling["supported_signal_ids"])
        self.assertEqual(len(supported), ceiling["supported_signal_count"])
        self.assertEqual(len(supported) * 4, ceiling["max_possible_score"])
        self.assertEqual(25, ceiling["denominator"])
        self.assertEqual(4, ceiling["points_per_signal"])
        self.assertFalse(ceiling["verified"])

    def test_per_signal_support_provenance_and_evidence_rules(self) -> None:
        self.assertEqual(set(self.signal_ids), set(self.example["signals"]))
        for signal_id, mapping in self.example["signals"].items():
            with self.subTest(signal_id=signal_id):
                self.assertTrue(mapping["evidence"])
                if mapping["supported"]:
                    self.assertIn(mapping["provenance"], {"depositor", "mixed"})
                    self.assertTrue(mapping["field"])
                    self.assertTrue(mapping["rule"])
                if mapping["provenance"] == "system":
                    self.assertFalse(mapping["supported"])

    def test_migration_inventory_preserves_legacy_files_and_claims_no_completion(self) -> None:
        self.assertEqual("0.2.0", self.migration["registry_version"])
        self.assertEqual("2.0.0-beta.1", self.migration["rubric_version"])
        self.assertEqual("validated_candidate", self.migration["rubric_status"])
        self.assertEqual(EXPECTED_SEMANTIC_SHA256, self.migration["semantic_contract_sha256"])
        self.assertEqual("not_complete", self.migration["status"])
        self.assertEqual(0, self.migration["summary"]["beta_pledges"])
        self.assertEqual(0, self.migration["summary"]["fully_reconciled"])

        artifacts = self.migration["legacy_artifacts"]
        for artifact in artifacts.values():
            with self.subTest(path=artifact["path"]):
                self.assertEqual(
                    artifact["sha256"],
                    canonical_text_sha256(ROOT / artifact["path"]),
                )

        inventory_paths = set()
        for repository in self.migration["repositories"]:
            path = ROOT / repository["legacy_path"]
            inventory_paths.add(path)
            with self.subTest(repository=repository["repository"]):
                self.assertEqual(
                    repository["legacy_sha256"], canonical_text_sha256(path)
                )
                pledge = load_json(path)
                self.assertEqual(
                    repository["legacy_signal_count"], len(pledge["signals"])
                )
                self.assertEqual(
                    repository["legacy_claimed_supported"],
                    pledge["signal_summary"]["supported"],
                )
                self.assertEqual("not_started", repository["v2_status"])
                self.assertIsNone(repository["v2_pledge"])

        self.assertEqual(set((ROOT / "pledges").glob("*.json")), inventory_paths)

    def test_registry_version_has_changelog_entry(self) -> None:
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertEqual("0.2.0", version)
        self.assertIn("## [0.2.0] - 2026-07-13", changelog)


if __name__ == "__main__":
    unittest.main()
