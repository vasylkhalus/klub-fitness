from datetime import date, timedelta

import pytest

from klub_fitness.karnety import czy_karnet_aktywny, kup_karnet


def za_dni(dni):
    return (date.today() + timedelta(days=dni)).isoformat()


@pytest.mark.parametrize(
    "karnet_do, oczekiwane",
    [(None, False), (za_dni(-1), False), (za_dni(0), True), (za_dni(1), True)],
)
def test_waznosc_karnetu(karnet_do, oczekiwane):
    assert czy_karnet_aktywny({"karnet_do": karnet_do}) is oczekiwane


@pytest.mark.parametrize("wybor, dni", [("1", 30), ("2", 365)])
def test_zakup_ustawia_date_konca(baza, wpisz, wybor, dni):
    dane = {"karnet_do": None}
    wpisz(wybor)
    kup_karnet(dane, baza)
    assert dane["karnet_do"] == za_dni(dni)


@pytest.mark.parametrize("wybor", ["0", "9", "abc"])
def test_anulowanie_lub_zly_wybor_nie_kupuje_karnetu(baza, wpisz, wybor):
    dane = {"karnet_do": None}
    wpisz(wybor)
    kup_karnet(dane, baza)
    assert dane["karnet_do"] is None


def test_aktywnego_karnetu_nie_mozna_kupic_ponownie(baza, wpisz):
    dane = {"karnet_do": za_dni(5)}
    wpisz("2")
    kup_karnet(dane, baza)
    assert dane["karnet_do"] == za_dni(5)
