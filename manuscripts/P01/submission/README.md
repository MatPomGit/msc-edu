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

## Aktualizacja redakcyjna (2 stycznia 2027 r.)

Tekst źródłowy po redakcji językowej i nowy anonimowy eksport DOCX są zgodne z aktualnym `main.tex` (tytuł „Kiedy miara zastępuje cel?”). Eksport: 31 stron, 5744 słowa z bibliografią, bez tokenów OMML, streszczenia 119 i 156 słów z nagłówkami; 37 pozycji bibliograficznych, 13 numerowanych równań, 124 obiekty OMML, jedna edytowalna tabela z sześcioma wierszami danych i jeden rysunek. Zachowano cytowania, równania, treść tabeli i wyniki liczbowe. Ponowny eksport używa tego samego stylu APA 7 (SHA-256 podany poniżej), automatycznie usuwa powtórzenie nagłówka i pustą kolumnę równania oraz przywraca lokalne oznaczenia b.d. i daty pobrania ze źródła BibTeX. Nie zmieniano noty autora ani ilustracji. Tytuł noty autora wymaga uzgodnienia z aktualnym tytułem manuskryptu przed zgłoszeniem.

PDF źródłowy zbudowano za pomocą Tectonic (22 strony); pozostały cztery ostrzeżenia nadmiernej szerokości wiersza, maks. 12,26 pt, bez ucięcia treści w podglądzie.

Status: `NOT_SUBMITTED`. Przed wysyłką autor musi potwierdzić ostateczny tekst oraz rzeczywisty zakres użycia AI zgodnie z polityką redakcji. Poniższe dane z 29 grudnia są zapisem historycznym.

## Kontrola wersji (29 grudnia 2026 r.)
Odbiór techniczny przygotowanego DOCX: 44 strony po renderowaniu, 9404 słowa tekstowe (wszystkie akapity i komórki, łącznie z bibliografią, bez tokenów OMML), 119 i 149 słów w streszczeniach PL/EN oraz po pięć słów kluczowych. Bibliografia zawiera 37 pozycji. Zachowano 172 obiekty OMML, w tym 14 numerowanych równań, jedną edytowalną tabelę (nagłówek i sześć wierszy danych) oraz rysunek. Oba JPG mają 300 DPI. Poprawiono powtórzony nagłówek tabeli i pustą kolumnę równania (10); w czterech źródłach bez daty dopisano datę odczytu i poprawiono oznaczenia b.d. w cytowaniach. Daty wprowadzono również do kanonicznej bibliografii. Wszystkie 44 strony porównano z wcześniejszym renderem, 9 zmienionych stron sprawdzono w pełnym rozmiarze.

Bezpośrednie dane autora i komentarze nie występują w kopii DOCX; jawne odwołania do dokumentów uczelni są źródłami przykładów i pozostają w cytowaniach. Nie usuwano ich ani nie potwierdzano pełnej anonimowości. Plik autora pozostawiono bez zmian. Status: gotowy do odbioru technicznego, **nie do wysyłki** przed rozstrzygnięciem zgodności z polityką AI i zweryfikowaniem deklaracji przez autora. Zasady redakcyjne, stronę zgłoszeń i politykę AI sprawdzono ponownie 29 grudnia 2026 r.

Eksport bazowy: `python scripts/export_edukacja.py --csl apa.csl --figure manuscripts/P01/submission/Rysunek-1.png --out manuscripts/P01/submission` (Pandoc 3.1.11.1 i python-docx). Styl: https://github.com/citation-style-language/styles/blob/master/apa.csl, SHA-256 użytego pliku: 3917def5fc951b104d64216c3373096042368b9704ba269ca83c14ebaba889fc. Przy ponownym eksporcie sprawdzić, czy tabela nie zawiera powtórzonego nagłówka i pustego wiersza, a równanie (10) pustej kolumny wyrównania (czerwony znak zastępczy); zachować lokalną formę b.d. oraz polską datę pobrania. Po odtworzeniu przeprowadzić nowy kontrolny render, nie nadpisywać odrębnej noty autora bez jego dyspozycji. Plik DOCX nie jest drugim kanonicznym źródłem artykułu.
