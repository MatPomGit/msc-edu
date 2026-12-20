# E1.8: kontrola wyników i źródeł P01

Data kontroli: 18 grudnia 2026 r. Stan manuskryptu: gałąź PR #14. Notatka robocza, nie bibliografia artykułu.

## Odtworzenie wyników

- Analiza `scripts/analyze_ela_indicators.py` odtworzona z przekazanego pliku CSV (SHA-256: `90dbc07dfdb773fc8ed0ddda9758d8228441c1d40bc73395ec54acd518c4420d`). Wybór: absolwenci 2023, drugi stopień, 283 uczelnie. Mediany WWZ i WWB: 0,86 i 0,59; 16 zer WWB. Mediana różnicy pozycji WWZ i WWB: 38; 185/283 zmienia pozycję o co najmniej 20 miejsc w porównaniu wag 50/50 i skrajnych.
- Analiza wrażliwości: dla minimum 50 absolwentów 245 uczelni; mediana różnicy pozycji 35, mediana maksymalnej zmiany przy badanych wagach 24,5. Dla rocznika 2022 odpowiednio 281, 33 i 27. Wyniki opisują porównywane konfiguracje, a nie prawdopodobieństwo błędu rankingu.
- Symulacja `scripts/simulate_edu_model.py` odtworzyła zapisany plik JSON. Przy 2000 powtórzeń wariant bliski dawał 834 błędne wybory; przy 80% braków procedura odraczała decyzję 1856 razy. W scenariuszu odtwarzania parametrów średnia oszacowania wynosiła 7,014 wobec wartości 7. To wyniki dla danych syntetycznych i określonych założeń, nie potwierdzenie skuteczności dydaktycznej.
- 19 grudnia 2026 r. pobrano oficjalny CSV i słownik ELA XI. Ich sumy SHA-256 były zgodne z plikami analizowanymi; ponowne wykonanie analizy dało 283 jednostki i medianę 38 miejsc. Nie archiwizowano plików w Git. Pełne mianowniki uczelni pozostają niedostępne w agregatach.

## Weryfikacja wybranych źródeł

Sprawdzono stronę wydawcy lub instytucji i dostępny opis publikacji. Tabela nie oznacza przeczytania pełnych tekstów wszystkich pozycji ani końcowego audytu APA 7.

| Twierdzenie lub obszar | Źródło i zakres kontroli |
|---|---|
| Praca dyplomowa i warunki ukończenia | [Prawo o szkolnictwie wyższym i nauce, art. 76](https://eli.gov.pl/eli/DU/2026/1362/ogl): sprawdzono przytoczony tekst przepisu w opublikowanym akcie. |
| Trafność wnioskowania | [Kane, 2013](https://doi.org/10.1111/jedm.12000): sprawdzono opis publikacji dotyczący argumentu walidacyjnego. |
| Różnicowe funkcjonowanie zadań | [Holland i Wainer, 1993](https://www.routledge.com/Differential-Item-Functioning-1st-Edition/Holland-Wainer/p/book/9780805809725): strona wydawcy potwierdza zakres DIF. [Lord, 1952](https://www.ets.org/research/policy_research_reports/publications/book/1952/hhfs.html) dotyczy teorii wyników testowych; sam nie jest wystarczającym źródłem dla DIF. |
| Dopasowanie do deklarowanych stylów uczenia | [Rogowsky i in., 2015](https://doi.org/10.1037/a0037478): opis badania dotyczy testu hipotezy dopasowania, nie dowodzi jednakowej skuteczności metod dla wszystkich osób. |
| Aktywne uczenie i ocena doświadczeń | [Deslauriers i in., 2019](https://doi.org/10.1073/pnas.1821936116): sprawdzono badanie empiryczne w określonym kontekście akademickim. Nie stanowi uniwersalnej oceny wszystkich wykładowców. |
| Przypominanie i utrwalanie | [Roediger i Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x); [Cepeda i in., 2008](https://doi.org/10.1111/j.1467-9280.2008.02209.x): zidentyfikowano badania odtwarzania i rozłożenia nauki w czasie. |
| Obserwacja dydaktyki | [Hill i in., 2012](https://doi.org/10.3102/0013189X12437203): badanie dotyczy szkół, a nie estymacji efektu prowadzącego na uczelni. |
| Manipulacje wynikami | [Dee i in., 2019](https://doi.org/10.1257/app.20170520): przykład egzaminów szkolnych w Nowym Jorku, nie dowód występowania tego mechanizmu w polskich uczelniach. |

## Czynności przed przekazaniem do zewnętrznej recenzji

1. Zaimportować istniejące rekordy do kolekcji Zotero, a po sprawdzeniu zgodności kluczy skonfigurować eksport `references.bib` przez Better BibTeX. Obecny BibTeX ma 37 cytowanych rekordów; nie jest eksportem z Zotero.
2. Zweryfikować wszystkie pozostałe przypisy i teksty źródłowe, metadane APA 7, aktualność podstawy prawnej oraz pochodzenie i definicje danych ELA.
3. Obejrzeć PDF strona po stronie: poprawna kompilacja nie jest kontrolą wizualną. Sprawdzić tabelę i łamanie wzorów, liczbę stron względem wybranego czasopisma i ewentualne ostrzeżenia składu.
4. Przeprowadzić niezależny przegląd merytoryczny, szczególnie modeli pomiarowych i zakresu interpretacji porównań ELA. Bez tych kroków wersja pozostaje robocza.

## Przegląd E1.9

- `research/p01-doi.txt` zawiera 25 DOI wyodrębnionych z przypisów i odnośników JCGM. Lista służy przygotowaniu kolekcji Zotero, nie jest kompletną bibliografią ani potwierdzeniem poprawności wszystkich metadanych. Źródła bez DOI, w tym Lord (1952), Holland i Wainer (1993), dokumenty ELA, PRz, EROD i akt prawny, wymagają osobnych rekordów.
- Kontrola Zotero Desktop: profil nieodnaleziony, lokalne API i connector niedostępne. Nie utworzono kolekcji ani eksportu Better BibTeX; brak podstaw do ustawienia statusu synchronizacji jako skonfigurowanego.
- PDF z commit `54bc8a8c8e9335bd78e538f472313fc2e22103a8`: 28 stron, kompilacja zakończona powodzeniem. Przejrzano miniatury wszystkich stron oraz powiększenia stron 1, 5, 18 i 28. Na stronie 5 stwierdzono nachodzenie tekstu w tabeli; zmieniono skład tabeli, a efekt wymaga ponownego sprawdzenia na aktualnym PDF. Łamanie wzoru dominacji na stronie 18 było czytelne.
- Na stronie 28 brak końcowego wykazu literatury: jest to konsekwencja nieuzupełnionej bibliografii. Nie zatwierdza się zgodności z APA 7 ani gotowości do zgłoszenia. Nie wskazano docelowego czasopisma i jego limitu stron; nie wykonano niezależnej recenzji.

- E1.9, 19 grudnia: bibliografię wygenerowano z metadanych Crossref i oficjalnych dokumentów instytucjonalnych; 37 pozycji, w tym 25 DOI. DOI pracy Rascha i in. potwierdzono jako 10.1126/science.1138581. Styl roboczy to autor–rok, nie końcowa walidacja APA 7; status Zotero pozostawiono niepotwierdzony.

## Odbiór po scaleniu #15, 20 grudnia 2026 r.

- Baza kontroli: bb0ee80885e918d0f7d2d72ac0a75e7fe0dd5b5f. Związek wyników artykułu z plikami, wersją i komendami podano w [rejestrze dowodów](evidence-register.csv). Dane źródłowe pozostały poza Git.
- ELA: ponownie pobrano oficjalny CSV i potwierdzono sumę SHA-256. Dla II stopnia odtworzono: 2023 bez progu (283 uczelnie; 38 i 27,5 miejsca), 2023 z progiem 50 absolwentów (245; 35 i 24,5), 2022 bez progu (281; 33 i 27). Pary wyników oznaczają medianę różnicy rang WWZ i WWB oraz medianę większego z dwóch przesunięć od wag równych do skrajnych. Osobny rachunek rang oparty na porównaniach parami zwrócił te same wartości.
- Symulacja: pełny JSON odtworzono bajtowo przed i po korekcie obsługi remisu wzorca. Remis wykonalnych wariantów nie jest brakiem wariantu, a remis dwóch gorszych opcji nie unieważnia wygranej trzeciej. Wyniki opublikowanych scenariuszy nie zmieniły się.
- Wnioski oddzielają utrzymanie dobrze uzasadnionego wskaźnika, ograniczenie jego użycia, uzupełnienie dowodów i zmianę reguły. Odbiór techniczny i numeryczny nie zastępuje niezależnej recenzji naukowej. Autoeksport Zotero pozostaje niepotwierdzony; profil i limit stron zależą od docelowego czasopisma.
