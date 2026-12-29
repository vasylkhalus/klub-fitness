from datetime import date, timedelta

from .baza import zapisz_baze

RODZAJE_KARNETOW = {
    "1": ("miesięczny", 30),
    "2": ("roczny", 365),
}


def czy_karnet_aktywny(dane_uzytkownika: dict) -> bool:
    """Sprawdza, czy użytkownik posiada ważny karnet."""
    karnet_do = dane_uzytkownika.get("karnet_do")
    if not karnet_do:
        return False
    return date.today() <= date.fromisoformat(karnet_do)


def kup_karnet(dane: dict, baza: dict):
    if czy_karnet_aktywny(dane):
        print(f"\nMasz już aktywny karnet ważny do {dane['karnet_do']}.")
        print("Nowy karnet możesz kupić dopiero po wygaśnięciu obecnego.")
        return

    print("\n--- ZAKUP KARNETU ---")
    for numer, (typ, dni) in RODZAJE_KARNETOW.items():
        print(f"{numer}. Karnet {typ} ({dni} dni)")
    print("0. Anuluj")

    wybor = input("Wybierz rodzaj karnetu: ").strip()
    if wybor == "0":
        return
    if wybor not in RODZAJE_KARNETOW:
        print("Błąd: Nieprawidłowy wybór.")
        return

    typ, dni = RODZAJE_KARNETOW[wybor]
    dane["karnet_do"] = (date.today() + timedelta(days=dni)).isoformat()
    zapisz_baze(baza)
    print(f"Kupiono karnet {typ}! Ważny do: {dane['karnet_do']}.")
