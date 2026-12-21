# 2.3 · Kalendarz 2027 — 21.12.2026

- Domyślny sezon 2027 z 24 Grand Prix, 10 sprintami i harmonogramem 120 sesji w czasie polskim.
- Pełna lista rund i filtr sprintów, linki do oficjalnych stron F1 oraz wspólne godziny sesji w nagłówkach i szczegółach weekendu.
- Dołączony plan sesji działa przy niedostępności API. Godziny mogą być aktualizowane przez OpenF1.

# 2.3 — 27.11.2026

- Poprawione wyświetlanie punktów w klasyfikacji kierowców i konstruktorów oraz w podglądzie na ekranie Start.
- Motyw jasny i ciemny do wyboru w menu aplikacji. Karty, wyniki i statusy dopasowują się do wybranej palety.
- Linki do weekendu, wyników sesji i profilu kierowcy.
- Zapisywanie ulubionego kierowcy oraz zespołu w przeglądarce i wyróżnianie ich w wynikach.
- Pole startowe, pozycja w klasyfikacji, zmiana miejsc i punkty w wynikach wyścigu.
- Podsumowanie weekendu z podium, pole position, wynikiem kwalifikacji i największym awansem.
- Sekcja „Komentarz Marcina” z treścią z `data/comments.json`.

# 2.2 — 11.09.2026

Wydanie naprawcze po audycie 2.1.

| Ustalenie audytu | Poprawka |
|---|---|
| Start sesji uznawany za koniec | Wspólne statusy; koniec zależny od `date_end`, nie od samego startu |
| Awaria jednej klasyfikacji usuwa wszystko | Niezależne źródła i ostatnia poprawna kopia w sesji |
| Brak zespołów w wynikach Jolpica | Adapter odczytuje `Constructor` |
| Nieruchome odliczanie | Fragment Streamlit odświeżany co 30 s |
| Utrata wyników przy błędzie opisów | Osobne pobieranie wyników i opisów kierowców |
| Awaria przedstawiana jako brak publikacji | Osobne stany i komunikaty dla błędów, limitów oraz pustych wyników |
| Niepełne daty i zgadywanie północy | Wspólny parser UTC, brak godziny pozostaje jawny |
| Brak walidacji struktury | Walidacja obiektów/list i normalizacja pól nullable |
| Ryzyko startu na Windows | `tzdata`, Python 3.12 i przypięte zależności |
| Zaokrąglenie `0:60.000` | Podział czasu po zaokrągleniu całkowitej liczby milisekund |

Dodatkowo: wybór sezonu 2023–rok bieżący, jawne czasy pobrania, retry z limitem, poprawione DNF/DSQ, wiele zespołów w sezonie, filtr niepotwierdzonych weekendów, bezpieczne protokoły linków, nagłówki HTML i układ kart na wąskich ekranach. Szczegóły i ograniczenia w README.
