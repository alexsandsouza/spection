"""Testes locais do diagnóstico."""
import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from test_spection import spection

diag = spection.load_diagnose()
SECRET = "AKIA" + "ABCDEFGHIJKLMNOP"


def ids(result):
    return {f["id"] for f in result["achados"]}


class DiagnoseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.project = self.root / "app"
        self.project.mkdir()

    def write(self, rel, text):
        path = self.project / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.project), "-c", "user.name=t", "-c", "user.email=t@example.com", *args], check=True, capture_output=True)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "x")

    def cli(self, *args):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return spection.main(["diagnose", str(self.project), *map(str, args)])

    def test_secret_is_reported_but_never_printed(self):
        self.write("src/a.py", f'KEY = "{SECRET}"\n')
        out = self.root / "out"
        self.assertEqual(self.cli("--output", out, "--fail-on", "alta"), 2)
        for name in ("diagnostico.md", "diagnostico.json"):
            text = (out / name).read_text(encoding="utf-8")
            self.assertIn("DIAG-SEG-ATUAL", text)
            self.assertNotIn(SECRET, text)

    @unittest.skipUnless(shutil.which("git"), "git ausente")
    def test_personal_terms_only_in_history(self):
        self.git("init", "-q")
        self.write("dados.txt", "Professora José  Conceição\nJOSE CONCEICAO\n")
        self.commit()
        self.write("dados.txt", "vazio\n")
        self.commit()
        terms = self.root / "nomes.txt"
        terms.write_text("José Conceição\nOutra Pessoa\n", encoding="utf-8")
        result = diag.diagnose(self.project, diag.load_terms(terms))
        self.assertIn("DIAG-LGPD-HISTORICO", ids(result))
        self.assertNotIn("DIAG-LGPD-ATUAL", ids(result))
        text = diag.to_markdown(result)
        self.assertIn("1 de 2 termos", text)
        self.assertNotIn("conceicao", diag.plain(text))
        self.assertNotIn("DIAG-LGPD-HISTORICO", ids(diag.diagnose(self.project, diag.load_terms(terms), history=False)))

    @unittest.skipUnless(shutil.which("git"), "git ausente")
    def test_project_is_not_changed_and_ignored_files_are_skipped(self):
        self.git("init", "-q")
        self.write(".gitignore", "privado/\n")
        self.write("README.md", "# App\n")
        self.commit()
        self.write("privado/chave.txt", SECRET)
        def state():
            return {p.relative_to(self.project).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in self.project.rglob("*") if p.is_file()}

        before = state()
        result = diag.diagnose(self.project)
        self.assertEqual(before, state())
        self.assertNotIn("DIAG-SEG-ATUAL", ids(result))

    def test_healthy_and_poor_projects(self):
        self.write("src/a.py", "x = 1\n")
        poor = ids(diag.diagnose(self.project))
        self.assertTrue({"DIAG-TST-AUSENTE", "DIAG-ENT-CI", "DIAG-DOC-README", "DIAG-QLD-LINT", "DIAG-OPE-RESTAURAR"} <= poor)
        self.write("tests/test_a.py", "import unittest\n")
        self.write(".github/workflows/ci.yml", "run: python -m unittest\n")
        self.write("README.md", "Como restaurar o backup.\n")
        self.write("ruff.toml", "")
        self.assertEqual(ids(diag.diagnose(self.project)), set())

    def test_unsafe_html_needs_real_use(self):
        self.write("src/a.tsx", "// evite dangerouslySetInnerHTML\n")
        self.assertNotIn("DIAG-SEG-PADROES", ids(diag.diagnose(self.project)))
        self.write("src/a.tsx", "<div dangerouslySetInnerHTML={{ __html: x }} />\n")
        self.assertIn("DIAG-SEG-PADROES", ids(diag.diagnose(self.project)))

    def test_rules(self):
        self.write("firestore.rules", "allow read, write: if true;\n")
        self.assertTrue({"DIAG-SEG-REGRAS-ABERTAS", "DIAG-SEG-REGRAS-TESTE"} <= ids(diag.diagnose(self.project)))
        self.write("firestore.rules", "allow write: if request.auth != null;\n")
        self.write("rules.test.ts", "import '@firebase/rules-unit-testing';\n")
        self.assertFalse({"DIAG-SEG-REGRAS-ABERTAS", "DIAG-SEG-REGRAS-TESTE"} & ids(diag.diagnose(self.project)))

    def test_env_cpf_and_placeholders(self):
        self.write(".env.example", "DB=postgres://user:senha@localhost/db\n")
        self.write("a.txt", "111.111.111-11 e 123.456.789-00\n")
        self.assertFalse({"DIAG-SEG-ENV", "DIAG-SEG-ATUAL", "DIAG-LGPD-ATUAL"} & ids(diag.diagnose(self.project)))
        self.write(".env", "A=1\n")
        self.write("a.txt", "529.982." + "247-25\n")
        self.assertTrue({"DIAG-SEG-ENV", "DIAG-LGPD-ATUAL"} <= ids(diag.diagnose(self.project)))

    def test_baseline_and_no_overwrite(self):
        self.write("src/a.py", "x = 1\n")
        self.assertEqual(self.cli("--output", self.root / "1"), 0)
        self.assertEqual(self.cli("--output", self.root / "1"), 1)
        self.write("README.md", "# App\n")
        self.assertEqual(self.cli("--output", self.root / "2", "--baseline", self.root / "1" / "diagnostico.json"), 0)
        text = (self.root / "2" / "diagnostico.md").read_text(encoding="utf-8")
        self.assertIn("Não aparecem mais (confirme a correção):** Projeto sem README", text)
        bad = self.root / "bad.json"
        bad.write_text(json.dumps({}), encoding="utf-8")
        self.assertEqual(self.cli("--output", self.root / "3", "--baseline", bad), 1)
        self.assertFalse((self.root / "3").exists())

    def test_missing_project(self):
        shutil.rmtree(self.project)
        self.assertEqual(self.cli("--output", self.root / "x"), 1)


if __name__ == "__main__":
    unittest.main()
