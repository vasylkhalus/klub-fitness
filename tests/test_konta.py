import pytest

from klub_fitness.konta import logowanie, rejestracja, usun_uzytkownika_z_bazy


@pytest.fixture
def baza_z_ania(baza, wpisz):
    wpisz("ania", "haslo123", "haslo123", "1")
    rejestracja(baza)
    return baza


@pytest.mark.parametrize(
    "odpowiedzi, rola",
    [(("1",), "klubowicz"), (("",), "klubowicz"), (("2", "tajny-kod"), "trener")],
)
def test_rejestracja_ustawia_role(baza, wpisz, monkeypatch, odpowiedzi, rola):
    monkeypatch.setenv("KLUB_KOD_TRENERA", "tajny-kod")
    wpisz("jan", "haslo123", "haslo123", *odpowiedzi)
    rejestracja(baza)
    assert baza["uzytkownicy"]["jan"]["rola"] == rola


@pytest.mark.parametrize("ustawiony, podany", [("tajny-kod", "zły"), ("", "")])
def test_bez_poprawnego_kodu_nie_powstaje_konto_trenera(
    baza, wpisz, monkeypatch, ustawiony, podany
):
    monkeypatch.setenv("KLUB_KOD_TRENERA", ustawiony)
    wpisz("jan", "haslo123", "haslo123", "2", podany)
    rejestracja(baza)
    assert baza["uzytkownicy"] == {}


def test_haslo_nie_jest_zapisane_jawnie(baza_z_ania):
    assert baza_z_ania["uzytkownicy"]["ania"]["haslo"] != "haslo123"


@pytest.mark.parametrize(
    "odpowiedzi",
    [
        ("",),
        ("jan", "abc"),
        ("jan", "haslo123", "inne123"),
    ],
    ids=["pusty login", "za krótkie hasło", "różne hasła"],
)
def test_bledne_dane_nie_tworza_konta(baza, wpisz, odpowiedzi):
    wpisz(*odpowiedzi)
    rejestracja(baza)
    assert baza["uzytkownicy"] == {}


def test_zajety_login_nie_nadpisuje_konta(baza_z_ania, wpisz):
    konto = dict(baza_z_ania["uzytkownicy"]["ania"])
    wpisz("ania", "nowe1234", "nowe1234", "2")
    rejestracja(baza_z_ania)
    assert baza_z_ania["uzytkownicy"]["ania"] == konto


@pytest.mark.parametrize(
    "login, haslo, wynik",
    [("ania", "haslo123", "ania"), ("ania", "zle", None), ("obcy", "haslo123", None)],
)
def test_logowanie(baza_z_ania, wpisz, login, haslo, wynik):
    wpisz(login, haslo)
    assert logowanie(baza_z_ania) == wynik


def test_usuniecie_konta_zwalnia_miejsca_na_zajeciach(baza_z_ania):
    zapisani = baza_z_ania["zajecia"][0]["zapisani"]
    zapisani.extend(["ania", "bartek"])
    usun_uzytkownika_z_bazy("ania", baza_z_ania)
    assert "ania" not in baza_z_ania["uzytkownicy"]
    assert zapisani == ["bartek"]
