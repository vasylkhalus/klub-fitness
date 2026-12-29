from datetime import date

import pytest

from klub_fitness import baza as modul_bazy


@pytest.fixture(autouse=True)
def plik_bazy(tmp_path, monkeypatch):
    """Kieruje zapis do pliku tymczasowego, aby testy nie zmieniały prawdziwej bazy."""
    sciezka = tmp_path / "baza.json"
    monkeypatch.setattr(modul_bazy, "PLIK_BAZY", sciezka)
    return sciezka


@pytest.fixture
def baza():
    return modul_bazy.domyslna_baza()


@pytest.fixture
def baza_z_karnetami(baza):
    """Baza z klubowiczami ania i bartek, którzy mają aktywne karnety."""
    for login in ("ania", "bartek"):
        baza["uzytkownicy"][login] = {
            "haslo": "",
            "rola": "klubowicz",
            "karnet_do": date.today().isoformat(),
        }
    return baza


@pytest.fixture
def wpisz(monkeypatch):
    """Podstawia kolejne odpowiedzi użytkownika w miejsce input()."""

    def _wpisz(*odpowiedzi):
        kolejne = iter(odpowiedzi)
        monkeypatch.setattr("builtins.input", lambda _="": next(kolejne))

    return _wpisz
