import pytest

from klub_fitness.baza import domyslna_baza, wczytaj_baze, zapisz_baze


def test_brak_pliku_tworzy_domyslna_baze(plik_bazy):
    assert wczytaj_baze() == domyslna_baza()
    assert plik_bazy.exists()


def test_zapisane_dane_mozna_wczytac(baza):
    baza["zajecia"][0]["zapisani"].append("ania")
    zapisz_baze(baza)
    assert wczytaj_baze() == baza


@pytest.mark.parametrize("zawartosc", ["to nie jest json", '{"uzytkownicy": {}}', "123"])
def test_uszkodzony_plik_jest_zachowany(plik_bazy, zawartosc):
    plik_bazy.write_text(zawartosc, encoding="utf-8")
    assert wczytaj_baze() == domyslna_baza()
    kopie = list(plik_bazy.parent.glob("*.uszkodzona-*.json"))
    assert [kopia.read_text(encoding="utf-8") for kopia in kopie] == [zawartosc]
