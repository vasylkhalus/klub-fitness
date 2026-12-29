import hashlib
import hmac
import os

from .baza import zapisz_baze

MIN_DLUGOSC_HASLA = 4
ZMIENNA_KODU_TRENERA = "KLUB_KOD_TRENERA"


def zahashuj_haslo(haslo: str) -> str:
    return hashlib.sha256(haslo.encode("utf-8")).hexdigest()


def czy_poprawny_kod_trenera(kod: str) -> bool:
    """Bez ustawionego kodu w zmiennej środowiskowej nikt nie założy konta trenera."""
    oczekiwany_kod = os.environ.get(ZMIENNA_KODU_TRENERA, "")
    if not oczekiwany_kod:
        return False
    return hmac.compare_digest(kod.encode("utf-8"), oczekiwany_kod.encode("utf-8"))


def rejestracja(baza: dict):
    print("\n--- REJESTRACJA ---")
    uzytkownicy = baza["uzytkownicy"]
    login = input("Podaj nowy login: ").strip()

    if not login:
        print("Błąd: Login nie może być pusty.")
        return

    if login in uzytkownicy:
        print("Błąd: Użytkownik o takim loginie już istnieje.")
        return

    haslo = input("Podaj hasło: ").strip()
    if len(haslo) < MIN_DLUGOSC_HASLA:
        print(f"Błąd: Hasło musi mieć minimum {MIN_DLUGOSC_HASLA} znaki.")
        return

    powtorz_haslo = input("Powtórz hasło: ").strip()
    if haslo != powtorz_haslo:
        print("Błąd: Hasła nie są identyczne.")
        return

    print("Wybierz typ konta: 1 - Klubowicz | 2 - Trener")
    wybor_roli = input("Rola (domyślnie 1): ").strip()
    rola = "trener" if wybor_roli == "2" else "klubowicz"
    if rola == "trener" and not czy_poprawny_kod_trenera(input("Kod trenera: ").strip()):
        print("Błąd: Nieprawidłowy kod trenera.")
        return

    uzytkownicy[login] = {
        "haslo": zahashuj_haslo(haslo),
        "rola": rola,
        "karnet_do": None,
    }

    zapisz_baze(baza)
    print(f"Konto '{login}' ({rola}) zostało utworzone!")


def logowanie(baza: dict) -> str | None:
    """Zwraca login zalogowanego użytkownika albo None, gdy dane są błędne."""
    print("\n--- LOGOWANIE ---")
    login = input("Login: ").strip()
    haslo = input("Hasło: ").strip()

    dane = baza["uzytkownicy"].get(login)
    if dane is None or dane["haslo"] != zahashuj_haslo(haslo):
        print("Błąd: Nieprawidłowy login lub hasło.")
        return None

    print(f"\nZalogowano pomyślnie! Witaj w klubie, {login} (rola: {dane['rola']}).")
    return login


def usun_uzytkownika_z_bazy(login: str, baza: dict):
    """Usuwa użytkownika ze słownika oraz wypisuje go ze wszystkich zajęć."""
    if login not in baza["uzytkownicy"]:
        return

    del baza["uzytkownicy"][login]
    for zajecie in baza["zajecia"]:
        if login in zajecie["zapisani"]:
            zajecie["zapisani"].remove(login)

    zapisz_baze(baza)
    print(f"Konto '{login}' zostało trwale usunięte.")
