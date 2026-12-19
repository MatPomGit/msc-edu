# P01: eksploracyjne porównanie WWZ i WWB

**Status:** rzeczywista analiza opisowa zagregowanego pliku przekazanego przez właściciela; dobór rocznika, filtra i wag eksploracyjny po odczycie danych. Nie jest to analiza potwierdzająca ani walidacja jakości kształcenia.

## Dane i zakres

Plik `graduates-institution-data.csv`, SHA-256 `90dbc07dfdb773fc8ed0ddda9758d8228441c1d40bc73395ec54acd518c4420d`; źródło opisane w [secondary-data.md](secondary-data.md). Niezależne pobranie z oficjalnej strony ELA 19 grudnia 2026 r. potwierdziło ten sam SHA-256; zbiór pochodzi z edycji XI. Dane obejmują jednostki uczelnia–rok dyplomu–poziom studiów. Nie zawierają indywidualnych odpowiedzi studentów. Kody `U_WWZ_P1` i `U_WWB_P1` określają wskaźniki w pierwszym roku po dyplomie według dołączonego słownika. Liczba absolwentów `U_N` nie jest potwierdzonym mianownikiem każdego wskaźnika.

Punkt główny: rok dyplomu 2023, studia II stopnia (`U_POZIOM=2`), bez progu liczebności. Spośród 7 644 wierszy pliku wybrano 283, wszystkie z oboma wskaźnikami liczbowymi. Duplikaty identyfikatora uczelni w wybranym przekroju i ujemne wartości wskaźników są traktowane przez program jako błąd. W tym przekroju nie stwierdzono brakujących lub nieliczbowych wartości; 16 wartości WWB wynosi zero i pozostaje wynikiem źródłowym.

## Metoda

Dla każdego wskaźnika oblicza się udział innych uczelni z mniej korzystną wartością, dodając połowę udziału remisów i wyłączając porównanie uczelni z samą sobą. Skala 0–100 jest relatywna do badanego zestawu: dla WWZ wyższa wartość jest korzystniejsza, dla WWB niższa. Pozycja 1 odpowiada najwyższej ocenie, remisy otrzymują średnią pozycję. Wariantu tego **nie przedstawia się jako urzędowego rankingu DID**: inny może być zbiór uczelni i precyzja danych. Wynik DID 2025 opisuje [metodyka](https://ela.nauka.gov.pl/DID-metodyka-2025.pdf).

Łączymy obie składowe jako `S = w × ranga_WWZ + (1−w) × ranga_WWB` dla wag `w = 0; 0,25; 0,5; 0,75; 1`. Zmianę pozycji odnosimy do wariantu 0,5/0,5; dla każdej uczelni przedstawiamy większą z bezwzględnych zmian po przejściu do jednej ze skrajnych wag 0/1 i 1/0. Pozycje i remisy liczone są dokładnie na liczbach wymiernych. Maksymalizacja żadnego z tych wariantów nie oznacza poprawy kompetencji.

Warianty wrażliwości: (1) próg `U_N ≥ 50`, (2) rocznik 2022. Próg 50 jest arbitralnym filtrem eksploracyjnym, nie potwierdza precyzji ani nie określa mianowników WWZ/WWB. Rangi są obliczane ponownie w każdym zbiorze, więc porównanie ich liczb nie jest śledzeniem zmian tych samych uczelni. W żadnym wariancie nie usuwano zer WWB.

## Wyniki

| Wynik | 2023, wszystkie | 2023, U_N ≥ 50 | 2022, wszystkie |
| --- | ---: | ---: | ---: |
| Jednostki z dwiema wartościami | 283 | 245 | 281 |
| Wykluczone z powodu progu | 0 | 38 | 0 |
| Brak lub nieliczbowa wartość | 0 | 0 | 0 |
| Mediana WWZ | 0,86 | 0,86 | 0,84 |
| Mediana WWB | 0,59 | 0,59 | 0,53 |
| Wartości WWB równe zero | 16 | 9 | 15 |
| Mediana bezwzględnej różnicy pozycji WWZ i WWB | 38 | 35 | 33 |
| Mediana maksymalnej zmiany pozycji: 50/50 do jednej ze skrajnych wag | 27,5 | 24,5 | 27 |
| Maksymalna taka zmiana | 126,5 | 100,5 | 127,5 |
| Liczba jednostek ze zmianą co najmniej 20 pozycji | 185 | 144 | 178 |
| Jednostki niezdominowane w dwóch wskaźnikach | 1 | 2 | 3 |

Mediany opisują uczelnie, którym nadano równe wagi, nie przeciętnego absolwenta. Pozycje mogą mieć połówki wskutek remisów. Różnice pokazują wrażliwość na wybór kryterium w tych danych, a nie skutki zmiany polityki ani zmianę wyników w czasie.

## Odtwarzanie

Wymagany Python 3; skrypt nie wymaga pakietów zewnętrznych. Pliki źródłowe i raporty JSON pozostają lokalne do wyjaśnienia zasad redystrybucji. Przykład PowerShell:

```powershell
py scripts/analyze_ela_indicators.py --csv C:\ELA\graduates-institution-data.csv --year 2023 --level 2 --output C:\ELA\e15_2023.json
py scripts/analyze_ela_indicators.py --csv C:\ELA\graduates-institution-data.csv --year 2023 --level 2 --minimum 50 --output C:\ELA\e15_2023_n50.json
py scripts/analyze_ela_indicators.py --csv C:\ELA\graduates-institution-data.csv --year 2022 --level 2 --output C:\ELA\e15_2022.json
```

Skrypt raportuje wszystkie etapy doboru, sumę kontrolną pliku i identyfikatory liderów scenariuszy w lokalnym JSON. Niniejsze zestawienie świadomie nie odtwarza listy nazw ani indywidualnych wyników uczelni.

## Ograniczenia

Wyniki są uwarunkowane doborem kohorty, składem uczelni, zaokrągleniami i zakresem rejestrów; WWZ i WWB mogą dotyczyć różnych podpopulacji w ramach tego samego wiersza. Metodyka XI edycji wyjaśnia reguły agregacji; pełnych rzeczywistych mianowników uczelni nie odtworzono z agregatów. Zbiór nie mierzy wprost wiedzy, retencji, transferu, samoregulacji ani kompetencji społecznych. Wagi i próg dobrano eksploracyjnie. Nie obliczono przedziałów ufności: agregaty nie dostarczają wystarczających informacji o indywidualnym rozrzucie i zależnościach. Przyjęta metoda nie jest narzędziem do oceny wykładowców, ustalania przyczyn ani wartościowania życia absolwentów.
