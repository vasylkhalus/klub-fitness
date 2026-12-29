from .baza import zapisz_baze
from .karnety import czy_karnet_aktywny


def znajdz_zajecia(lista_zajec: list, id_zajec: int) -> dict | None:
    for zajecie in lista_zajec:
        if zajecie["id"] == id_zajec:
            return zajecie
    return None


def nastepne_id(lista_zajec: list) -> int:
    return max((zajecie["id"] for zajecie in lista_zajec), default=0) + 1


def wczytaj_id(pytanie: str) -> int | None:
    """Zwraca podane ID albo None, gdy użytkownik anulował lub wpisał błędną wartość."""
    try:
        return int(input(pytanie).strip()) or None
    except ValueError:
        print("Błąd: Podaj poprawny numer ID.")
        return None


def wyswietl_harmonogram(baza: dict, aktualny_login: str | None = None):
    print("\n--- HARMONOGRAM ZAJĘĆ ---")
    if not baza["zajecia"]:
        print("Brak zaplanowanych zajęć w harmonogramie.")
        return

    for zajecie in baza["zajecia"]:
        limit = zajecie["limit_miejsc"]
        wolne = limit - len(zajecie["zapisani"])
        status = " [JESTEŚ ZAPISANY/A]" if aktualny_login in zajecie["zapisani"] else ""
        print(
            f"[{zajecie['id']}] {zajecie['nazwa']} | Termin: {zajecie['termin']} | "
            f"Trener: {zajecie['trener']} | Wolne miejsca: {wolne}/{limit}{status}"
        )


def zarezerwuj_zajecia(login: str, baza: dict):
    if not czy_karnet_aktywny(baza["uzytkownicy"][login]):
        print("Błąd: Rezerwacja wymaga aktywnego karnetu.")
        return

    wyswietl_harmonogram(baza, login)
    if not baza["zajecia"]:
        return

    wybrane_id = wczytaj_id("\nPodaj ID zajęć do rezerwacji (0 aby anulować): ")
    if wybrane_id is None:
        return

    zajecie = znajdz_zajecia(baza["zajecia"], wybrane_id)
    if zajecie is None:
        print("Błąd: Nie znaleziono zajęć o podanym ID.")
        return
    if login in zajecie["zapisani"]:
        print("Już jesteś zapisany/a na te zajęcia.")
        return
    if len(zajecie["zapisani"]) >= zajecie["limit_miejsc"]:
        print("Brak wolnych miejsc na wybrane zajęcia.")
        return

    zajecie["zapisani"].append(login)
    zapisz_baze(baza)
    print(f"Sukces! Zarezerwowano miejsce na: {zajecie['nazwa']} ({zajecie['termin']}).")


def anuluj_rezerwacje(login: str, baza: dict):
    moje_zajecia = [z for z in baza["zajecia"] if login in z["zapisani"]]
    if not moje_zajecia:
        print("\nNie jesteś zapisany/a na żadne zajęcia.")
        return

    print("\n--- TWOJE REZERWACJE ---")
    for zajecie in moje_zajecia:
        print(f"[{zajecie['id']}] {zajecie['nazwa']} | {zajecie['termin']}")

    wybrane_id = wczytaj_id("Podaj ID zajęć do odwołania (0 aby wrócić): ")
    if wybrane_id is None:
        return

    zajecie = znajdz_zajecia(moje_zajecia, wybrane_id)
    if zajecie is None:
        print("Błąd: Nie masz rezerwacji na zajęcia o tym ID.")
        return

    zajecie["zapisani"].remove(login)
    zapisz_baze(baza)
    print(f"Odwołano rezerwację na: {zajecie['nazwa']}.")


def dodaj_zajecia_trener(login: str, baza: dict):
    print("\n--- DODAWANIE NOWYCH ZAJĘĆ ---")
    nazwa = input("Nazwa zajęć: ").strip()
    termin = input("Termin (np. Czwartek 18:00): ").strip()
    if not nazwa or not termin:
        print("Błąd: Nazwa i termin nie mogą być puste.")
        return

    try:
        limit = int(input("Limit miejsc: ").strip())
    except ValueError:
        limit = 0
    if limit <= 0:
        print("Błąd: Limit miejsc musi być liczbą dodatnią.")
        return

    nowe_id = nastepne_id(baza["zajecia"])
    baza["zajecia"].append(
        {
            "id": nowe_id,
            "nazwa": nazwa,
            "termin": termin,
            "trener": login,
            "limit_miejsc": limit,
            "zapisani": [],
        }
    )
    zapisz_baze(baza)
    print(f"Dodano zajęcia '{nazwa}' (ID: {nowe_id}) do harmonogramu.")
