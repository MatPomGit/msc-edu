# Pakiet zgłoszeniowy: EDUKACJA (IBE PIB)

P01 jest artykułem metodologicznym z ilustracją na danych zagregowanych i symulacjach. Nie przedstawia walidacji na danych pojedynczych studentów ani przyczynowego efektu wykładowcy.

- Manuskrypt: MSC-EDU-P01-Edukacja.docx.
- Dane autora i nota: MSC-EDU-P01-Autor.docx.
- Osobne pliki dla redakcji: [Rysunek-1.jpg](Rysunek-1.jpg) i [Tabela-1.jpg](Tabela-1.jpg), oba 300 DPI. PNG służy wyłącznie do odtworzenia pliku Word; tabela pozostaje edytowalna w manuskrypcie.
- [Oficjalne zasady zgłoszeń i formularz oświadczenia](https://ibe.edu.pl/pl/edukacja-dla-autorow/edukacja-zgloszenia).
- [Wytyczne redakcyjne](https://www.ibe.edu.pl/pl/edukacja-dla-autorow/edukacja-wytyczne-dla-autorow).
- [Profil czasopisma i opłaty](https://www.ibe.edu.pl/pl/edukacja-o-czasopismie/edukacja-informacje-o-kwartalniku).

Pliki Word są pochodnymi źródła ../main.tex i bibliografii ../references.bib. Zgłoszenie obejmuje tekst w języku polskim, dwujęzyczne tytuł, abstrakty i słowa kluczowe oraz bibliografię w stylu APA 7. Tekst mieści się w typowym limicie 10 000 słów dla prac teoretycznych. Podstawowa kategoria: artykuł metodologiczny, nie raport z pojedynczego badania na uczestnikach.

Adres zgłoszeń: kwartalnik.edukacja@ibe.edu.pl. Przed wysyłką autor podpisuje oficjalne oświadczenie i potwierdza oryginalność, status wcześniejszego udostępnienia, brak równoległego zgłoszenia i ewentualne deklaracje. Autor sprawdza też, czy rzeczywisty zakres wykorzystania AI mieści się w [polityce czasopisma](https://ibe.edu.pl/en/about-the-journal/ai-policy), i zatwierdza deklarację w tekście. Deklaracja powinna wskazać narzędzie, cel i zakres użycia. Nie należy ograniczać opisu do korekty języka, jeśli AI pomagała także opracować treść. W razie wątpliwości co do kwalifikowalności nie wysyłać pakietu przed wyjaśnieniem. Obecny manuskrypt zawiera informację o dostępności danych, ale nie deklarację AI. Nie dołączono podpisanego oświadczenia ani nie przeprowadzono wysyłki.

## Aktualizacja definicji metodologicznych E3.3 (2 stycznia 2027 r.)

Po niezależnej recenzji E3.2 uzupełniono definicje udziału odpowiedzi i odsetka odpowiedzi uprawnionych osób, w tym mianowniki i przypadek zerowego mianownika; doprecyzowano jednostkę odniesienia i centrowanie efektów w modelu retencji oraz definicje Bias i RMSE na wspólnym zbiorze poprawnych par. Zachowano wszystkie 13 numerowanych równań, bibliografię, dane, kod symulacji i wyniki.

Aktualny anonimowy DOCX: 36 stron, 6987 słów z bibliografią (bez tokenów OMML), 151 obiektów OMML, 13 równań numerowanych, 37 pozycji bibliograficznych, jedna tabela edytowalna i jeden rysunek. PDF: 25 stron. Eksport wykonano dotychczasowym generatorem, Pandoc 3.1.11.1 oraz stylem APA 7 o niezmienionym skrócie SHA-256. Budowa PDF Tectonic 0.17.0: trzy takie same ostrzeżenia nadmiernej szerokości wiersza jak w E3.1. Pięć testów regresji eksportu zakończyło się pomyślnie, w tym dwa nowe sprawdzające definicje i formuły. Nota autora pozostała niezmieniona.

Status: `NOT_SUBMITTED`. Przed scaleniem konieczna niezależna weryfikacja nowego HEAD; przed wysyłką nadal wymagane jest rozstrzygnięcie polityki AI i potwierdzenie autora. E3.1 i kontrola z 29 grudnia poniżej są zapisami historycznymi.

## Aktualizacja redakcyjno-metodologiczna E3.1 (historyczna) (2 stycznia 2027 r.)

Recenzja [PR #25](https://github.com/MatPomGit/msc-edu/pull/25) ujawniła, że starszy Word (9404 słowa) zawierał objaśnienia, których brakowało w kanonicznym LaTeX. Po redakcji pierwszy eksport miał 5744 słowa. Przywrócono w źródle istotne informacje o operacjonalizacji, założeniach i ograniczeniach, algorytmie rankingu ELA, regule wyboru, mechanizmie braków, wagach, kosztach, odzysku parametru retencji oraz zakresie reguły trzech. Nie przywracano mechanicznie całej rozwleklejszej wersji ani nie zmieniano modelu, danych, protokołu, bibliografii lub zapisanych wyników.

Anonimowy DOCX w E3.1: 35 stron, 6834 słowa z bibliografią (bez tokenów OMML), streszczenia 119 i 156 słów z nagłówkami; 37 pozycji bibliograficznych, 13 numerowanych równań, 133 obiekty OMML, jedna edytowalna tabela z sześcioma wierszami danych i jeden rysunek. Tytuł noty autora i właściwości głównego DOCX pochodzą z tego samego tytułu źródłowego, podpis rysunku zachowuje treść podpisu LaTeX. Zmieniono tylko tytuł noty, a pozostałe dane autora pozostawiono bez zmian. Generator zachowuje naprawę powtórzonego nagłówka, pustej kolumny równania i polskich dat dostępu. Użyto tego samego stylu APA 7 (SHA-256 podany poniżej).

PDF źródłowy: 24 strony; budowa Tectonic 0.17.0, trzy ostrzeżenia nadmiernej szerokości wiersza, maks. 12,26 pt. Podgląd wszystkich stron obu eksportów oraz kontrola tytułu, podpisu i struktury DOCX nie wykazały ucięć. Trzy testy regresji eksportu kontrolują zgodność tytułów, podpisu i równań oraz podstawową anonimizację. Symulacja E1.6 w recenzji E3.0 została odtworzona bajtowo; E3.1 nie zmienia skryptu ani wyników. Dane ELA nie zostały ponownie przeliczone.

Status: `NOT_SUBMITTED`. Przed scaleniem potrzebna niezależna weryfikacja poprawionego HEAD; przed wysyłką autor potwierdza tekst, zakres użycia AI oraz kwalifikowalność zgodnie z polityką redakcji (PR #24). Dane z 29 grudnia poniżej są zapisem historycznym.

## Kontrola wersji (29 grudnia 2026 r.)
Odbiór techniczny przygotowanego DOCX: 44 strony po renderowaniu, 9404 słowa tekstowe (wszystkie akapity i komórki, łącznie z bibliografią, bez tokenów OMML), 119 i 149 słów w streszczeniach PL/EN oraz po pięć słów kluczowych. Bibliografia zawiera 37 pozycji. Zachowano 172 obiekty OMML, w tym 14 numerowanych równań, jedną edytowalną tabelę (nagłówek i sześć wierszy danych) oraz rysunek. Oba JPG mają 300 DPI. Poprawiono powtórzony nagłówek tabeli i pustą kolumnę równania (10); w czterech źródłach bez daty dopisano datę odczytu i poprawiono oznaczenia b.d. w cytowaniach. Daty wprowadzono również do kanonicznej bibliografii. Wszystkie 44 strony porównano z wcześniejszym renderem, 9 zmienionych stron sprawdzono w pełnym rozmiarze.

Bezpośrednie dane autora i komentarze nie występują w kopii DOCX; jawne odwołania do dokumentów uczelni są źródłami przykładów i pozostają w cytowaniach. Nie usuwano ich ani nie potwierdzano pełnej anonimowości. Plik autora pozostawiono bez zmian. Status: gotowy do odbioru technicznego, **nie do wysyłki** przed rozstrzygnięciem zgodności z polityką AI i zweryfikowaniem deklaracji przez autora. Zasady redakcyjne, stronę zgłoszeń i politykę AI sprawdzono ponownie 29 grudnia 2026 r.

Eksport bazowy: `python scripts/export_edukacja.py --csl apa.csl --figure manuscripts/P01/submission/Rysunek-1.png --out manuscripts/P01/submission` (Pandoc 3.1.11.1 i python-docx). Styl: https://github.com/citation-style-language/styles/blob/master/apa.csl, SHA-256 użytego pliku: 3917def5fc951b104d64216c3373096042368b9704ba269ca83c14ebaba889fc. Przy ponownym eksporcie sprawdzić, czy tabela nie zawiera powtórzonego nagłówka i pustego wiersza, a równanie (10) pustej kolumny wyrównania (czerwony znak zastępczy); zachować lokalną formę b.d. oraz polską datę pobrania. Po odtworzeniu przeprowadzić nowy kontrolny render, nie nadpisywać odrębnej noty autora bez jego dyspozycji. Plik DOCX nie jest drugim kanonicznym źródłem artykułu.

## Aktualizacja kwalifikacji zgłoszenia (2 stycznia 2027 r.)
Ponownie sprawdzono [politykę AI IBE PIB](https://ibe.edu.pl/en/about-the-journal/ai-policy): dopuszczalne są pomoc językowa, przekład i analiza danych z opisem metody; AI nie może zastępować samodzielnej pracy nad koncepcją, interpretacją i wnioskami. Autor potwierdza rzeczywisty zakres, w tym przygotowanie tekstu, kodu i rycin, oraz kwalifikowalność manuskryptu; w razie wątpliwości wyjaśnia ją z redakcją przed zgłoszeniem. Nie poświadczać zakresu ograniczonego do redakcji językowej bez weryfikacji. Status zgłoszenia: HOLD.

Warunkowa alternatywa: [Assessment & Evaluation in Higher Education](https://www.tandfonline.com/journals/caeh20), profil ewaluacji szkolnictwa wyższego, ścieżka subskrypcyjna w czasopiśmie hybrydowym bez opcjonalnego APC za Open Access. Wymaga angielskiej adaptacji, weryfikacji aktualnych limitów i [polityki AI wydawcy](https://authorservices.taylorandfrancis.com/editorial-policies/using-ai-in-your-research-and-manuscript-preparations/). Zmiana czasopisma i ewentualne zgłoszenie pozostają odrębnymi decyzjami. Po każdej zmianie tekstu odtworzyć pakiet Word i skontrolować jego zgodność z bieżącym źródłem LaTeX.
