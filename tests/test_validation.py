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

    def test_protocols_require_base_deployment_metadata(self):
        data = json.loads((SKILL_ROOT / "data" / "protocols.json").read_text())
        self.assertEqual(data["protocols"][0]["base_chain_id"], 8453)
        for record in data["protocols"]:
            self.assertIn("base_deployment_status", record)
            self.assertTrue(record["sources"])

    def test_watch_report_is_bounded_and_never_contains_contract_mutation_commands(self):
        watch_script = SKILL_ROOT.parent / "basepedia-watch" / "watch.py"
        self.assertTrue(watch_script.exists())
        text = watch_script.read_text()
        self.assertIn("chain_id", text)
        self.assertIn("blocked", text)
        self.assertNotIn("eth_sendRawTransaction", text)
        self.assertNotIn("PRIVATE_KEY", text)

    def test_watch_report_normalizes_results(self):
        watch_script = SKILL_ROOT.parent / "basepedia-watch" / "watch.py"
        module = runpy.run_path(str(watch_script))
        normalize = module["normalize_http_result"]
        ok = normalize("Base docs", "https://docs.base.org/llms.txt", 200, None)
        blocked = normalize("Base docs", "https://docs.base.org/llms.txt", None, "timeout")
        self.assertEqual(ok["status"], "ok")
        self.assertEqual(blocked["status"], "blocked")

    def test_watch_cache_dates_read_basepedia_data(self):
        watch_script = SKILL_ROOT.parent / "basepedia-watch" / "watch.py"
        module = runpy.run_path(str(watch_script))
        dates = module["cache_dates"]()
        self.assertIn("contracts.json", dates)
        self.assertIn("tokens.json", dates)

    def test_watch_marks_human_review_for_sensitive_categories(self):
        watch_script = SKILL_ROOT.parent / "basepedia-watch" / "watch.py"
        module = runpy.run_path(str(watch_script))
        classify = module["classify_change"]
        self.assertEqual(
            classify("contract_address", "0x1111111111111111111111111111111111111111"),
            "human_review",
        )
        self.assertEqual(classify("snapshot_timestamp", "2026-12-16"), "mechanical")
        self.assertEqual(classify("grant_deadline", "2026-12-31"), "human_review")

    def test_watch_pr_body_is_bounded_and_reviewable(self):
        watch_script = SKILL_ROOT.parent / "basepedia-watch" / "watch.py"
        module = runpy.run_path(str(watch_script))
        render = module["render_pr_body"]
        body = render(
            {
                "retrieved_at": "2026-12-16T08:37:50Z",
                "source_results": [
                    {
                        "name": "base_docs",
                        "url": "https://docs.base.org/llms.txt",
                        "status": "ok",
                        "error": None,
                    }
                ],
                "cached_dates": {},
            }
        )
        self.assertIn("Basepedia upstream watch", body)
        self.assertIn("No contract addresses or chain parameters were changed", body)
        self.assertIn("Validation", body)

    def test_official_source_registry_is_complete(self):
        registry = json.loads(
            (SKILL_ROOT / "data" / "official-sources.json").read_text()
        )
        self.assertEqual(registry["authority"], "official_base_or_coinbase_sources")
        by_id = {record["id"]: record for record in registry["sources"]}
        for required in (
            "base_docs",
            "base_org",
            "base_builders",
            "base_skills_repo",
            "base_contract_repo",
            "base_contract_deployments",
            "base_specs",
            "cdp_docs",
            "cdp_x402",
        ):
            self.assertIn(required, by_id)
        for record in registry["sources"]:
            self.assertTrue(record["source_url"].startswith("https://"))
            self.assertIn(record["authority"], {"official", "official_retrieval_blocked"})
            self.assertIn(record["authentication"], {"none", "github_public", "unknown"})
            self.assertIn("last_checked", record)

    def test_official_docs_crawler_has_no_secret_or_transaction_actions(self):
        script = SKILL_ROOT / "scripts" / "crawl-official-sources.py"
        self.assertTrue(script.exists())
        text = script.read_text()
        self.assertNotIn("PRIVATE_KEY", text)
        self.assertNotIn("eth_sendRawTransaction", text)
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

    def test_narrow_routing_targets_exist(self):
        skill = (SKILL_ROOT / "SKILL.md").read_text()
        targets = (
            "references/developer-guide.md",
            "references/contracts.md",
            "references/defi-protocols.md",
            "references/stablecoins-and-ramps.md",
            "references/ai-agents.md",
            "references/agent-wallet-security.md",
            "references/governance.md",
            "references/minipay.md",
            "references/security-and-audit.md",
        )
        for target in targets:
            self.assertIn(target, skill)
            self.assertTrue((SKILL_ROOT / target).exists(), target)

    def test_operational_references_cover_l2_and_migration(self):
        developer = (SKILL_ROOT / "references" / "developer-guide.md").read_text()
        defi = (SKILL_ROOT / "references" / "defi-protocols.md").read_text()
        for required in ("testnet", "source-code", "human approval", "simulate"):
            self.assertIn(required.lower(), (developer + defi).lower())


if __name__ == "__main__":
    unittest.main()
