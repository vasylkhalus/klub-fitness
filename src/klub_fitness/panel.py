from .karnety import czy_karnet_aktywny, kup_karnet
from .konta import usun_uzytkownika_z_bazy
from .zajecia import (
    anuluj_rezerwacje,
    dodaj_zajecia_trener,
    wyswietl_harmonogram,
    zarezerwuj_zajecia,
)


def panel_uzytkownika(login: str, baza: dict):
    if baza["uzytkownicy"][login]["rola"] == "trener":
        panel_trenera(login, baza)
    else:
        panel_klubowicza(login, baza)


def panel_klubowicza(login: str, baza: dict):
    dane = baza["uzytkownicy"][login]

    while True:
        wyswietl_naglowek(login, dane)
        if czy_karnet_aktywny(dane):
            print(f"Status karnetu: Aktywny (ważny do {dane['karnet_do']})")
        else:
            print("Status karnetu: Brak aktywnego karnetu")
        print("1. Przeglądaj harmonogram zajęć")
        print("2. Zarezerwuj miejsce na zajęciach")
        print("3. Moje rezerwacje / Odwołaj rezerwację")
        print("4. Kup karnet")
        print("5. Usuń moje konto")
        print("6. Wyloguj")

        wybor = input("Wybór: ").strip()
        if wybor == "1":
            wyswietl_harmonogram(baza, login)
        elif wybor == "2":
            zarezerwuj_zajecia(login, baza)
        elif wybor == "3":
            anuluj_rezerwacje(login, baza)
        elif wybor == "4":
            kup_karnet(dane, baza)
        elif wybor == "5":
            if potwierdz_usuniecie_konta():
                usun_uzytkownika_z_bazy(login, baza)
                return
        elif wybor == "6":
            print("Wylogowano.")
            return
        else:
            print("Nieznana opcja.")


def panel_trenera(login: str, baza: dict):
    dane = baza["uzytkownicy"][login]

    while True:
        wyswietl_naglowek(login, dane)
        print("1. Przeglądaj harmonogram i listy zapisanych")
        print("2. Dodaj nowe zajęcia do harmonogramu")
        print("3. Wyświetl listę klubowiczów")
        print("4. Usuń klubowicza")
        print("5. Wyloguj")

        wybor = input("Wybór: ").strip()
        if wybor == "1":
            wyswietl_harmonogram(baza, login)
            wyswietl_zapisanych(baza)
        elif wybor == "2":
            dodaj_zajecia_trener(login, baza)
        elif wybor == "3":
            wyswietl_klubowiczow(baza)
        elif wybor == "4":
            usun_klubowicza(baza)
        elif wybor == "5":
            print("Wylogowano.")
            return
        else:
            print("Nieznana opcja.")


def wyswietl_naglowek(login: str, dane: dict):
    print(f"\n=== PANEL UŻYTKOWNIKA: {login.upper()} ({dane['rola']}) ===")


def potwierdz_usuniecie_konta() -> bool:
    odpowiedz = input("Czy na pewno chcesz usunąć konto? (tak/nie): ")
    return odpowiedz.strip().lower() == "tak"


def wyswietl_zapisanych(baza: dict):
    for zajecie in baza["zajecia"]:
        zapisani = ", ".join(zajecie["zapisani"]) or "brak"
        print(f"   -> Zapisani na [{zajecie['id']}] {zajecie['nazwa']}: {zapisani}")


def wyswietl_klubowiczow(baza: dict):
    print("\nLista klubowiczów:")
    for login, dane in baza["uzytkownicy"].items():
        if dane["rola"] != "klubowicz":
            continue
        status = "Nieaktywny"
        if czy_karnet_aktywny(dane):
            status = f"Aktywny (do {dane['karnet_do']})"
        print(f"- {login} (karnet: {status})")


def usun_klubowicza(baza: dict):
    login = input("Podaj login klubowicza do usunięcia: ").strip()
    if login not in baza["uzytkownicy"]:
        print("Błąd: Nie ma takiego użytkownika.")
    elif baza["uzytkownicy"][login]["rola"] != "klubowicz":
        print("Błąd: Możesz usuwać tylko konta klubowiczów.")
    else:
        usun_uzytkownika_z_bazy(login, baza)
