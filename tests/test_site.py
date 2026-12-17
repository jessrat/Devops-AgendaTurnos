from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class AgendaTurnosContentTests(unittest.TestCase):
    def test_home_page_exists_and_contains_title(self):
        page = ROOT / "index.html"
        self.assertTrue(page.is_file(), "Debe existir index.html")
        content = page.read_text(encoding="utf-8")
        self.assertIn("AgendaTurnos", content)
        self.assertIn("Especialidades", content)

    def test_verification_page_exists_and_contains_ok_status(self):
        page = ROOT / "verificacion.html"
        self.assertTrue(page.is_file(), "Debe existir verificacion.html")
        content = page.read_text(encoding="utf-8")
        self.assertIn("OK - Servicio disponible", content)
        self.assertIn("HTTP 200", content)

    def test_static_assets_exist(self):
        self.assertTrue((ROOT / "styles.css").is_file())
        self.assertTrue((ROOT / "app.js").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
