# P01: wybór danych zastanych do studium przypadku

**Stan:** E1.4, wybór wstępny; odczyt plików i słownika `UNAVAILABLE`, wyniki `NOT_COLLECTED`. Ocena na podstawie publicznej dokumentacji dostępnej 18 grudnia 2026 r. Dane rzeczywiste nie zostały pobrane ani przeanalizowane.

## Wybór i pytanie

Głównym kandydatem jest [ELA, strefa eksperta: dane źródłowe](https://ela.nauka.gov.pl/pl/experts/source-data), zbiór absolwentów na poziomie uczelni, wraz z jego słownikiem. Jako alternatywę z tej samej edycji rozpatrzyć poziom kierunku; wybrać go dopiero po sprawdzeniu identyfikatorów, braków i porównywalności. ELA podaje, że używa danych administracyjnych ZUS i POL-on ([opis systemu](https://ela.nauka.gov.pl/pl/home)). Zgodnie z [instrukcją cytowania](https://ela.nauka.gov.pl/pl/citation) wskazana dla absolwentów jest edycja 11 z 2026 r.; numer edycji i datę pobrania trzeba potwierdzić w rzeczywistych plikach.

Pytanie studium: jak zmienia się opis sytuacji ekonomicznej absolwentów, gdy wynik wyłącznie dotyczący zarobków zestawi się z odrębnym wskaźnikiem bezrobocia, przy uwzględnieniu kontekstu i zakresu danych? Analiza opisuje rozbieżności w dostępnych odczytach, nie rozstrzyga o ogólnej jakości studiów ani o przyczynowym wpływie uczelni. W szczególności nie wykazuje, że dana uczelnia maksymalizowała wskaźnik ani że rozbieżność wskazuje na manipulację.

## Źródła i ograniczenie dostępu

| Materiał | Dostęp i status |
| --- | --- |
| [Lista plików ELA](https://ela.nauka.gov.pl/pl/experts/source-data) | Strona udostępnia osobne słowniki i pliki CSV na poziomie kierunku, uczelni i kraju. |
| [Uczelnie: wskaźniki CSV](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-institution-data.csv) | Adres opublikowany na stronie ELA; próba odczytu przez narzędzie przeglądu nie powiodła się. Zawartość, wersja, wymiary, kodowanie, wielkość i hash niezweryfikowane. |
| [Uczelnie: słownik XLSX](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-institution-dictionary.xlsx) | Adres opublikowany przez ELA; nie udało się odczytać pliku. Nazwy kolumn i wartości braków nie są znane. |
| [Kierunki: wskaźniki CSV](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-major-data.csv) i [słownik XLSX](https://ela.nauka.gov.pl/sla-server/v6.0/dataExperts/graduates/graduates-major-dictionary.xlsx) | Alternatywa na poziomie programu; treść plików niezweryfikowana. |
| [Opis badania ELA X, 2025](https://ela.nauka.gov.pl/ELA10_opis_badania_20250625.pdf) | Dokument historycznej edycji pomocny w rozpoznaniu definicji, nie automatycznie słownik edycji 11. |
| [Metodyka DID 2025](https://ela.nauka.gov.pl/DID-metodyka-2025.pdf) | Udokumentowany przykład wykorzystania WWZ i WWB do rankingu; opis dotyczy tej edycji, a nie wszystkich zastosowań i nie jest zbiorem obserwacji do analizy ELA 11. |
| [Zasady przywoływania ELA](https://ela.nauka.gov.pl/pl/citation) | ELA wskazuje wymagane dane bibliograficzne. Odrębnych warunków licencyjnych, zakresu redystrybucji i konieczności utrwalania plików nie potwierdzono; sprawdzić przed zapisaniem kopii lub publikacją. |

Narzędzie wyszukiwania udostępniło stronę i metodologię, lecz bezpośrednie próby odczytu CSV/XLSX zakończyły się błędem dostępu. Sprawdzenie za pomocą przeglądarki było niedostępne w bieżącym środowisku. To nie jest dowód, że pliki są niedostępne publicznie. Nie przypisuje się im niezweryfikowanych kolumn ani liczebności.

## Jednostki, zmienne i mianowniki

Źródło oferuje dane zbiorowe na poziomie uczelni, kierunku i kraju. Dokładny klucz pojedynczego wiersza w wybranym CSV, w tym rocznik dyplomu, poziom i forma studiów oraz horyzont od dyplomu, wymaga odczytu słownika. Podstawowe kandydaty to względny wskaźnik zarobków (WWZ), względny wskaźnik bezrobocia (WWB), liczba absolwentów i, jeśli dostępne z odpowiednią definicją, doświadczenie pracy przed dyplomem. Nie zakłada się, że występują w tej samej tabeli lub są porównywalne między edycjami.

Według [opisu edycji X](https://ela.nauka.gov.pl/ELA10_opis_badania_20250625.pdf), s. 31, WWZ odnosi średnie zarobki osoby do średnich zarobków w jej powiecie zamieszkania w badanym okresie; raport podaje średnią takich proporcji. Definicję, uwzględnioną populację i mianownik dla aktualnego pliku zweryfikować w jego słowniku. WWB odnosi ryzyko bezrobocia do lokalnej stopy, zgodnie z odpowiednią metodyką danej edycji; sprawdzić szczególnie zerowe i brakujące wartości mianownika oraz sposób agregacji. Liczba absolwentów grupy nie musi być mianownikiem każdego wskaźnika. Jednostki: wskaźniki względne są bezwymiarowe; czas i płace, o ile użyte, zachowują jednostki źródła.

W [metodyce DID 2025](https://ela.nauka.gov.pl/DID-metodyka-2025.pdf) pozycja uczelni powstaje z pozycji względem pozostałych uczelni w WWZ i WWB, z wagami po 50%. Analiza tego konkretnego zastosowania może porównać profil obu składowych z jedną wartością syntetyczną i pokazać wpływ wag; nie wolno utożsamiać tego rankingu z całą działalnością dydaktyczną ani zakładać, że system ELA jako całość ogranicza się do niego.

## Kryteria kwalifikacji danych i plan odtworzenia

1. Pobrać CSV i słownik z tej samej edycji, zapisać źródłowe URL, datę, wersję, rozmiar, SHA-256 i warunki użycia. Sprawdzić rzeczywiste nagłówki, kodowanie, format liczb i identyfikatory.
2. Ustalić jeden rocznik, poziom agregacji, poziom studiów i horyzont po dyplomie dopiero po sprawdzeniu pokrycia. Odróżnić brak, wyłączenie, wartość niewyznaczalną i zero; nie imputować zera. Zaraportować liczbę jednostek po każdym filtrze oraz dostępne mianowniki.
3. Porównać WWZ i WWB dla tej samej populacji i horyzontu, bez łączenia wierszy o nieuzasadnionej zgodności kluczy. Reguła wyższy WWZ i niższy WWB dotyczy interpretacji tych wskaźników w ELA, nie pełnego celu kształcenia. Zestawić profil ze scenariuszami wag i przedstawić stabilność, bez wartościowania pojedynczych osób.
4. Jeśli danych nie da się wiarygodnie odczytać lub połączyć, zapisać stan i użyć innego dostępnego źródła po ponownej ocenie; nie wypełniać luk danymi pozornymi. Symulacje pozostają oddzielnym materiałem i nie zastępują danych empirycznych.
5. Udokumentować wersję kodu Python, komendy, filtry i wynikowy hash artefaktów. Współczynniki, progi i wagi wybierane po obejrzeniu danych oznaczać jako eksploracyjne. Nie generować przedziałów ufności z samego agregatu bez informacji lub modelu pozwalających je oszacować.

## Zakres wniosków

ELA nie mierzy wprost retencji, transferu, samoregulacji, kompetencji społecznych ani ogólnej jakości życia. Brak ich w raporcie nie dowodzi ich niskiego poziomu. Wynagrodzenia i bezrobocie opisują określone wyniki ekonomiczne, zależne również od regionu, selekcji, doświadczenia i zakresu rejestrów; normalizacja regionalna nie usuwa wszystkich różnic. Poziom uczelni może ukrywać różnice między kierunkami. Dane zbiorowe nie dają podstaw do wniosków o cechach osoby, psychometrycznej trafności indywidualnych pomiarów czy przyczynowym efekcie wykładowcy.


## Audyt lokalnych plików

Do inwentaryzacji plików pobranych z ELA przygotowano `scripts/audit_ela.py`. Narzędzie odczytuje CSV i XLSX, oblicza sumy SHA-256, liczy wiersze oraz puste pola i wyszukuje w słowniku wiersze dotyczące WWZ/WWB. Puste pole to tylko jedna z możliwych reprezentacji braku. Dopasowanie tekstowe nie potwierdza definicji, mianowników, zakresu ani praw użycia; wymagane jest ich sprawdzenie w rzeczywistym słowniku.

Przykład w PowerShell, po pobraniu obu plików do katalogu roboczego i zainstalowaniu `openpyxl`:

```powershell
py -m pip install openpyxl
py scripts/audit_ela.py --csv C:\ELA\graduates-institution-data.csv --dictionary C:\ELA\graduates-institution-dictionary.xlsx --output C:\ELA\audyt_ela.json
```

Pliki wejściowe i raport lokalny pozostają poza repozytorium do czasu sprawdzenia warunków ich wykorzystania. Poprawność narzędzia sprawdza się na jawnie syntetycznych próbkach; nie są one danymi ELA. Sam audyt nie potwierdza wykonalności analizy, dopóki pliki nie zostaną odczytane.
