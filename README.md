# Pracobot

Bo z pracą ciężko, a nie będę przecież ręcznie przeszukiwał wszystkich BIPów, to stworzyłem **Pracobota**.
Pracobot to program w Pythonie 3.13 do wyszukiwania ofert pracy z poznańskich źródeł BIP. Projekt zbiera ogłoszenia z kilku serwisów urzędowych, filtruje je po słowach kluczowych i zamierza zwracać tylko te oferty, które pasują do profilu stanowisk technicznych lub IT.


## Struktura projektu

- `main.py` - punkt wejścia programu, który inicjuje źródła i wywołuje pobieranie ofert
- `joboffer.py` - model danych dla pojedynczej oferty pracy
- `datasources` - katalog ze źródłem ofert

Każde źródło danych **musi** implementować funkcję `fetch_offers()` oraz zwracać set z ofertami.

## Model danych

Każda oferta jest reprezentowana przez klasę `JobOffer` z polami:

- `source` - identyfikator źródła
- `offer_id` - identyfikator ogłoszenia
- `title` - tytuł stanowiska
- `organization` - nazwa organizacji
- `published_at` - data publikacji
- `deadline_at` - termin składania ofert
- `url` - adres ogłoszenia

## Inne

W kodzie wykorzystywane są następujące zmienne środowiskowe do nagłówka `User-Agent`:

- `app_name`
- `version`
- `system_info`
- `contact`