import json
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from klub_fitness import baza, konta, zajecia


class MvpTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_path = Path(self.temp_dir.name) / "baza.json"
        self.path_patch = patch.object(baza, "PLIK_BAZY", self.data_path)
        self.path_patch.start()
        self.addCleanup(self.path_patch.stop)
        self.addCleanup(self.temp_dir.cleanup)
        self.dane = baza.domyslna_baza()

    def test_rejestracja_i_logowanie(self):
        with patch("builtins.input", side_effect=["ania", "haslo123", "haslo123", "1"]):
            konta.rejestracja(self.dane)

        self.assertIn("ania", self.dane["uzytkownicy"])
        self.assertEqual("klubowicz", self.dane["uzytkownicy"]["ania"]["rola"])
        self.assertNotEqual("haslo123", self.dane["uzytkownicy"]["ania"]["haslo"])
        with patch("builtins.input", side_effect=["ania", "haslo123"]):
            self.assertEqual("ania", konta.logowanie(self.dane))
        with patch("builtins.input", side_effect=["ania", "bledne"]):
            self.assertIsNone(konta.logowanie(self.dane))

    def test_rezerwacja_zapisuje_dane_i_pilnuje_limitow(self):
        zajecie = self.dane["zajecia"][0]
        zajecie["limit_miejsc"] = 1
        for login in ("ania", "bartek"):
            self.dane["uzytkownicy"][login] = {"karnet_do": date.today().isoformat()}
        with patch("builtins.input", return_value=str(zajecie["id"])):
            zajecia.zarezerwuj_zajecia("ania", self.dane)
        self.assertEqual(["ania"], zajecie["zapisani"])
        self.assertEqual(["ania"], json.loads(self.data_path.read_text())["zajecia"][0]["zapisani"])

        with patch("builtins.input", return_value=str(zajecie["id"])):
            zajecia.zarezerwuj_zajecia("bartek", self.dane)
        self.assertEqual(["ania"], zajecie["zapisani"])

    def test_anulowanie_rezerwacji(self):
        zajecie = self.dane["zajecia"][0]
        zajecie["zapisani"].append("ania")
        with patch("builtins.input", return_value=str(zajecie["id"])):
            zajecia.anuluj_rezerwacje("ania", self.dane)
        self.assertNotIn("ania", zajecie["zapisani"])


if __name__ == "__main__":
    unittest.main()
