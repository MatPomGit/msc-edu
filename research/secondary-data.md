# P01: wybór danych zastanych do studium przypadku

**Stan:** pliki dostarczone przez właściciela odczytano 18 grudnia 2026 r.; przeprowadzono kontrolę struktury i kompletności oraz [eksploracyjną analizę porównawczą](ela-indicator-analysis.md). Dobór ELA jako studium wykonalny dla opisanych niżej ograniczeń. Pochodzenie deklarowane jako ELA; zgodność bajtów z bieżącym serwerem i edycja samych plików nie zostały niezależnie potwierdzone.

## Wybór i pytanie

Głównym kandydatem jest [ELA, strefa eksperta: dane źródłowe](https://ela.nauka.gov.pl/pl/experts/source-data), zbiór absolwentów na poziomie uczelni, wraz z jego słownikiem. Jako alternatywę z tej samej edycji rozpatrzyć poziom kierunku; wybrać go dopiero po sprawdzeniu identyfikatorów, braków i porównywalności. ELA podaje, że używa danych administracyjnych ZUS i POL-on ([opis systemu](https://ela.nauka.gov.pl/pl/home)). Zgodnie z [instrukcją cytowania](https://ela.nauka.gov.pl/pl/citation) wskazana dla absolwentów jest edycja 11 z 2026 r.; numer edycji i datę pobrania trzeba potwierdzić w rzeczywistych plikach.

Pytanie studium: jak zmienia się opis sytuacji ekonomicznej absolwentów, gdy wynik wyłącznie dotyczący zarobków zestawi się z odrębnym wskaźnikiem bezrobocia, przy uwzględnieniu kontekstu i zakresu danych? Analiza opisuje rozbieżności w dostępnych odczytach, nie rozstrzyga o ogólnej jakości studiów ani o przyczynowym wpływie uczelni. W szczególności nie wykazuje, że dana uczelnia maksymalizowała wskaźnik ani że rozbieżność wskazuje na manipulację.

## Źródła i ograniczenie dostępu

| Materiał | Dostęp i status |
| --- | --- |
| [Lista plików ELA](https://ela.nauka.gov.pl/pl/experts/source-data) | Strona udostępnia osobne słowniki i pliki CSV na poziomie kierunku, uczelni i kraju. |
| [Uczelnie: wskaźniki CSV](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-institution-data.csv) | Adres opublikowany przez ELA; lokalny plik dostarczył właściciel. Strukturę i hash sprawdzono poniżej; tożsamość z bieżącym plikiem na serwerze i edycja pozostają do potwierdzenia. |
| [Uczelnie: słownik XLSX](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-institution-dictionary.xlsx) | Adres opublikowany przez ELA; lokalny słownik dostarczył właściciel. Wybrane opisy zmiennych odczytano poniżej; wszystkie możliwe kody braków i pochodzenie wersji nadal wymagają weryfikacji. |
| [Kierunki: wskaźniki CSV](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-major-data.csv) i [słownik XLSX](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-major-dictionary.xlsx) | Alternatywa na poziomie programu; treść plików niezweryfikowana. |
| [Opis badania ELA X, 2025](https://ela.nauka.gov.pl/ELA10_opis_badania_20250625.pdf) | Dokument historycznej edycji pomocny w rozpoznaniu definicji, nie automatycznie słownik edycji 11. |
| [Metodyka DID 2025](https://ela.nauka.gov.pl/DID-metodyka-2025.pdf) | Udokumentowany przykład wykorzystania WWZ i WWB do rankingu; opis dotyczy tej edycji, a nie wszystkich zastosowań i nie jest zbiorem obserwacji do analizy ELA 11. |
| [Zasady przywoływania ELA](https://ela.nauka.gov.pl/pl/citation) | ELA wskazuje wymagane dane bibliograficzne. Odrębnych warunków licencyjnych, zakresu redystrybucji i konieczności utrwalania plików nie potwierdzono; sprawdzić przed zapisaniem kopii lub publikacją. |

Początkowo bezpośredni odczyt internetowy CSV/XLSX nie powiódł się; później pliki dostarczył właściciel. Poniżej i w tabeli wyżej odróżnia się ich lokalny audyt od niezależnego pobrania ze źródła.

## Wynik rzeczywistego odczytu plików

Pliki przekazał właściciel w rozmowie. Dane są agregatami, a nie rekordami indywidualnych osób. Audytowano pliki lokalnie; nie dodano ich do repozytorium.

| Plik | Rozmiar | SHA-256 |
| --- | ---: | --- |
| `graduates-institution-data.csv` | 49 056 346 bajtów | `90dbc07dfdb773fc8ed0ddda9758d8228441c1d40bc73395ec54acd518c4420d` |
| `graduates-institution-dictionary.xlsx` | 64 145 bajtów | `f1fca3a05818ac486b97c7353d0b47c68fd9d1309581b93a8874422af279a915` |

CSV: UTF-8 z obsługą BOM, separator średnik, przecinek dziesiętny; 7 644 wiersze danych i 2 285 kolumn. Obserwowane lata ukończenia: 2014–2024. W całym pliku kombinacja `U_ROKDYP`, `U_UCZELNIA_ID` i `U_POZIOM` jest unikatowa: 7 644 kluczy i 0 powtórzeń. Nie dowodzi to tożsamości populacji składowych wskaźników.

Słownik zawiera jeden arkusz „Sheet 1”. Potwierdzone nazwy i opisy:

| Kolumna | Opis ze słownika | Uwagi |
| --- | --- | --- |
| `U_ROKDYP` | Rok ukończenia studiów | Identyfikator rocznika. |
| `U_UCZELNIA_ID` | Numer identyfikacyjny szkoły wyższej | Identyfikator jednostki. |
| `U_POZIOM` | Stopień ukończonych studiów | W pliku występują wartości 1, 2 i JM. |
| `U_N` | Liczba absolwentów | Nie musi być mianownikiem WWZ lub WWB. |
| `U_N_WZUS` | Liczba absolwentów występujących w rejestrach ZUS w okresie objętym badaniem | Nie zakłada się, że jest liczbą obserwacji każdego z dwóch wskaźników. |
| `U_WWZ_P1` | Względny Wskaźnik Zarobków absolwentów w pierwszym roku po uzyskaniu dyplomu | Wynik bezwymiarowy; wyższy oznacza wyższy względny poziom zarobków. |
| `U_WWB_P1` | Względny Wskaźnik Bezrobocia absolwentów w pierwszym roku po uzyskaniu dyplomu | Wynik bezwymiarowy; niższy oznacza niższe względne ryzyko bezrobocia. |

Przekrój demonstracyjny, dobrany eksploracyjnie po odczycie: rocznik 2023, `U_POZIOM=2`, pierwszy rok po dyplomie. Zawiera 283 wiersze i 283 różne identyfikatory uczelni. W obu kolumnach P1 wszystkie 283 wartości dają się odczytać jako liczby dziesiętne; 16 wartości WWB wynosi dokładnie zero, a żadna wartość WWZ nie jest zerowa. W tym przekroju `U_N` mieści się w przedziale 11–3374, `U_N_WZUS` w przedziale 11–3147. Brak pustych lub nieliczbowych pól w tych dwóch kolumnach tego przekroju nie potwierdza braku innych ograniczeń, błędów ani selekcji. Zero pozostaje wartością źródłową, nie jest automatycznie brakiem i wymaga interpretacji według właściwej metodyki.

Technicznie można porównać obie kolumny w tych samych wierszach, bez łączenia różnych plików. Jest to **wykonalne studium opisowe**, nie walidacja trafności indywidualnego pomiaru ani ocena przyczynowego wkładu uczelni. Dostarczony słownik podaje opisy, ale nie ujawnia tu pełnych osobnych mianowników i sposobów wyłączeń dla WWZ oraz WWB; nie wolno traktować ich jako ustalonych. Edycja plików i prawa redystrybucji pozostają do potwierdzenia. Porównanie różnych kierunków, innych roczników i obliczanie przedziałów dla wskaźników wymaga dalszych danych i założeń.

## Jednostki, zmienne i mianowniki

Źródło oferuje dane zbiorowe na poziomie uczelni, kierunku i kraju. W pliku uczelni potwierdzono kombinację rocznika, identyfikatora uczelni i poziomu studiów oraz kolumny WWZ i WWB dla pierwszego roku. Nie ustalono kluczy na poziomie kierunku ani porównywalności między edycjami.

Według [opisu edycji X](https://ela.nauka.gov.pl/ELA10_opis_badania_20250625.pdf), s. 31, WWZ odnosi średnie zarobki osoby do średnich zarobków w jej powiecie zamieszkania w badanym okresie; raport podaje średnią takich proporcji. Słownik dostarczonego pliku potwierdza nazwę wskaźnika, lecz nie podaje w badanym wpisie pełnej definicji, uwzględnionej populacji ani mianownika; zweryfikować je dla właściwej edycji. WWB odnosi ryzyko bezrobocia do lokalnej stopy, zgodnie z odpowiednią metodyką danej edycji; sprawdzić szczególnie zerowe i brakujące wartości mianownika oraz sposób agregacji. Liczba absolwentów grupy nie musi być mianownikiem każdego wskaźnika. Jednostki: wskaźniki względne są bezwymiarowe; czas i płace, o ile użyte, zachowują jednostki źródła.

W [metodyce DID 2025](https://ela.nauka.gov.pl/DID-metodyka-2025.pdf) pozycja uczelni powstaje z pozycji względem pozostałych uczelni w WWZ i WWB, z wagami po 50%. Analiza tego konkretnego zastosowania może porównać profil obu składowych z jedną wartością syntetyczną i pokazać wpływ wag; nie wolno utożsamiać tego rankingu z całą działalnością dydaktyczną ani zakładać, że system ELA jako całość ogranicza się do niego.

## Kryteria kwalifikacji danych i plan odtworzenia

1. Potwierdzić edycję i pochodzenie dostarczonych CSV i słownika oraz warunki ich użycia. Zachować udokumentowane rozmiary, SHA-256, kodowanie, separator i identyfikatory; sprawdzić inne niż puste kody braków.
2. Ustalić jeden rocznik, poziom agregacji, poziom studiów i horyzont po dyplomie dopiero po sprawdzeniu pokrycia. Odróżnić brak, wyłączenie, wartość niewyznaczalną i zero; nie imputować zera. Zaraportować liczbę jednostek po każdym filtrze oraz dostępne mianowniki.
3. Porównać WWZ i WWB dla tej samej populacji i horyzontu, bez łączenia wierszy o nieuzasadnionej zgodności kluczy. Reguła wyższy WWZ i niższy WWB dotyczy interpretacji tych wskaźników w ELA, nie pełnego celu kształcenia. Zestawić profil ze scenariuszami wag i przedstawić stabilność, bez wartościowania pojedynczych osób.
4. Jeśli danych nie da się wiarygodnie odczytać lub połączyć, zapisać stan i użyć innego dostępnego źródła po ponownej ocenie; nie wypełniać luk danymi pozornymi. Symulacje pozostają oddzielnym materiałem i nie zastępują danych empirycznych.
5. Udokumentować wersję kodu Python, komendy, filtry i wynikowy hash artefaktów. Współczynniki, progi i wagi wybierane po obejrzeniu danych oznaczać jako eksploracyjne. Nie generować przedziałów ufności z samego agregatu bez informacji lub modelu pozwalających je oszacować.

## Zakres wniosków

ELA nie mierzy wprost retencji, transferu, samoregulacji, kompetencji społecznych ani ogólnej jakości życia. Brak ich w raporcie nie dowodzi ich niskiego poziomu. Wynagrodzenia i bezrobocie opisują określone wyniki ekonomiczne, zależne również od regionu, selekcji, doświadczenia i zakresu rejestrów; normalizacja regionalna nie usuwa wszystkich różnic. Poziom uczelni może ukrywać różnice między kierunkami. Dane zbiorowe nie dają podstaw do wniosków o cechach osoby, psychometrycznej trafności indywidualnych pomiarów czy przyczynowym efekcie wykładowcy.


## Audyt lokalnych plików

Do inwentaryzacji plików pobranych z ELA przygotowano `scripts/audit_ela.py`. Narzędzie odczytuje CSV i XLSX, oblicza sumy SHA-256, liczy wiersze oraz puste pola i wyszukuje w słowniku wiersze dotyczące WWZ/WWB. Puste pole to tylko jedna z możliwych reprezentacji braku. Dopasowanie tekstowe nie potwierdza definicji, mianowników, zakresu ani praw użycia; wymagane jest ich sprawdzenie w rzeczywistym słowniku.

Przykład w PowerShell, po umieszczeniu obu plików w katalogu roboczym i zainstalowaniu `openpyxl`:

```powershell
py -m pip install openpyxl
py scripts/audit_ela.py --csv C:\ELA\graduates-institution-data.csv --dictionary C:\ELA\graduates-institution-dictionary.xlsx --output C:\ELA\audyt_ela.json
```

Pliki wejściowe i raport lokalny pozostają poza repozytorium do czasu sprawdzenia warunków ich wykorzystania. Poprawność narzędzia sprawdza się na jawnie syntetycznych próbkach; nie są one danymi ELA. Audyt danych potwierdza techniczną możliwość opisanego porównania; nie potwierdza trafności szerszych wniosków ani praw redystrybucji.


Lokalną kontrolę przekroju i unikatowości kluczy można odtworzyć bez kopiowania danych do repozytorium:

```powershell
py scripts/check_ela_feasibility.py --csv C:\ELA\graduates-institution-data.csv --year 2023 --level 2
```

Skrypt raportuje wszystkie klucze i liczbowe wartości w przekroju. Nie rozstrzyga tożsamości mianowników ani przyczyn obserwowanych wartości.
