"""Local tests for the offline SPECTION Kit CLI."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "spection.py"
spec = importlib.util.spec_from_file_location("spection", MODULE)
spection = importlib.util.module_from_spec(spec)
spec.loader.exec_module(spection)


class KitTests(unittest.TestCase):
    def test_init_and_doctor_and_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = spection.init(Path(tmp), "example-app")
            self.assertEqual(spection.doctor(project), 0)
            self.assertEqual(spection.check(project), 0)
            self.assertTrue((project / "docs" / "prd.md").exists())
            self.assertTrue((project / "docs" / "product-experience.md").exists())

    def test_agent_template_consistency(self):
        template = MODULE.parent / "templates" / "AGENTS.md"
        for lite in (False, True):
            with tempfile.TemporaryDirectory() as tmp:
                project = spection.init(Path(tmp), "example-app", lite=lite)
                self.assertEqual((project / "AGENTS.md").read_text(encoding="utf-8"),
                                 template.read_text(encoding="utf-8"))

    def test_templates_have_no_escaped_code_fences(self):
        source = Path(spection.__file__).read_text(encoding="utf-8")
        self.assertNotIn(chr(92) + "`", source)

    def test_feature_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = spection.init(Path(tmp), "example-app")
            target = spection.feature(project, "account-login")
            self.assertTrue((target / "feature-spec.md").exists())
            with self.assertRaises(FileExistsError):
                spection.feature(project, "account-login")
            with self.assertRaises(FileExistsError):
                spection.init(Path(tmp), "example-app")

    def test_lite_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = spection.init(Path(tmp), "lite-app", lite=True)
            self.assertEqual({p.relative_to(project).as_posix() for p in project.rglob("*") if p.is_file()}, set(spection.LITE_DOCUMENTS))
            self.assertEqual(spection.check(project), 0)
            target = spection.feature(project, "small-fix")
            self.assertEqual({p.name for p in target.iterdir()}, {"feature-spec.md"})
            (project / ".spection" / "state.md").unlink()
            self.assertEqual(spection.doctor(project), 1)

    def test_portuguese_templates(self):
        pt = MODULE.parent / "templates" / "pt-BR"
        for lite in (False, True):
            with tempfile.TemporaryDirectory() as tmp:
                project = spection.init(Path(tmp), "app-exemplo", lite=lite, lang="pt-BR")
                self.assertEqual((project / "AGENTS.md").read_text(encoding="utf-8"),
                                 (pt / "AGENTS.md").read_text(encoding="utf-8"))
                self.assertEqual(spection.project_language(project), "pt-BR")
                self.assertEqual(spection.check(project), 0)
                target = spection.feature(project, "login-da-conta")
                self.assertIn("Critérios de aceitação", (target / "feature-spec.md").read_text(encoding="utf-8"))
                if not lite:
                    self.assertIn("Projeto:** app-exemplo", (project / "docs" / "product-brief.md").read_text(encoding="utf-8"))
                    self.assertTrue((project / "docs" / "product-experience.md").read_text(encoding="utf-8").startswith("# Perfil de experiência"))

    def test_portuguese_cli_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            import os
            cwd = os.getcwd()
            try:
                os.chdir(tmp)
                self.assertEqual(spection.main(["init", "app-cli", "--lang", "pt-BR"]), 0)
            finally:
                os.chdir(cwd)
            self.assertEqual(spection.project_language(Path(tmp) / "app-cli"), "pt-BR")
            with self.assertRaises(ValueError):
                spection.init(Path(tmp), "outro-app", lang="es")

    def test_reject_unsafe_names(self):
        for name in ("../bad", "/absolute", "bad/path", "Bad", "bad..name", "-bad"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                spection.validate_name(name)

    def test_missing_file_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = spection.init(Path(tmp), "example-app")
            (project / "docs" / "prd.md").unlink()
            self.assertEqual(spection.doctor(project), 1)
            self.assertEqual(spection.check(project), 1)

    def test_devsecops_gitleaks_only_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            target = spection.devsecops(project)
            self.assertEqual(target, project.resolve() / ".github" / "workflows" / "devsecops.yml")
            self.assertIn("--redact=100", target.read_text(encoding="utf-8"))
            self.assertNotIn("npm audit", target.read_text(encoding="utf-8"))
            with self.assertRaises(FileExistsError):
                spection.devsecops(project)

    def test_devsecops_audits_root_and_selected_workspaces(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "package-lock.json").write_text("{}", encoding="utf-8")
            (project / "apps" / "web").mkdir(parents=True)
            (project / "apps" / "web" / "package-lock.json").write_text("{}", encoding="utf-8")
            self.assertEqual(spection.main(["devsecops", str(project), "--npm-dir", ".", "--npm-dir", "apps/web"]), 0)
            workflow = (project / ".github" / "workflows" / "devsecops.yml").read_text(encoding="utf-8")
            self.assertIn('workspace: [".", "apps/web"]', workflow)
            self.assertIn("npm audit --package-lock-only --omit=dev --audit-level=high", workflow)

    def test_devsecops_detects_root_lockfile_and_rejects_invalid_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            for invalid in ("../outside", ".github/../app", "${{ github.actor }}", "missing"):
                with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                    spection.devsecops(project, [invalid])
            self.assertFalse((project / ".github").exists())
            (project / "package-lock.json").write_text("{}", encoding="utf-8")
            workflow = spection.devsecops(project).read_text(encoding="utf-8")
            self.assertIn('workspace: ["."]', workflow)


if __name__ == "__main__":
    unittest.main()
