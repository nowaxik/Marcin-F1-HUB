# Weryfikacja wydania 2.3

## Kalendarz 2027 · 21.12.2026

Wszystkie 34 testy przeszły. Sprawdzono m.in. kompletność 24 rund, kolejność pięciu sesji w każdej rundzie, 10 sprintów, godziny wyścigów w Polsce oraz widok kalendarza przy symulowanej awarii API. Godziny wszystkich 24 wyścigów, 24 kwalifikacji i 10 sprintów po przeliczeniu na czas toru porównano z oficjalną tabelą F1 z 9 grudnia.

## Poprzednie wydanie

Wersja z 27.11.2026. Środowisko testów obejmuje Windows, Python 3.12 i Streamlit 1.63.0.

- 32 testy automatyczne obejmują sześć ekranów, linki do rundy, sesji i kierowcy, wyróżnienie ulubionego, podsumowanie weekendu, remisy w awansie oraz wyniki zapasowe OpenF1. Test klasyfikacji potwierdza, że podgląd na ekranie Start oraz obie tabele klasyfikacji przekazują punkty do elementów HTML z pominięciem parsera Markdown.
- Skrypt preferencji przeszedł próbę zapisu, ponownego odczytu, wyczyszczenia i obsługi kolejnego renderowania na symulowanej pamięci przeglądarki.
- Testy ekranów używają kontrolowanych odpowiedzi API. Wbudowana przeglądarka zgłosiła przekroczenie czasu połączenia z lokalnym serwerem, więc wygląd oraz pełny przebieg zapisu ulubionych w przeglądarce pozostają do sprawdzenia na działającym wdrożeniu.
- W wydaniu z dwoma motywami Streamlit odczytał obie palety. W obliczeniach na kolorach używanych w CSS podstawowy i pomocniczy tekst, czerwone akcenty, status trwającej sesji i oznaczenia ulubionych osiągnęły co najmniej 4,5:1 na odpowiadających im tłach w obu paletach. Wbudowana przeglądarka nadal nie mogła połączyć się z lokalnym serwerem.
