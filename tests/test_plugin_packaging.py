import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class BasepediaPluginPackagingTests(unittest.TestCase):
    def test_core_and_growth_plugin_manifests_exist(self):
        for manifest in (
            ROOT / "plugin" / ".claude-plugin" / "plugin.json",
            ROOT / "plugin-growth" / ".claude-plugin" / "plugin.json",
        ):
            self.assertTrue(manifest.exists())
            data = json.loads(manifest.read_text())
            self.assertTrue(data["name"])
            self.assertRegex(data["version"], r"^\d+\.\d+\.\d+$")
            self.assertTrue(data["repository"].startswith("https://"))

    def test_plugin_mirrors_match_source_skills(self):
        pairs = (
            (
                ROOT / "skills" / "basepedia",
                ROOT / "plugin" / "skills" / "basepedia",
                {"data/tokenized-stocks.json", "data/defi/vaults.json"},
            ),
            (
                ROOT / "skills" / "basepedia-growth",
                ROOT / "plugin-growth" / "skills" / "basepedia-growth",
                set(),
            ),
        )
        for source, mirror, excluded in pairs:
            self.assertTrue(source.exists())
            self.assertTrue(mirror.exists())
            source_files = {
                p.relative_to(source).as_posix()
                for p in source.rglob("*")
                if p.is_file()
            }
            mirror_files = {
                p.relative_to(mirror).as_posix()
                for p in mirror.rglob("*")
                if p.is_file()
            }
            expected = source_files - excluded
            self.assertEqual(mirror_files, expected)
            for relative in mirror_files:
                self.assertEqual(
                    (source / relative).read_bytes(),
                    (mirror / relative).read_bytes(),
                )

    def test_plugin_payload_stays_within_text_cap(self):
        byte_count = sum(
            path.stat().st_size
            for path in (ROOT / "plugin").rglob("*")
            if path.is_file() and path.suffix != ".png"
        )
        self.assertLessEqual(byte_count, 512000)


if __name__ == "__main__":
    unittest.main()
