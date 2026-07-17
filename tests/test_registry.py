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
RICH_SCHEMA_PATH = ROOT / "schema" / "rich-reharvest-mapping-fixture-v1.json"
EXAMPLE_PATH = ROOT / "examples" / "pledge-v2.0.0-beta.1.json"
MIGRATION_PATH = ROOT / "migration" / "share-2.0.0-beta.1-status.json"
PLEDGE_DIR = ROOT / "pledges" / "v2.0.0-beta.1"
FIXTURE_DIR = ROOT / "fixtures" / "v2.0.0-beta.1"
OPENAIRE_RECEIPT_PATH = (
    ROOT
    / "receipts"
    / "v2.0.0-beta.1"
    / "openaire-adapter-1.1.0.json"
)
RELEASE_TAG = "v0.5.0"
RELEASE_RAW_PREFIX = (
    "https://raw.githubusercontent.com/ConductScience-Foundation/"
    f"share-pledges/{RELEASE_TAG}/"
)
OPENAIRE_RECEIPT_URL = (
    "https://raw.githubusercontent.com/ConductScience-Foundation/"
    "share-pledges/v0.4.0/receipts/v2.0.0-beta.1/"
    "openaire-adapter-1.1.0.json"
)

EXPECTED_MANIFEST_FILE_SHA256 = (
    "18a10ca798eacf502519933a08c68ab35457e301580b855471862816c47f638b"
)
EXPECTED_SEMANTIC_SHA256 = (
    "f0560741d2014d541a6a5f322985613e92b5c997d4128145f64c7b915e9438a8"
)
EXPECTED_SIGNAL_FINGERPRINT = (
    "2d71498895ccafbca8bcb80122f165222f9b7baa4809a41cf0903d099a29e012"
)
EXPECTED_RICH_SCHEMA_SHA256 = (
    "1154432fc57edf9da8705cdf79bf5f549105d3fd7a0399e526f4ed1f461fc03e"
)
EXPECTED_OPENAIRE_RECEIPT_SHA256 = (
    "2acb754b9386c3d17f662d18266f780b048283910c0e87a9870653f24b76ce0b"
)
EXPECTED_CEILINGS = {
    "clinicaltrials": 40,
    "dryad": 52,
    "edi": 68,
    "figshare": 0,
    "geo": 28,
    "nasa": 28,
    "openaire": 24,
    "openneuro": 44,
    "osf": 0,
    "sra": 28,
    "zenodo": 56,
}
EXPECTED_MAPPING_DIGESTS = {
    "clinicaltrials": "e1125d4828ebf3528494b99c3a8ca022dc5a6a9edf28dfc6030285060eb4cd13",
    "dryad": "bcae42a040293adc1ebe61379cfee0fc2a4d07d10dd88ac56060aca9fa29ccaa",
    "edi": "afdde9c462b26a9dee0740691a8f864182d6c7bd7c1f59bcceba5f7c1ccdc2ef",
    "figshare": "e9e20e27ebfef7946bb4cb8edd069502a6a3dbee4d0438f4d7f24feb4cdce7a6",
    "geo": "25ddb897d412b9510aa8c35bf221466db23687888c33a2165a24166a44a16d98",
    "nasa": "09a8ad6d369b7395a9d88998b067f7fd887a65dccf33559b448d78f039557af7",
    "openaire": "db9afa08d416362858a8b9b741af20dc16161a59a8c9c283e680c6e20fe64714",
    "openneuro": "39f0d7330b5f653985e1dc1849743175036bc26d77677ce0f6a97f9c5eb631c6",
    "osf": "7b91ff04d7a0a2866e152a784926af2f807ac4f59be99f4add6379db8c1c1e25",
    "sra": "742d0f7367bf2c93d3ae56a3c96add7774f23352768be829aa130131a29361c7",
    "zenodo": "17bbc9b2deb94efe1f43af6215b7e277ad1651724ef42c9664a1b75607c2f669",
}
EXPECTED_SUPPORTED_MAPPINGS = {
    "clinicaltrials": {
        "S1": ("geographic", "rich.geographic.present.v1"),
        "S2": ("temporal", "rich.temporal.present.v1"),
        "S4": ("subjects", "rich.subjects.present.v1"),
        "S5": ("ethics", "rich.ethics.present.v1"),
        "H1": ("methods", "rich.methods.present.v1"),
        "H4": ("references", "rich.references.present.v1"),
        "H5": ("description", "rich.description.present.v1"),
        "A1": ("access_status", "rich.access-status.present.v1"),
        "E1": ("related_publication", "rich.related-publication.present.v1"),
        "E3": ("funding", "rich.funding.present.v1"),
    },
    "dryad": {
        "S1": ("geographic", "rich.geographic.present.v1"),
        "S3": ("contributors", "rich.contributors.present.v1"),
        "S4": ("subjects", "rich.subjects.present.v1"),
        "H2": ("contributor_orcid", "rich.contributor-orcid.present.v1"),
        "H3": ("org_pid", "rich.organization-pid.present.v1"),
        "H4": ("references", "rich.references.present.v1"),
        "H5": ("description", "rich.description.present.v1"),
        "A1": ("access_status", "rich.access-status.present.v1"),
        "A2": ("license", "rich.license.present.v1"),
        "A3": ("license", "rich.license.present.v1"),
        "E1": ("related_publication", "rich.related-publication.present.v1"),
        "E2": ("related_data", "rich.related-data.present.v1"),
        "E3": ("funding", "rich.funding.present.v1"),
    },
    "edi": {
        **{
            signal_id: (signal_id, f"rich.edi.flag-{signal_id.lower()}.v1")
            for signal_id in (
                "S1", "S2", "S3", "S4", "S5", "H1", "H2", "H3",
                "H4", "H5", "A1", "A2", "A3", "A5", "E2", "E3", "E4",
            )
        },
    },
    "figshare": {},
    "geo": {
        "S2": ("temporal", "rich.temporal.present.v1"),
        "S4": ("subjects", "rich.subjects.present.v1"),
        "H4": ("references", "rich.references.present.v1"),
        "H5": ("description", "rich.description.present.v1"),
        "A5": ("formats", "rich.formats.present.v1"),
        "E1": ("related_publication", "rich.related-publication.present.v1"),
        "E2": ("related_data", "rich.related-data.present.v1"),
    },
    "nasa": {
        "S1": ("geographic", "rich.geographic.present.v1"),
        "S4": ("subjects", "rich.subjects.present.v1"),
        "H5": ("description", "rich.description.present.v1"),
        "A1": ("access_status", "rich.access-status.present.v1"),
        "A2": ("license", "rich.license.present.v1"),
        "A3": ("license", "rich.license.present.v1"),
        "A5": ("formats", "rich.formats.present.v1"),
    },
    "openaire": {
        "S4": ("has_subjects", "rich.openaire.subjects-observed.v1"),
        "H5": ("has_descriptions", "rich.openaire.description-observed.v1"),
        "A1": ("best_access_right_label", "rich.openaire.access-stated.v1"),
        "A2": ("license", "rich.openaire.license-stated.v1"),
        "A3": ("license", "rich.openaire.license-stated.v1"),
        "A5": ("formats", "rich.openaire.formats-stated.v1"),
    },
    "openneuro": {
        "S3": ("contributors", "rich.contributors.present.v1"),
        "S4": ("subjects", "rich.subjects.present.v1"),
        "S5": ("ethics", "rich.ethics.present.v1"),
        "H1": ("methods", "rich.methods.present.v1"),
        "H5": ("description", "rich.description.present.v1"),
        "A1": ("access_status", "rich.access-status.present.v1"),
        "A2": ("license", "rich.license.present.v1"),
        "A3": ("license", "rich.license.present.v1"),
        "E1": ("related_publication", "rich.related-publication.present.v1"),
        "E3": ("funding", "rich.funding.present.v1"),
        "E5": ("community_standard", "rich.community-standard.present.v1"),
    },
    "osf": {},
    "sra": {
        "S4": ("subjects", "rich.subjects.present.v1"),
        "H1": ("methods", "rich.methods.present.v1"),
        "H5": ("description", "rich.description.present.v1"),
        "A1": ("access_status", "rich.access-status.present.v1"),
        "E1": ("related_publication", "rich.related-publication.present.v1"),
        "E2": ("related_data", "rich.related-data.present.v1"),
        "E3": ("funding", "rich.funding.present.v1"),
    },
    "zenodo": {
        "S1": ("locations", "rich.zenodo.locations-observed.v1"),
        "S2": ("dates", "rich.zenodo.dates-observed.v1"),
        "S3": ("authors", "rich.zenodo.authors-observed.v1"),
        "S4": ("keywords", "rich.zenodo.keywords-observed.v1"),
        "H1": ("method", "rich.zenodo.method-observed.v1"),
        "H4": ("reference", "rich.zenodo.references-observed.v1"),
        "H5": ("description", "rich.zenodo.description-observed.v1"),
        "A1": ("access_right", "rich.zenodo.access-observed.v1"),
        "A2": ("license_id", "rich.zenodo.license-stated.v1"),
        "A3": ("license_id", "rich.zenodo.license-stated.v1"),
        "E1": ("related_identifiers", "rich.zenodo.related-identifiers-observed.v1"),
        "E2": ("related_identifiers|supplement_tie", "rich.zenodo.related-or-supplement-observed.v1"),
        "E3": ("grants", "rich.zenodo.grants-observed.v1"),
        "E4": ("version", "rich.zenodo.version-observed.v1"),
    },
}
EXPECTED_NOT_EVALUABLE = {
    "clinicaltrials": [],
    "dryad": [],
    "edi": [],
    "figshare": [],
    "geo": [],
    "nasa": [],
    "openaire": ["S1", "S3", "E4"],
    "openneuro": [],
    "osf": [],
    "sra": [],
    "zenodo": [],
}
EXPECTED_MEMBERSHIP_MISSING = {
    "clinicaltrials": 8,
    "dryad": 60,
    "edi": 0,
    "figshare": 0,
    "geo": 43,
    "nasa": 186,
    "openaire": 0,
    "openneuro": 299,
    "osf": 0,
    "sra": 782,
    "zenodo": 0,
}
IMPLEMENTATION_COMMIT = "6d34d989ea34904ee23c2c244342f2350e6e5d69"
EXECUTABLE_RULE = re.compile(r"^[a-z0-9]+(?:[._-][a-z0-9]+)*\.v[1-9]\d*$")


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


def canonical_json_sha256(value: Any) -> str:
    payload = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def pledge_mapping_digest(pledge: dict[str, Any]) -> str:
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
    return canonical_json_sha256(projection)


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
        return schema_errors(
            instance, _resolve_ref(root_schema, schema["$ref"]), root_schema, path
        )

    errors: list[str] = []

    for child_schema in schema.get("allOf", []):
        errors.extend(schema_errors(instance, child_schema, root_schema, path))

    conditional = schema.get("if")
    if conditional is not None:
        branch = (
            "then"
            if not schema_errors(instance, conditional, root_schema, path)
            else "else"
        )
        if branch in schema:
            errors.extend(schema_errors(instance, schema[branch], root_schema, path))

    expected_type = schema.get("type")
    if expected_type is not None:
        expected_types = (
            expected_type if isinstance(expected_type, list) else [expected_type]
        )
        if not any(_matches_type(instance, item) for item in expected_types):
            return [
                f"{path}: expected type {expected_types}, got {type(instance).__name__}"
            ]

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
        cls.rich_schema = load_json(RICH_SCHEMA_PATH)
        cls.example = load_json(EXAMPLE_PATH)
        cls.migration = load_json(MIGRATION_PATH)
        cls.openaire_receipt = load_json(OPENAIRE_RECEIPT_PATH)
        cls.signal_ids = signal_ids(cls.manifest)
        cls.pledges = {
            path.stem: load_json(path) for path in sorted(PLEDGE_DIR.glob("*.json"))
        }
        cls.fixtures = {
            path.stem: load_json(path) for path in sorted(FIXTURE_DIR.glob("*.json"))
        }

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

    def test_schema_adds_a_backward_compatible_native_profile(self) -> None:
        self.assertIn("adapter", self.schema["properties"])
        self.assertNotIn("adapter", self.schema["required"])
        signal_schema = self.schema["$defs"]["signal_mapping"]
        self.assertIn("support_status", signal_schema["properties"])
        self.assertNotIn("support_status", signal_schema["required"])
        self.assertEqual(
            ["supported", "unsupported", "not_evaluable"],
            signal_schema["properties"]["support_status"]["enum"],
        )
        self.assertEqual(
            "rich-reharvest-2026-07-15",
            self.schema["properties"]["adapter"]["properties"][
                "snapshot_scope"
            ]["const"],
        )

    def test_beta_example_validates_against_schema(self) -> None:
        self.assert_schema_valid(self.example)

    def test_schema_rejects_invalid_semver_missing_evidence_and_extra_fields(
        self,
    ) -> None:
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
        self.assertTrue(schema_errors(unsupported_provenance, self.schema, self.schema))

        empty_rule = copy.deepcopy(self.example)
        empty_rule["signals"]["R1"]["rule"] = ""
        self.assertTrue(schema_errors(empty_rule, self.schema, self.schema))

        system_generated = copy.deepcopy(self.example)
        system_generated["signals"]["R1"]["provenance"] = "system"
        self.assertTrue(schema_errors(system_generated, self.schema, self.schema))

        inconsistent_status = copy.deepcopy(self.pledges["clinicaltrials"])
        inconsistent_status["signals"]["A1"]["support_status"] = "unsupported"
        self.assertTrue(schema_errors(inconsistent_status, self.schema, self.schema))

    def test_all_production_pledges_validate_and_have_terminal_states(self) -> None:
        self.assertEqual(set(EXPECTED_CEILINGS), set(self.pledges))
        for repository_id, pledge in self.pledges.items():
            with self.subTest(repository=repository_id):
                self.assert_schema_valid(pledge)
                self.assertEqual(repository_id, pledge["repository"]["id"])
                self.assertEqual("community_assessed", pledge["status"])
                self.assertEqual("not_requested", pledge["attestation"]["status"])
                self.assertIsNone(pledge["attestation"]["method"])
                self.assertIsNone(pledge["attestation"]["evidence_url"])
                self.assertIsNone(pledge["attestation"]["attested_at"])
                self.assertEqual(self.signal_ids, list(pledge["signals"]))

                for signal_id, mapping in pledge["signals"].items():
                    self.assertIn(
                        mapping["support_status"],
                        {"supported", "unsupported", "not_evaluable"},
                        signal_id,
                    )
                    self.assertEqual(
                        mapping["supported"],
                        mapping["support_status"] == "supported",
                        signal_id,
                    )
                    self.assertTrue(mapping["evidence"], signal_id)
                    for evidence in mapping["evidence"]:
                        self.assertTrue(evidence["url"].startswith("https://"))
                        if evidence["kind"] == "source_fixture":
                            self.assertTrue(
                                evidence["url"].startswith(
                                    f"{RELEASE_RAW_PREFIX}fixtures/"
                                )
                            )
                    if mapping["supported"]:
                        self.assertIn(mapping["provenance"], {"depositor", "mixed"})
                        self.assertTrue(mapping["field"])
                        self.assertRegex(mapping["rule"], EXECUTABLE_RULE)
                        self.assertTrue(
                            any(
                                not evidence["url"].startswith(RELEASE_RAW_PREFIX)
                                for evidence in mapping["evidence"]
                            ),
                            f"{repository_id} {signal_id} lacks official source evidence",
                        )

    def test_native_fixtures_and_adapter_digests_are_reproducible(self) -> None:
        self.assertEqual(set(self.pledges), set(self.fixtures))
        self.assertEqual(
            EXPECTED_RICH_SCHEMA_SHA256,
            canonical_json_sha256(self.rich_schema),
        )
        self.assertEqual(
            f"{RELEASE_RAW_PREFIX}schema/rich-reharvest-mapping-fixture-v1.json",
            self.rich_schema["$id"],
        )

        for repository_id, pledge in self.pledges.items():
            with self.subTest(repository=repository_id):
                fixture = self.fixtures[repository_id]
                errors = schema_errors(
                    fixture,
                    self.rich_schema,
                    self.rich_schema,
                )
                self.assertEqual([], errors, "\n".join(errors))
                self.assertEqual(repository_id, fixture["repository"])
                self.assertEqual("rich re-harvest", fixture["source_kind"])
                self.assertEqual("0.3.0", fixture["score_release"])
                self.assertEqual("2.0.0-beta.1", fixture["rubric_version"])
                self.assertEqual("production records.id", fixture["record_id_key"])
                self.assertEqual(
                    EXPECTED_MEMBERSHIP_MISSING[repository_id],
                    fixture["membership_missing_record_count"],
                )
                self.assertEqual(
                    "unsupported", fixture["membership_missing_terminal_state"]
                )
                self.assertEqual(
                    IMPLEMENTATION_COMMIT,
                    fixture["provenance"]["implementation_commit"],
                )
                for url in fixture["provenance"].values():
                    if isinstance(url, str) and url.startswith("https://"):
                        self.assertIn(IMPLEMENTATION_COMMIT, url)

                adapter = pledge["adapter"]
                self.assertEqual(f"sharescore.records.{repository_id}", adapter["id"])
                self.assertEqual("2.0.0", adapter["version"])
                self.assertEqual(
                    "rich-reharvest-2026-07-15", adapter["snapshot_scope"]
                )
                self.assertEqual(
                    f"{RELEASE_RAW_PREFIX}schema/rich-reharvest-mapping-fixture-v1.json",
                    adapter["source_schema"]["url"],
                )
                self.assertEqual(
                    EXPECTED_RICH_SCHEMA_SHA256,
                    adapter["source_schema"]["sha256"],
                )
                self.assertEqual(
                    f"{RELEASE_RAW_PREFIX}fixtures/v2.0.0-beta.1/{repository_id}.json",
                    adapter["fixture"]["url"],
                )
                self.assertEqual(
                    canonical_json_sha256(fixture), adapter["fixture"]["sha256"]
                )
                self.assertEqual("sha256", adapter["mapping_digest"]["algorithm"])
                self.assertEqual(
                    "json-sort-keys-v1",
                    adapter["mapping_digest"]["canonicalization"],
                )
                self.assertEqual(
                    pledge_mapping_digest(pledge),
                    adapter["mapping_digest"]["value"],
                )
                self.assertEqual(
                    EXPECTED_MAPPING_DIGESTS[repository_id],
                    adapter["mapping_digest"]["value"],
                )

    def test_historical_openaire_receipt_remains_exact_and_separate(self) -> None:
        receipt = self.openaire_receipt
        self.assertEqual(
            EXPECTED_OPENAIRE_RECEIPT_SHA256,
            canonical_json_sha256(receipt),
        )
        self.assertEqual("1.0.0", receipt["receipt_version"])
        self.assertEqual("0.4.0", receipt["registry_version"])
        self.assertEqual("2.0.0-beta.1", receipt["rubric_version"])
        self.assertEqual("openaire", receipt["repository"])
        self.assertEqual("sharescore.records.openaire", receipt["adapter"]["id"])
        self.assertEqual("1.1.0", receipt["adapter"]["version"])
        self.assertEqual("1.0.0", receipt["adapter"]["previous_version"])
        self.assertEqual(
            {
                "A1": "access.declared.v2",
                "A2": "license.recognized.v2",
                "A3": "license.open-data.v2",
                "A4": "embargo.inactive.v2",
            },
            receipt["adapter"]["rules"],
        )

        audit = receipt["audit"]
        self.assertEqual("0.1.0", audit["score_release"])
        self.assertEqual(
            "627be768-145b-4fe3-8e2c-0b653ea35462",
            audit["score_release_id"],
        )
        self.assertEqual(
            "6ee39649-fd01-4896-a759-e7a28779fdc9",
            audit["openaire_run_id"],
        )
        self.assertEqual(73442068, audit["openaire_records"])
        self.assertEqual(60045960, audit["not_evaluable_before"])
        self.assertIn("final authority", audit["projection_authority"])

        access_aliases = receipt["approved_access_aliases"]
        self.assertEqual(
            [
                {
                    "source_value": "embargo",
                    "observed_records": 1855,
                    "currently_not_evaluable_records_made_evaluable": 885,
                    "canonical_state": "embargoed",
                    "A1": "present",
                    "A4": "absent",
                }
            ],
            access_aliases,
        )

        license_aliases = receipt["approved_license_aliases"]
        approved_sources = {item["source_value"] for item in license_aliases}
        self.assertEqual(34, len(license_aliases))
        self.assertEqual(34, len(approved_sources))
        self.assertEqual(
            740112,
            sum(item["observed_records"] for item in license_aliases),
        )
        legacy_match = next(
            item
            for item in license_aliases
            if item["source_value"]
            == "http:/creativecommons.org/licenses/by/2.0/"
        )
        self.assertEqual("cc-by-2.0", legacy_match["legacy_adapter_1.0.0_result"])
        self.assertEqual(0, legacy_match["net_new_evaluable_records"])
        self.assertEqual(
            740055,
            sum(
                item.get("net_new_evaluable_records", item["observed_records"])
                for item in license_aliases
            ),
        )
        self.assertTrue(all(item["A2"] == "present" for item in license_aliases))
        self.assertEqual(
            {"https://spdx.org/licenses/cc-by-nc-sa-4.0"},
            {
                item["source_value"]
                for item in license_aliases
                if item["A3"] == "absent"
            },
        )
        self.assertTrue(
            all(item["A3"] in {"present", "absent"} for item in license_aliases)
        )

        excluded = receipt["excluded_from_approved_mapping"]
        governance = excluded["governance_decision_rights_strings"]
        expected_governance_sources = {
            "pdm",
            "https://creativecommons.org/publicdomain/mark/1.0/deed.en",
            "http://creativecommons.org/choose/mark/",
            "https://creativecommons.org/publicdomain/mark/1.0",
            "http://hal.archives-ouvertes.fr/licences/publicdomain/",
            "https://www.usa.gov/publicdomain/label/1.0/",
            "http://hal.archives-ouvertes.fr/licences/copyright/",
            "https://www.rioxx.net/licenses/all-rights-reserved/",
            "rioxx all rights reserved",
            "http://www.rioxx.net/licenses/all-rights-reserved/",
        }
        self.assertEqual(
            expected_governance_sources,
            {item["source_value"] for item in governance},
        )
        self.assertEqual(61105, sum(item["observed_records"] for item in governance))
        self.assertEqual(
            ["http://rightsstatements.org/vocab/inc/1.0/"],
            [item["source_value"] for item in excluded["not_a_license"]],
        )
        self.assertEqual(
            32873,
            sum(item["observed_records"] for item in excluded["not_a_license"]),
        )
        self.assertEqual(704, excluded["unreviewed_long_tail_records"])
        excluded_sources = expected_governance_sources | {
            item["source_value"] for item in excluded["not_a_license"]
        }
        self.assertTrue(approved_sources.isdisjoint(excluded_sources))

        reconciliation = receipt["reconciliation"]
        self.assertEqual(
            reconciliation["unknown_license_records"],
            reconciliation["approved_license_alias_observed_records"]
            + reconciliation["governance_decision_rights_records"]
            + reconciliation["not_a_license_records"]
            + reconciliation["unreviewed_long_tail_records"],
        )
        self.assertEqual(834794, reconciliation["unknown_license_records"])
        self.assertEqual(
            reconciliation["approved_license_alias_net_new_evaluable_records"],
            reconciliation["approved_license_alias_observed_records"]
            - reconciliation[
                "approved_license_alias_records_already_recognized_by_adapter_1.0.0"
            ],
        )
        self.assertEqual(
            740940,
            reconciliation["approved_license_alias_net_new_evaluable_records"]
            + reconciliation[
                "access_alias_currently_not_evaluable_records_made_evaluable"
            ],
        )
        self.assertEqual(
            740940,
            reconciliation[
                "projected_total_net_new_currently_not_evaluable_records_made_evaluable"
            ],
        )
        self.assertEqual(
            audit["not_evaluable_before"]
            - reconciliation[
                "projected_total_net_new_currently_not_evaluable_records_made_evaluable"
            ],
            reconciliation["projected_not_evaluable_after"],
        )
        self.assertEqual(59305020, reconciliation["projected_not_evaluable_after"])

        openaire = self.pledges["openaire"]
        self.assertEqual("2.0.0-beta.1", openaire["pledge_version"])
        self.assertEqual(
            openaire["contract"]["rubric_version"],
            openaire["pledge_version"],
        )
        native_urls = {
            evidence["url"]
            for mapping in openaire["signals"].values()
            for evidence in mapping["evidence"]
        }
        self.assertNotIn(OPENAIRE_RECEIPT_URL, native_urls)
        self.assertEqual(
            "unsupported", openaire["signals"]["A4"]["support_status"]
        )
        self.assertTrue(
            all(url.startswith("https://") for url in receipt["evidence"])
        )

    def test_native_mapping_partitions_fields_and_rule_ids_are_exact(self) -> None:
        not_evaluable_count = 0
        for repository_id, pledge in self.pledges.items():
            with self.subTest(repository=repository_id):
                supported = {
                    signal_id: (mapping["field"], mapping["rule"])
                    for signal_id, mapping in pledge["signals"].items()
                    if mapping["support_status"] == "supported"
                }
                not_evaluable = [
                    signal_id
                    for signal_id, mapping in pledge["signals"].items()
                    if mapping["support_status"] == "not_evaluable"
                ]
                unsupported = [
                    signal_id
                    for signal_id, mapping in pledge["signals"].items()
                    if mapping["support_status"] == "unsupported"
                ]
                self.assertEqual(
                    EXPECTED_SUPPORTED_MAPPINGS[repository_id], supported
                )
                self.assertEqual(EXPECTED_NOT_EVALUABLE[repository_id], not_evaluable)
                self.assertEqual(
                    [
                        signal_id
                        for signal_id in self.signal_ids
                        if signal_id not in supported
                        and signal_id not in set(not_evaluable)
                    ],
                    unsupported,
                )
                self.assertEqual(
                    25, len(supported) + len(not_evaluable) + len(unsupported)
                )
                fixture = self.fixtures[repository_id]
                self.assertEqual(
                    list(supported), fixture["captured_signal_ids"]
                )
                self.assertEqual(
                    not_evaluable, fixture["not_evaluable_signal_ids"]
                )
                self.assertEqual(
                    unsupported, fixture["unsupported_signal_ids"]
                )
                not_evaluable_count += len(not_evaluable)
        self.assertEqual(3, not_evaluable_count)

    def test_native_field_semantics_match_the_production_scorer(self) -> None:
        openaire_fields = self.fixtures["openaire"]["fields"]
        self.assertEqual(
            "observed-presence-or-absence",
            openaire_fields["has_subjects"]["evaluation_semantics"],
        )
        self.assertEqual(
            "observed-presence-or-absence",
            openaire_fields["has_descriptions"]["evaluation_semantics"],
        )
        for field in ("best_access_right_label", "license", "formats"):
            self.assertEqual(
                "canonical-present-or-source-missing",
                openaire_fields[field]["evaluation_semantics"],
            )
        for field in ("has_geoLocations", "has_contributors", "has_version"):
            self.assertEqual(
                "provenance-rejected-not-evaluable",
                openaire_fields[field]["evaluation_semantics"],
            )
        self.assertTrue(
            all(
                binding["evaluation_semantics"]
                == "audited-binary-presence-or-absence"
                for binding in self.fixtures["edi"]["fields"].values()
            )
        )
        self.assertTrue(
            all(
                binding["evaluation_semantics"]
                == "observed-presence-or-absence"
                for binding in self.fixtures["zenodo"]["fields"].values()
            )
        )

    def test_record_membership_misses_are_explicit_and_do_not_change_ceilings(
        self,
    ) -> None:
        self.assertEqual(1378, sum(EXPECTED_MEMBERSHIP_MISSING.values()))
        for repository_id, expected_missing in EXPECTED_MEMBERSHIP_MISSING.items():
            fixture = self.fixtures[repository_id]
            pledge = self.pledges[repository_id]
            with self.subTest(repository=repository_id):
                self.assertEqual(
                    expected_missing, fixture["membership_missing_record_count"]
                )
                self.assertEqual(
                    EXPECTED_CEILINGS[repository_id],
                    pledge["ceiling"]["max_possible_score"],
                )
                if expected_missing:
                    self.assertTrue(
                        any(
                            f"{expected_missing:,}" in note
                            and "all-zero" in note
                            for note in pledge["metadata"]["notes"]
                        )
                    )

    def test_production_ceilings_match_supported_signal_capability(self) -> None:
        for repository_id, pledge in self.pledges.items():
            with self.subTest(repository=repository_id):
                supported = [
                    signal_id
                    for signal_id, mapping in pledge["signals"].items()
                    if mapping["support_status"] == "supported"
                ]
                ceiling = pledge["ceiling"]
                self.assertEqual(supported, ceiling["supported_signal_ids"])
                self.assertEqual(len(supported), ceiling["supported_signal_count"])
                self.assertEqual(len(supported) * 4, ceiling["max_possible_score"])
                self.assertEqual(
                    EXPECTED_CEILINGS[repository_id],
                    ceiling["max_possible_score"],
                )
                self.assertTrue(ceiling["verified"])

        self.assertEqual(
            "unsupported", self.pledges["geo"]["signals"]["E4"]["support_status"]
        )
        self.assertEqual(
            "supported", self.pledges["zenodo"]["signals"]["E4"]["support_status"]
        )

    def test_example_contract_identity_and_ceiling_are_consistent(self) -> None:
        contract = self.example["contract"]
        self.assertEqual(
            self.manifest["contract"]["version"], contract["rubric_version"]
        )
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

    def test_migration_inventory_covers_the_exact_baseline_and_preserves_v1(
        self,
    ) -> None:
        self.assertEqual("0.5.0", self.migration["registry_version"])
        self.assertEqual("2.0.0-beta.1", self.migration["rubric_version"])
        self.assertEqual("validated_candidate", self.migration["rubric_status"])
        self.assertEqual(
            EXPECTED_SEMANTIC_SHA256, self.migration["semantic_contract_sha256"]
        )
        self.assertEqual(
            "native_rich_reharvest_mapped", self.migration["status"]
        )
        self.assertEqual("0.3.0", self.migration["score_release"])
        self.assertEqual("rich re-harvest", self.migration["source_kind"])
        self.assertEqual(76402788, self.migration["baseline"]["records"])
        self.assertEqual(11, self.migration["baseline"]["repository_labels"])
        self.assertEqual(9, self.migration["summary"]["legacy_pledges"])
        self.assertEqual(11, self.migration["summary"]["beta_pledges"])
        self.assertEqual(11, self.migration["summary"]["fully_reconciled"])
        self.assertEqual(0, self.migration["summary"]["not_started"])
        self.assertEqual(
            1378, self.migration["summary"]["membership_missing_records"]
        )
        self.assertEqual(
            "unsupported",
            self.migration["summary"]["membership_missing_terminal_state"],
        )

        artifacts = self.migration["legacy_artifacts"]
        for artifact in artifacts.values():
            with self.subTest(path=artifact["path"]):
                self.assertEqual(
                    artifact["sha256"],
                    canonical_text_sha256(ROOT / artifact["path"]),
                )

        legacy_inventory_paths = set()
        v2_inventory_paths = set()
        inventory_repositories = set()
        for repository in self.migration["repositories"]:
            repository_id = repository["repository"]
            inventory_repositories.add(repository_id)
            with self.subTest(repository=repository["repository"]):
                legacy_path_value = repository["legacy_path"]
                if legacy_path_value is None:
                    self.assertIn(repository_id, {"figshare", "osf"})
                    self.assertIsNone(repository["legacy_sha256"])
                    self.assertIsNone(repository["legacy_pledge_version"])
                    self.assertIsNone(repository["legacy_signal_count"])
                    self.assertIsNone(repository["legacy_claimed_supported"])
                else:
                    legacy_path = ROOT / legacy_path_value
                    legacy_inventory_paths.add(legacy_path)
                    self.assertEqual(
                        repository["legacy_sha256"],
                        canonical_text_sha256(legacy_path),
                    )
                    legacy_pledge = load_json(legacy_path)
                    self.assertEqual(
                        repository["legacy_signal_count"],
                        len(legacy_pledge["signals"]),
                    )
                    self.assertEqual(
                        repository["legacy_claimed_supported"],
                        legacy_pledge["signal_summary"]["supported"],
                    )

                self.assertEqual("community_assessed", repository["v2_status"])
                v2_path = ROOT / repository["v2_pledge"]
                v2_inventory_paths.add(v2_path)
                self.assertTrue(v2_path.is_file())
                self.assertEqual(
                    repository_id,
                    load_json(v2_path)["repository"]["id"],
                )
                self.assertIn(
                    f"ceiling {EXPECTED_CEILINGS[repository_id]}",
                    repository["notes"],
                )

        self.assertEqual(set(EXPECTED_CEILINGS), inventory_repositories)
        self.assertEqual(
            set((ROOT / "pledges").glob("*.json")),
            legacy_inventory_paths,
        )
        self.assertEqual(set(PLEDGE_DIR.glob("*.json")), v2_inventory_paths)

    def test_release_self_references_are_tag_pinned(self) -> None:
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix not in {".json", ".md"}:
                continue
            with self.subTest(path=path.relative_to(ROOT)):
                content = path.read_text(encoding="utf-8")
                self.assertNotIn("/feat/share-2-sync/", content)
                self.assertNotIn(
                    "raw.githubusercontent.com/ConductScience-Foundation/"
                    "share-pledges/master/",
                    content,
                )
                self.assertNotIn(
                    "github.com/ConductScience-Foundation/share-pledges/blob/master/",
                    content,
                )
                self.assertNotRegex(
                    content,
                    r"(?:raw\.githubusercontent\.com|github\.com)/[^\s]+/(?:main|master)/",
                )
                self.assertNotRegex(content, r"[A-Za-z]:\\(?:Users|projects)\\")

        expected_manifest_url = (
            "https://github.com/ConductScience-Foundation/share-pledges/"
            "blob/v0.3.0/contracts/share-rubric-2.0.0-beta.1.json"
        )
        self.assertEqual(
            expected_manifest_url,
            self.schema["properties"]["contract"]["properties"]["manifest_url"][
                "const"
            ],
        )
        for pledge in self.pledges.values():
            self.assertEqual(expected_manifest_url, pledge["contract"]["manifest_url"])

    def test_registry_version_has_changelog_entry(self) -> None:
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertRegex(version, r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
        self.assertIn(f"## [{version}]", changelog)
        self.assertTrue(license_text.startswith("MIT License\n"))
        self.assertIn("Copyright (c) 2026 ConductScience Foundation", license_text)


if __name__ == "__main__":
    unittest.main()
