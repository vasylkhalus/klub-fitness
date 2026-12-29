import pytest

from klub_fitness.baza import wczytaj_baze
from klub_fitness.zajecia import (
    anuluj_rezerwacje,
    dodaj_zajecia_trener,
    zarezerwuj_zajecia,
)


def test_rezerwacja_jest_zapisywana_w_pliku(baza_z_karnetami, wpisz):
    wpisz("1")
    zarezerwuj_zajecia("ania", baza_z_karnetami)
    assert wczytaj_baze()["zajecia"][0]["zapisani"] == ["ania"]


def test_nie_mozna_zapisac_sie_dwa_razy(baza_z_karnetami, wpisz):
    wpisz("1", "1")
    zarezerwuj_zajecia("ania", baza_z_karnetami)
    zarezerwuj_zajecia("ania", baza_z_karnetami)
    assert baza_z_karnetami["zajecia"][0]["zapisani"] == ["ania"]


def test_nie_mozna_przekroczyc_limitu_miejsc(baza_z_karnetami, wpisz):
    baza_z_karnetami["zajecia"][0].update(limit_miejsc=1, zapisani=["ania"])
    wpisz("1")
    zarezerwuj_zajecia("bartek", baza_z_karnetami)
    assert baza_z_karnetami["zajecia"][0]["zapisani"] == ["ania"]


@pytest.mark.parametrize("wybor", ["0", "999", "abc", ""])
def test_niepoprawne_id_nic_nie_rezerwuje(baza_z_karnetami, wpisz, wybor):
    wpisz(wybor)
    zarezerwuj_zajecia("ania", baza_z_karnetami)
    assert all(z["zapisani"] == [] for z in baza_z_karnetami["zajecia"])


@pytest.mark.parametrize("karnet_do", [None, "2020-01-01"])
def test_rezerwacja_wymaga_aktywnego_karnetu(baza_z_karnetami, wpisz, karnet_do):
    baza_z_karnetami["uzytkownicy"]["ania"]["karnet_do"] = karnet_do
    wpisz("1")
    zarezerwuj_zajecia("ania", baza_z_karnetami)
    assert baza_z_karnetami["zajecia"][0]["zapisani"] == []


def test_anulowanie_usuwa_tylko_wlasna_rezerwacje(baza, wpisz):
    baza["zajecia"][0]["zapisani"] = ["ania", "bartek"]
    wpisz("1")
    anuluj_rezerwacje("ania", baza)
    assert baza["zajecia"][0]["zapisani"] == ["bartek"]


def test_nie_mozna_anulowac_zajec_bez_rezerwacji(baza, wpisz):
    baza["zajecia"][0]["zapisani"] = ["ania"]
    baza["zajecia"][1]["zapisani"] = ["bartek"]
    wpisz("2")
    anuluj_rezerwacje("ania", baza)
    assert baza["zajecia"][0]["zapisani"] == ["ania"]
    assert baza["zajecia"][1]["zapisani"] == ["bartek"]


def test_nowe_zajecia_dostaja_kolejne_id(baza, wpisz):
    wpisz("Pilates", "Czwartek 18:00", "5")
    dodaj_zajecia_trener("trener1", baza)
    assert baza["zajecia"][-1] == {
        "id": 4,
        "nazwa": "Pilates",
        "termin": "Czwartek 18:00",
        "trener": "trener1",
        "limit_miejsc": 5,
        "zapisani": [],
    }


def test_pierwsze_zajecia_dostaja_id_1(wpisz):
    baza = {"uzytkownicy": {}, "zajecia": []}
    wpisz("Pilates", "Czwartek 18:00", "5")
    dodaj_zajecia_trener("trener1", baza)
    assert baza["zajecia"][0]["id"] == 1


@pytest.mark.parametrize("limit", ["0", "-3", "abc"])
def test_niepoprawny_limit_nie_dodaje_zajec(baza, wpisz, limit):
    wpisz("Pilates", "Czwartek 18:00", limit)
    dodaj_zajecia_trener("trener1", baza)
    assert len(baza["zajecia"]) == 3


@pytest.mark.parametrize("nazwa, termin", [("", "Czwartek 18:00"), ("Pilates", "  ")])
def test_pusta_nazwa_lub_termin_nie_dodaje_zajec(baza, wpisz, nazwa, termin):
    wpisz(nazwa, termin, "5")
    dodaj_zajecia_trener("trener1", baza)
    assert len(baza["zajecia"]) == 3
