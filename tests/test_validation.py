import json
import runpy
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skills" / "basepedia"


class BasepediaValidationTests(unittest.TestCase):
    def test_current_datasets_validate(self):
        for script in ("validate-sources.py", "validate-contracts.py", "validate-markdown.py"):
            result = subprocess.run(
                [sys.executable, str(SKILL_ROOT / "scripts" / script)],
                cwd=ROOT,
                text=True,
                capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_contract_addresses_are_evm_format(self):
        module = runpy.run_path(str(SKILL_ROOT / "scripts" / "validate-contracts.py"))
        pattern = module["ADDRESS_PATTERN"]
        self.assertIsNotNone(pattern.fullmatch("0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"))
        self.assertIsNone(pattern.fullmatch("833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"))
        self.assertIsNone(pattern.fullmatch("0x1234"))

    def test_contract_records_require_no_automatic_verification(self):
        data = json.loads((SKILL_ROOT / "data" / "contracts.json").read_text())
        for record in data["contracts"]:
            self.assertIn(record["chain_id"], {8453, 84532})
            self.assertIn(record["address_kind"], {"canonical", "third-party"})
            self.assertNotEqual(record["source_code_verification_status"], "verified")

    def test_source_urls_are_https(self):
        module = runpy.run_path(str(SKILL_ROOT / "scripts" / "validate-sources.py"))
        checker = module["is_https_url"]
        self.assertTrue(checker("https://docs.base.org/llms.txt"))
        self.assertFalse(checker("http://docs.base.org/llms.txt"))
        self.assertFalse(checker("not-a-url"))

    def test_live_data_preview_never_contains_secret_fields(self):
        text = (SKILL_ROOT / "scripts" / "live-data.py").read_text()
        self.assertNotIn("PRIVATE_KEY", text)
        self.assertNotIn("API_KEY=", text)

    def test_tokenized_stock_fixture_normalization(self):
        module = runpy.run_path(str(SKILL_ROOT / "scripts" / "update-assets.py"))
        normalize = module["normalize_token"]
        record = normalize(
            {
                "contract_address": "0x1234567890abcdef1234567890abcdef12345678",
                "symbol": "TESTc",
                "name": "Test Company",
                "decimals": 18,
            },
            "2026-12-16T08:26:10Z",
        )
        self.assertEqual(record["token_symbol"], "TESTc")
        self.assertEqual(record["source_code_verification_status"], "not_asserted_by_api")


if __name__ == "__main__":
    unittest.main()
