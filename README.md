# Klub Fitness

Konsolowy MVP do obsługi klubu fitness. Użytkownik może utworzyć konto klubowicza, zalogować się, przeglądać harmonogram i rezerwować zajęcia. Dane są przechowywane lokalnie w pliku `baza_klubu.json`.

## Wymagania

- Python 3.10 lub nowszy
- Aplikacja korzysta tylko z biblioteki standardowej; `pytest` z `requirements.txt` jest potrzebny do testów

## Uruchomienie

W katalogu głównym projektu:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python3 src/klub_fitness/main.py
```

Po uruchomieniu wybierz `1. Rejestracja`, utwórz konto klubowicza, następnie zaloguj się, kup karnet (opcja `4. Kup karnet`) i użyj opcji `2. Zarezerwuj miejsce na zajęciach`. Zakończ program opcją `4` w menu głównym. Zapisane dane pozostaną w `baza_klubu.json` także po ponownym uruchomieniu.

Rezerwacja wymaga aktywnego karnetu. Jeśli plik bazy jest uszkodzony, program zachowuje go pod nazwą `baza_klubu.uszkodzona-<data>.json` i tworzy nową bazę.

### Konto trenera

Założenie konta trenera wymaga kodu ustawionego przed uruchomieniem w zmiennej środowiskowej. Bez niej można zakładać tylko konta klubowiczów:

```bash
export KLUB_KOD_TRENERA="wybrany-kod"  # Windows PowerShell: $env:KLUB_KOD_TRENERA="wybrany-kod"
python3 src/klub_fitness/main.py
```

## Testy

Testy logiki (konta, karnety, zajęcia, baza) używają `pytest` i nie zmieniają pliku `baza_klubu.json`:

```bash
python -m pytest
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
tests/              testy pytest dla logiki aplikacji
pytest.ini          konfiguracja pytest
baza_klubu.json     trwałe dane aplikacji
requirements.txt    zależności projektu
```

## Jak czytać kod

Zacznij od `main.py`, który pokazuje główne menu. `panel.py` zawiera menu po zalogowaniu. Pozostałe pliki realizują konkretne zadania: `konta.py` obsługuje konta, `zajecia.py` harmonogram i zapisy, `karnety.py` karnety, a `baza.py` zapis i odczyt danych. Dane są zwykłymi słownikami i listami Pythona.

## Współpraca

Każda osoba może pracować nad osobnym modułem w `src/klub_fitness/`. Moduły danych (`baza.py`), logiki domenowej (`konta.py`, `zajecia.py`, `karnety.py`) i interfejsu (`main.py`, `panel.py`) są rozdzielone. Pracę integrujemy przez pull requesty.
