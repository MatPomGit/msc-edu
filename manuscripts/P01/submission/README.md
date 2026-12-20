# Pakiet zgłoszeniowy: EDUKACJA (IBE PIB)

P01 jest artykułem metodologicznym z ilustracją na danych zagregowanych i symulacjach. Nie przedstawia walidacji na danych pojedynczych studentów ani przyczynowego efektu wykładowcy.

- Manuskrypt: MSC-EDU-P01-Edukacja.docx.
- Dane autora i nota: MSC-EDU-P01-Autor.docx.
- Osobny plik grafiki: Rysunek-1.png.
- [Oficjalne zasady zgłoszeń i formularz oświadczenia](https://ibe.edu.pl/pl/edukacja-dla-autorow/edukacja-zgloszenia).
- [Wytyczne redakcyjne](https://www.ibe.edu.pl/pl/edukacja-dla-autorow/edukacja-wytyczne-dla-autorow).
- [Profil czasopisma i opłaty](https://www.ibe.edu.pl/pl/edukacja-o-czasopismie/edukacja-informacje-o-kwartalniku).

Pliki Word są pochodnymi źródła ../main.tex i bibliografii ../references.bib. Zgłoszenie obejmuje tekst w języku polskim, dwujęzyczne tytuł, abstrakty i słowa kluczowe oraz bibliografię w stylu APA 7. Tekst mieści się w typowym limicie 10 000 słów dla prac teoretycznych. Podstawowa kategoria: artykuł metodologiczny, nie raport z pojedynczego badania na uczestnikach.

Adres redakcji: kwartalnikedukacja@ibe.edu.pl. Przed wysyłką autor podpisuje oficjalne oświadczenie i potwierdza oryginalność, status wcześniejszego udostępnienia, brak równoległego zgłoszenia i ewentualne deklaracje. W pakiecie nie ma podpisanego oświadczenia. Nie wysłano zgłoszenia.

## Kontrola wersji
Sprawdzono Word po wyrenderowaniu wszystkich 44 stron i jednostronicowej noty: 9362 słowa tekstowe łącznie z bibliografią (licznik tokenów tekstowych DOCX), 37 rekordów, edytowalna tabela i 172 elementy równań OMML (w tym wyrażenia w tekście). Grafika zrobiona z kanonicznego rysunku TikZ, 300 dpi. Zweryfikowano pustą metadaną autora w manuskrypcie; dane autora są w osobnym pliku. Zasady redakcyjne sprawdzono 20 grudnia 2026 r.

Eksport: python scripts/export_edukacja.py --csl apa.csl --figure manuscripts/P01/submission/Rysunek-1.png --out manuscripts/P01/submission (Pandoc 3.1.11.1 i python-docx). Styl: https://github.com/citation-style-language/styles/blob/master/apa.csl, SHA-256 użytego pliku: 3917def5fc951b104d64216c3373096042368b9704ba269ca83c14ebaba889fc. Pliki DOCX nie są drugim kanonicznym źródłem.
