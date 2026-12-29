import json
from datetime import datetime
from pathlib import Path

PLIK_BAZY = Path(__file__).resolve().parents[2] / "baza_klubu.json"


def domyslna_baza() -> dict:
    """Zwraca początkowy schemat struktury JSON z przykładowym harmonogramem."""
    return {
        "uzytkownicy": {},
        "zajecia": [
            {
                "id": 1,
                "nazwa": "CrossFit",
                "termin": "Poniedziałek 18:00",
                "trener": "Marek Kowalski",
                "limit_miejsc": 10,
                "zapisani": [],
            },
            {
                "id": 2,
                "nazwa": "Joga / Mobility",
                "termin": "Środa 17:30",
                "trener": "Anna Nowak",
                "limit_miejsc": 12,
                "zapisani": [],
            },
            {
                "id": 3,
                "nazwa": "Trening Siłowy (FBW)",
                "termin": "Piątek 19:00",
                "trener": "Piotr Wiśniewski",
                "limit_miejsc": 8,
                "zapisani": [],
            },
        ],
    }


def czy_poprawna_struktura(dane) -> bool:
    return isinstance(dane, dict) and "uzytkownicy" in dane and "zajecia" in dane


def odloz_uszkodzony_plik():
    """Zmienia nazwę uszkodzonej bazy, aby kolejny zapis jej nie nadpisał."""
    znacznik = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    kopia = PLIK_BAZY.with_name(f"{PLIK_BAZY.stem}.uszkodzona-{znacznik}.json")
    PLIK_BAZY.rename(kopia)
    print(f"Uwaga: Plik bazy jest uszkodzony. Zachowano go jako {kopia.name}.")


def wczytaj_baze() -> dict:
    """Wczytuje bazę z pliku JSON lub tworzy nową według schematu."""
    if PLIK_BAZY.exists():
        try:
            dane = json.loads(PLIK_BAZY.read_text(encoding="utf-8"))
        except ValueError:  # niepoprawny JSON lub kodowanie
            dane = None
        if czy_poprawna_struktura(dane):
            return dane
        odloz_uszkodzony_plik()

    baza = domyslna_baza()
    zapisz_baze(baza)
    return baza


def zapisz_baze(baza: dict):
    """Zapisuje całą strukturę JSON do pliku."""
    with open(PLIK_BAZY, "w", encoding="utf-8") as plik:
        json.dump(baza, plik, indent=4, ensure_ascii=False)
