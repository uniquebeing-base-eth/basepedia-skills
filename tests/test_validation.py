import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skills" / "basepedia"


class BasepediaValidationTests(unittest.TestCase):
    def test_current_datasets_validate(self):
        for script in (
            "validate-sources.py",
            "validate-contracts.py",
            "validate-defi-registry.py",
            "validate-markdown.py",
        ):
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

    def test_defi_registry_records_are_network_scoped_and_source_backed(self):
        registry_dir = SKILL_ROOT / "data" / "defi"
        protocols = json.loads((registry_dir / "protocols.json").read_text())
        contracts = json.loads((registry_dir / "contracts.json").read_text())
        self.assertEqual(len(protocols["protocols"]), 13)
        self.assertGreater(len(contracts["contracts"]), 0)
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "validate-defi-registry.py")
        )
        self.assertEqual(module["validate_registry"](protocols, contracts), [])
        self.assertEqual(
            {record["chain_id"] for record in contracts["contracts"]}, {8453, 84532}
        )

    def test_defi_source_and_live_snapshot_metadata_are_validated(self):
        registry_dir = SKILL_ROOT / "data" / "defi"
        protocols = json.loads((registry_dir / "protocols.json").read_text())
        sources = json.loads((registry_dir / "sources.json").read_text())
        vaults = json.loads((registry_dir / "vaults.json").read_text())
        discovery = json.loads((registry_dir / "discovery.json").read_text())
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "validate-defi-registry.py")
        )
        protocol_ids = {record["id"] for record in protocols["protocols"]}
        self.assertEqual(module["validate_source_registry"](sources, protocol_ids), [])
        self.assertEqual(module["validate_vault_snapshot"](vaults), [])
        self.assertEqual(
            module["validate_discovery_registry"](discovery, protocol_ids), []
        )
        self.assertGreater(len(vaults["vaults"]), 100)

    def test_defi_discovery_rejects_missing_policy_and_unknown_networks(self):
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "validate-defi-registry.py")
        )
        protocol_ids = {"uniswap"}
        mechanism = {
            "id": "test-pools",
            "protocol_id": "uniswap",
            "chain_ids": [1],
            "mechanism": "Discover pools from factory events.",
            "source_url": "https://example.org",
            "authentication": "Public RPC.",
            "rate_limits": "Provider limits apply.",
            "pagination": "Block-range pagination.",
            "failure_behavior": "Keep cached data and report blocked.",
            "recommended_cache_interval": "1 hour",
            "evidence_class": "official_source",
            "review_required": True,
        }
        errors = module["validate_discovery_registry"](
            {"mechanisms": [mechanism]}, protocol_ids
        )
        self.assertTrue(any("chain_ids may only include" in error for error in errors))
        del mechanism["pagination"]
        errors = module["validate_discovery_registry"](
            {"mechanisms": [mechanism]}, protocol_ids
        )
        self.assertTrue(any("missing required discovery field pagination" in error for error in errors))

    def test_defi_proxy_implementation_is_a_distinct_evm_address(self):
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "validate-defi-registry.py")
        )
        protocols = json.loads(
            (SKILL_ROOT / "data" / "defi" / "protocols.json").read_text()
        )
        contracts = json.loads(
            (SKILL_ROOT / "data" / "defi" / "contracts.json").read_text()
        )
        record = next(
            item for item in contracts["contracts"] if item.get("proxy") is not None
        )
        malformed = {**record, "proxy": {"implementation_address": "0x1234"}}
        errors = module["validate_registry"](
            protocols, {"contracts": [malformed]}
        )
        self.assertTrue(any("implementation_address must be an EVM address" in error for error in errors))
        self_implementing = {
            **record,
            "proxy": {"implementation_address": record["address"]},
        }
        errors = module["validate_registry"](
            protocols, {"contracts": [self_implementing]}
        )
        self.assertTrue(any("proxy cannot implement itself" in error for error in errors))

    def test_defi_rpc_presence_checks_referenced_implementation_separately(self):
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "validate-defi-registry.py")
        )
        calls = []

        def fake_rpc(url, method, params):
            calls.append((method, params))
            if method == "eth_chainId":
                return hex(8453)
            return "0x6000"

        module["check_rpc_presence"].__globals__["rpc_call"] = fake_rpc
        errors, counts = module["check_rpc_presence"](
            [
                {
                    "id": "proxy-fixture",
                    "chain_id": 8453,
                    "address": "0x1111111111111111111111111111111111111111",
                    "proxy": {
                        "implementation_address": "0x2222222222222222222222222222222222222222"
                    },
                }
            ]
        )
        self.assertEqual(errors, [])
        self.assertEqual(counts, {8453: 1})
        self.assertEqual(
            [params[0] for method, params in calls if method == "eth_getCode"],
            [
                "0x1111111111111111111111111111111111111111",
                "0x2222222222222222222222222222222222222222",
            ],
        )

        def missing_implementation_rpc(url, method, params):
            if method == "eth_chainId":
                return hex(8453)
            return "0x" if params[0].endswith("2222222222222222222222222222222222222222") else "0x6000"

        module["check_rpc_presence"].__globals__["rpc_call"] = missing_implementation_rpc
        errors, _ = module["check_rpc_presence"](
            [
                {
                    "id": "proxy-fixture",
                    "chain_id": 8453,
                    "address": "0x1111111111111111111111111111111111111111",
                    "proxy": {
                        "implementation_address": "0x2222222222222222222222222222222222222222"
                    },
                }
            ]
        )
        self.assertTrue(any("no bytecode at referenced implementation" in error for error in errors))

    def test_defi_registry_rejects_duplicate_chain_address_and_unverified_claim(self):
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "validate-defi-registry.py")
        )
        protocol = {
            "id": "test-protocol",
            "name": "Test",
            "source_url": "https://example.org/docs",
            "repository": "https://github.com/example/test",
            "networks": {
                "8453": {"status": "curated"},
                "84532": {"status": "not_listed"},
            },
            "discovery": {},
        }
        contract = {
            "id": "test-contract",
            "protocol_id": "test-protocol",
            "network": "Base Mainnet",
            "chain_id": 8453,
            "name": "Test Contract",
            "category": "core",
            "purpose": "Fixture record",
            "address": "0x1111111111111111111111111111111111111111",
            "source_url": "https://example.org/contracts",
            "source_repository": "https://github.com/example/test",
            "explorer_url": "https://basescan.org/address/0x1111111111111111111111111111111111111111",
            "abi_or_source_reference": None,
            "deployment_transaction": None,
            "verification_status": "verified",
            "deployment_status": "active",
            "last_checked": "2026-12-17T00:00:00Z",
            "bytecode_check_date": None,
            "proxy": None,
            "decimals": None,
            "address_kind": "canonical",
            "known_caveats": "",
        }
        contracts = {"contracts": [contract, {**contract, "id": "duplicate"}]}
        errors = module["validate_registry"](
            {"protocols": [protocol]}, contracts
        )
        self.assertTrue(any("duplicate chain/address" in error for error in errors))
        self.assertTrue(
            any("verification" in error.lower() for error in errors)
        )

    def test_defi_refresh_normalizes_live_beefy_data_without_verification_claims(self):
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "refresh-defi-registry.py")
        )
        record = module["normalize_beefy_vault"](
            {
                "id": "sample-base-vault",
                "name": "Sample Vault",
                "chain": "base",
                "status": "active",
                "tokenAddress": "0x1111111111111111111111111111111111111111",
                "earnContractAddress": "0x2222222222222222222222222222222222222222",
                "strategy": "0x3333333333333333333333333333333333333333",
            },
            "2026-12-17T00:00:00Z",
        )
        self.assertEqual(record["chain_id"], 8453)
        self.assertEqual(record["deployment_status"], "active")
        self.assertEqual(record["verification_status"], "unknown")
        self.assertEqual(
            module["compare_addresses"](
                [{"id": "old", "address": "0x1111111111111111111111111111111111111111"}],
                [{"id": "new", "address": "0x2222222222222222222222222222222222222222"}],
            )["new"],
            ["new"],
        )
        changed = module["compare_addresses"](
            [{"id": "same", "address": "0x1111111111111111111111111111111111111111", "api_status": "active", "strategy_address": "0x3333333333333333333333333333333333333333"}],
            [{"id": "same", "address": "0x1111111111111111111111111111111111111111", "api_status": "eol", "strategy_address": "0x4444444444444444444444444444444444444444"}],
        )
        self.assertEqual(changed["status_changed"], ["same"])
        self.assertEqual(changed["strategy_changed"], ["same"])

    def test_defi_tools_accept_an_omitted_plugin_vault_snapshot_explicitly(self):
        validator = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "validate-defi-registry.py")
        )
        refresher = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "refresh-defi-registry.py")
        )
        with tempfile.TemporaryDirectory() as directory:
            missing_snapshot = Path(directory) / "vaults.json"
            snapshot, included = validator["load_optional_vault_snapshot"](
                missing_snapshot
            )
            self.assertIsNone(snapshot)
            self.assertFalse(included)
            cached_vaults, status = refresher["load_cached_vault_snapshot"](
                missing_snapshot
            )
            self.assertEqual(cached_vaults, [])
            self.assertEqual(status, "not_bundled")

    def test_defi_source_fingerprints_require_human_review_on_change_and_report_blocks(self):
        module = runpy.run_path(
            str(SKILL_ROOT / "scripts" / "refresh-defi-registry.py")
        )

        def fake_fetch(url):
            if url.endswith("/blocked"):
                raise TimeoutError("timeout")
            return b"current"

        results = module["fingerprint_sources"](
            [
                {"id": "changed", "source_url": "https://example.org", "snapshot_sha256": "0" * 64},
                {"id": "blocked", "source_url": "https://example.org/blocked", "snapshot_sha256": "1" * 64},
            ],
            fake_fetch,
        )
        self.assertEqual(results[0]["status"], "changed")
        self.assertEqual(results[0]["action"], "human_review")
        self.assertEqual(results[1]["status"], "blocked")


if __name__ == "__main__":
    unittest.main()
