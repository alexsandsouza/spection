"""Deterministic tests for the shared offline protocol catalog."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]


class ProtocolTests(unittest.TestCase):
    def test_catalog_integrity(self):
        catalog = json.loads((KIT / "protocols/catalog.json").read_text(encoding="utf-8"))
        self.assertEqual([p["id"] for p in catalog], [f"{i:02d}" for i in range(1, 31)])
        self.assertEqual(len({p["code"] for p in catalog}), 30)
        self.assertEqual(len({p["phase"] for p in catalog}), 7)
        for p in catalog:
            self.assertIn(p["mode"], ("plan", "execute"))
            self.assertTrue(p["inputs"] and p["output"])
            for lang in ("en", "pt", "es"):
                self.assertTrue(p["title"][lang] and p["task"][lang])

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(KIT / "spection.py"), "protocol", *args],
                              check=False, capture_output=True, text=True)

    def test_list(self):
        result = self.run_cli("--lang", "pt-BR")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(len(result.stdout.splitlines()), 30)

    def test_prompt(self):
        result = self.run_cli("PRD", "--lang", "es")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Requisitos del producto", result.stdout)
        self.assertIn("AGENTS.md", result.stdout)
        self.assertIn("no escribas código", result.stdout)

    def test_execution_guardrails(self):
        result = self.run_cli("18", "--lang", "pt")
        self.assertEqual(result.returncode, 0)
        self.assertIn("aprovação explícita", result.stdout)
        self.assertIn("rollback", result.stdout)

    def test_invalid_protocol(self):
        result = self.run_cli("99")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unknown protocol", result.stderr)
