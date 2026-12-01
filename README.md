# Klub Fitness

Konsolowy MVP do obsługi klubu fitness. Użytkownik może utworzyć konto klubowicza, zalogować się, przeglądać harmonogram i rezerwować zajęcia. Dane są przechowywane lokalnie w pliku `baza_klubu.json`.

## Wymagania

- Python 3.10 lub nowszy
- Brak zewnętrznych bibliotek (zależności są w `requirements.txt`)

## Uruchomienie

W katalogu głównym projektu:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python3 src/klub_fitness/main.py
```

Po uruchomieniu wybierz `1. Rejestracja`, utwórz konto klubowicza, następnie zaloguj się i użyj opcji `2. Zarezerwuj miejsce na zajęciach`. Zakończ program opcją `4` w menu głównym. Zapisane dane pozostaną w `baza_klubu.json` także po ponownym uruchomieniu.

## Testy

Testy używają `unittest` z biblioteki standardowej Pythona:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Układ projektu

```text
src/klub_fitness/   kod aplikacji podzielony na moduły
  main.py           menu i punkt wejścia
  baza.py           odczyt i zapis danych JSON
  konta.py          rejestracja i logowanie
  zajecia.py        harmonogram i rezerwacje
  karnety.py        obsługa karnetów
  panel.py          panel klubowicza i trenera
tests/              testy jednostkowe ścieżki MVP
baza_klubu.json     trwałe dane aplikacji
requirements.txt    zależności projektu
```

## Jak czytać kod

Zacznij od `main.py`, który pokazuje główne menu. `panel.py` zawiera menu po zalogowaniu. Pozostałe pliki realizują konkretne zadania: `konta.py` obsługuje konta, `zajecia.py` harmonogram i zapisy, `karnety.py` karnety, a `baza.py` zapis i odczyt danych. Dane są zwykłymi słownikami i listami Pythona.

## Współpraca

Każda osoba może pracować nad osobnym modułem w `src/klub_fitness/`. Moduły danych (`baza.py`), logiki domenowej (`konta.py`, `zajecia.py`, `karnety.py`) i interfejsu (`main.py`, `panel.py`) są rozdzielone. Pracę integrujemy przez pull requesty.
