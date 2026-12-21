# Marcin F1 Hub 2.3

Centrum informacji F1 w Pythonie i Streamlit: Start, Weekend Center, Kalendarz, Wyniki, Klasyfikacje i Kierowcy. Wersja 2.3 dodaje ulubionych, linki do konkretnych widoków, statystyki wyścigu i podsumowanie weekendu.

## Sezon 2027

Otwórz **Kalendarz**. Widok **Cały sezon** pokazuje 24 rundy, a filtr **Sprinty** wybiera 10 weekendów. Rozwiń rundę, aby sprawdzić godziny pięciu sesji w Polsce lub przejść do oficjalnej strony Grand Prix. [Pełny harmonogram 2027](KALENDARZ_2027.md) zawiera też źródła i datę weryfikacji.

Lista rund i planowane godziny 2027 pochodzą z dołączonego pliku `data/calendar_2027.csv`. Każda sesja ma datę i godzinę UTC. Po instalacji harmonogram jest dostępny również przy awarii usług zewnętrznych. OpenF1 może aktualizować godziny dopasowanych sesji. Zmiany listy rund i odwołania wymagają aktualizacji pliku. Pozostałe sezony korzystają z Jolpica.

## Motyw jasny i ciemny

Po uruchomieniu aplikacji otwórz menu **⋮** w prawym górnym rogu. W ustawieniach motywu wybierz **Light** (jasny), **Dark** (ciemny) lub **System**, aby dopasować wygląd do urządzenia. Motyw obejmuje także karty, harmonogram, wyniki i oznaczenia ulubionych. [Instrukcja zmiany motywu w Streamlit](https://docs.streamlit.io/get-started/fundamentals/additional-features#theming)

## Uruchomienie na Windows

Wymagany Python 3.12 i połączenie z internetem. Otwórz PowerShell w wypakowanym folderze zawierającym `app.py`:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Otwórz `http://localhost:8501`. Nie trzeba aktywować środowiska PowerShell ani zmieniać ExecutionPolicy. Kolejne uruchomienia wymagają tylko ostatniego polecenia. Serwer zatrzymasz przez Ctrl+C.

## Linux / macOS

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m streamlit run app.py
```

`requirements.txt` przypina bezpośrednie zależności, a `requirements-lock.txt` zapisuje pełny zestaw użyty w testach na Pythonie 3.12. `tzdata` zapewnia bazę stref czasowych także na Windows. Przed inną wersją Pythona lub zmianą zależności uruchom testy.

## Funkcje wersji 2.3

- **Moi ulubieni** na ekranie Start pozwala zapisać jednego kierowcę i jeden zespół. Wybór działa w tej samej przeglądarce pod tym samym adresem aplikacji. Weekend Center wyróżnia ulubionych także wtedy, gdy są poza Top 5.
- **Udostępnij link** w widokach Weekend, Wyniki i Kierowcy otwiera pole z adresem gotowym do skopiowania. Link zachowuje sezon oraz wybraną rundę, sesję lub kierowcę. Publiczne udostępnianie wymaga adresu publicznego wdrożenia.
- **Wyniki wyścigu** pokazują start, pozycję w klasyfikacji, zmianę liczby miejsc oraz punkty przyznane w wyścigu. Pozycję startową 0, brak pozycji i brak klasyfikacji traktujemy jako brak podstaw do obliczenia zmiany miejsc. Wyniki Jolpica łączą pole startowe, klasyfikację i punkty w jednym rekordzie. W razie braku tej klasyfikacji OpenF1 może uzupełnić wyniki i siatkę. Punkty wyświetlają się po ich udostępnieniu przez Jolpica. [Dokumentacja wyników Jolpica](https://github.com/jolpica/jolpica-f1/blob/main/docs/endpoints/results.md) · [Dokumentacja OpenF1](https://openf1.org/docs/#starting-grid)
- **Podsumowanie weekendu** jest dostępne po wyścigu, gdy pojawią się wyniki. Pokazuje sklasyfikowane podium, pierwsze pole startowe, zwycięzcę kwalifikacji i największy awans. Uwzględnia remisy w awansie. Brakujące dane pomija.

## Komentarz Marcina

W pliku `data/comments.json` klucz określa sezon i numer rundy w postaci `sezon/runda`. Wartością jest Twój tekst w Markdown. Przykładowy format dla rundy 1 sezonu 2026:

```json
{
  "2026/1": "Tutaj wpisz własny komentarz do rundy."
}
```

Zapisz plik w UTF-8. Weekend Center wczyta wpis przy następnym odświeżeniu widoku. W wydaniu plik zaczyna się od pustego obiektu `{}`.

## Poprawki odziedziczone z 2.2

- Wspólny model statusów we wszystkich ekranach; rozpoczęcie wyścigu nie kończy już weekendu.
- Przy braku końca sesji: status „NIEPOTWIERDZONA”; przy braku poprawnej godziny: „BRAK GODZINY”. Aplikacja nie podstawia północy.
- Kalendarz zachowuje dostępność przy awarii klasyfikacji; pobierane są dane potrzebne aktualnemu ekranowi.
- Wyniki pozostają dostępne przy awarii opisów kierowców; wówczas wyświetlany jest numer zawodnika.
- Poprawione zespoły w zapasowych wynikach Jolpica oraz brak powielania statusu w miejscu czasu.
- Błędy API, ograniczenia dostępu i limity zapytań mają komunikaty inne niż brak publikacji wyników.
- Ostatnie poprawne odpowiedzi są zachowywane w bieżącej sesji użytkownika i jawnie oznaczane przy błędzie odświeżania. Ponowna próba po błędzie następuje najwcześniej po 60 sekundach.
- Odświeżanie otwartego widoku co 30 sekund, szczegóły czasu pobrania w „Aktualność danych”.
- Wybór sezonu od 2023 roku. Domyślnie otwiera się sezon 2027, a od 2028 roku sezon bieżący. Profile pokazują ostatnie pięć startów kierowcy i czytelne DNF/DSQ.
- Poprawione zaokrąglanie czasu, obsługa pustych danych, linki http/https, semantyczne nagłówki i układ małych ekranów.

## Ważne zasady interpretacji danych

„TRWA” i „ZAKOŃCZONA” wynikają z dat startu i końca opublikowanych przez OpenF1. Nie są niezależnym potwierdzeniem od sędziów; opóźnienia i korekty dostawcy mogą zmienić status. Przy braku godziny końca aplikacja pozostaje ostrożna — także dawna sesja może być niepotwierdzona. Wyniki można wtedy sprawdzić ręcznie na ekranie Wyniki.

Postęp weekendu liczy wyłącznie sesje z zakończeniem według OpenF1. Bez danych tego źródła nie jest zgadywany. Klasyfikacje w Weekend Center przedstawiają aktualny stan wybranego sezonu, nie stan po wybranej rundzie.

Odświeżanie ekranu co 30 sekund nie oznacza pobierania wszystkich danych co 30 sekund. Cache API ma TTL 180 sekund dla wyników, 300 dla kalendarza i klasyfikacji oraz 600 dla sesji i metadanych kierowców. Czas pobrania dotyczy odpowiedzi dostawcy, a nie czasu ostatniej sportowej aktualizacji. Puste wyniki też podlegają cache.

Ostatnia poprawna kopia jest przechowywana w pamięci sesji, nie na dysku. Nowa sesja przeglądarki lub restart procesu nie gwarantują zachowania tej kopii. Błędy są ponawiane z przerwą, bez zapętlania żądań. Jedno żądanie HTTP może być ponowione przy wybranych przejściowych błędach serwera; nie ma automatycznych ponowień dla 401, 403 i 429 w tym samym wywołaniu.

Dane publiczne pochodzą z [Jolpica](https://github.com/jolpica/jolpica-f1) i [OpenF1](https://openf1.org/). Dostęp do sesji live może być ograniczony przez dostawcę. Aplikacja nie obiecuje wyników po określonej liczbie minut i nie dodaje płatnej integracji live.

## Testy

W folderze aplikacji na Windows:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Na Linux/macOS użyj `.venv/bin/python`. Testy nie wymagają internetu. Obejmują logikę sesji, daty, formatowanie, walidację odpowiedzi, zachowanie danych przy awariach oraz sześć ekranów uruchomionych w prawdziwym Streamlit AppTest z kontrolowanymi odpowiedziami HTTP. Wynik weryfikacji wydania znajduje się w `VALIDATION.md`.

## Struktura

```text
app.py                  ekrany i okresowe odświeżanie
domain.py               wspólne reguły dat, statusów i formatowania
f1_api.py               zapytania, walidacja i cache API
services.py             normalizacja wyników i częściowe awarie
weekend.py              linki i statystyki wyścigu
favorites.py            preferencje zapisywane w przeglądarce
data/comments.json      komentarze do rund
ui.py                   style i komponenty
tests/test_app.py       testy regresyjne i ekranów
.streamlit/config.toml  ciemny motyw i wyłączone statystyki użycia
requirements.txt        przypięte bezpośrednie zależności
requirements-lock.txt   pełny zestaw zależności z testów
```

`data/news.json` pozostaje nieaktywnym przykładem na przyszłość. Przycisk X prowadzi do profilu autora.

## Wdrożenie

W Streamlit Community Cloud wskaż `app.py` jako plik startowy oraz Python 3.12 w konfiguracji wdrożenia. Zachowaj cały folder aplikacji, w tym `domain.py`, `services.py`, `f1_api.py` i `ui.py`. Udostępniona paczka nie została automatycznie opublikowana ani wdrożona na zewnętrzny hosting.
