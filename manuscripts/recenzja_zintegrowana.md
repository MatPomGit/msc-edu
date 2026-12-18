# Zintegrowana recenzja naukowa wersji roboczej artykułu

## 1. Przedmiot, materiały i sposób oceny

**Artykuł:** Mateusz Pomianek, *Kiedy miernik zastępuje cel? Metrologiczny model oceny kształcenia akademickiego*. Analizowany plik: `msc-edu-p01(1).pdf`, 16 stron, metadane utworzenia 18.12.2026, 11:48 UTC; SHA-256: `b14ffb43a5e00329909a27218e25f91c1792b969b9a2d0ab3a08e6abe0697672`. Odwołania do stron dotyczą numerów w PDF. Równania nie mają numerów, dlatego wskazuję sekcję, stronę i ich początek. Przeanalizowano cały tekst, równania, przypisy oraz rycinę 1. Odrębnych tabel, wykazu bibliografii, danych, kodu ani materiałów uzupełniających nie udostępniono. Przypisy zawierają 21 pozycji lub grup źródeł. Przegląd źródeł był selektywny, a nie pełnym audytem bibliograficznym. Nie wykonano testów na danych ani dopasowania modelu.

**Statusy:** potwierdzony błąd oznacza nieprawidłowość widoczną w tej wersji; prawdopodobny problem wymaga sprawdzenia lub uzupełnienia warunków; brak danych do oceny oznacza brak podstaw do rozstrzygnięcia. Brak planu lub definicji jest ustalany na podstawie udostępnionego tekstu, nie przesądza, że nie istnieje poza nim.

### Podstawa syntezy i sposób rozstrzygania uwag

Dokument integruje trzy przekazane recenzje: `recenzja_artykulu(1).md` (R1), `recenzja_artykulu(2).md` (R2) i `recenzja_naukowa_artyku_u.md` (R3). Jako punkt odniesienia wykorzystano załączony w poprzednim etapie PDF. Nie ustalono tożsamości plików na podstawie samej nazwy `msc-edu-p01.pdf` użytej w R2 i R3: przedstawione tu sprawdzenie dotyczy dostępnego pliku o sumie kontrolnej podanej powyżej. Uwagi oceniono według ich znaczenia dla rzeczywistego zakresu manuskryptu. Powtórzenia scalono; oceny rozbieżne oraz nietrafne twierdzenia rozstrzygnięto w sekcji 2A. Priorytet „konieczne” dotyczy rzetelnej wersji artykułu przy zachowaniu wskazanego celu, nie oznacza obowiązku wykonania badań empirycznych przed każdym rodzajem publikacji koncepcyjnej.

## 2. Ocena ogólna i mocne strony

**Rekomendacja: zasadnicza przebudowa i doprecyzowanie przed zgłoszeniem; tekst nadaje się do dalszych prac jako artykuł koncepcyjno-metodologiczny i projekt badania.** Nie jest jeszcze kompletną propozycją operacyjnego, zwalidowanego modelu optymalizacji kształcenia. Nie przedstawia wyników empirycznych i uczciwie o tym informuje. Przedstawione niżej propozycje są kierunkami ulepszeń, a nie wynikami artykułu.

Mocne strony to rozróżnienie celu, wskaźnika i decyzji; wyraźne oddzielenie trafności pomiaru od skuteczności dydaktycznej; respektowanie kontekstu pracy wykładowcy; potraktowanie ankiet jako jednego ze źródeł; wyraźne ograniczenie transferu wyników neurobiologicznych na praktykę. Cenne jest rozdzielenie wyników zespołu od kompetencji jednostki, retencji od transferu, a także wprowadzenie niezależnego punktu odniesienia i decyzji odroczonej. Autor poprawnie nie utożsamia zatrudnienia z kompetencją ani braku istotności statystycznej z dowodem nasycenia.

## 2A. Rozstrzygnięcie rozbieżności między recenzjami

| Uwagi | Ocena po porównaniu z PDF | Decyzja |
|---|---|---|
| R3: brak „l” w logit, błędny indeks obserwacji (§ 3.2, s. 5) | Odrzucone jako potwierdzone błędy: na obrazie PDF widnieją `logit` i Yₗₘⱼᵣᵤ. Uzasadniona pozostaje potrzeba doprecyzowania identyfikacji i założeń modelu. | Poprawić opis modelu, nie przepisywać wzoru z powodu wskazanej literówki. |
| R3: t_fb i t_fl (§ 3.1, s. 4) | Odrzucone: w PDF w obu miejscach występuje t_fb. | Brak wymaganej poprawki. |
| R3: błędy indeksów w kontraście przyczynowym oraz zapis q (§ 3.2–3.3, s. 6) | Odrzucone jako potwierdzone błędy: w PDF widać spójne Vᵢₖτ(a), Vᵢₖτ(a′) i qₗₘₖ. | Dodać numerację i legendę; doprecyzować założenia interpretacyjne. |
| R3: błędne prawo wariancji oraz brak średniej we wzorze RMSE (§ 4.3, s. 15) | Odrzucone: w obrazie PDF wzór na wariancję jest prawidłowy, a nad e² znajduje się kreska średniej. Rzeczywista niejasność dotyczy zakresu uśredniania i wspólnej skali. | Jawnie zdefiniować populację i indeks średniej oraz relację skal, bez stwierdzenia, że wzór jest błędny. |
| R3: błędna cyrylicka litera w DOI i spacja w DOI (przyp. 8 i 11) | Niepotwierdzone; tekst wyodrębniony z PDF pokazuje odpowiednio `01693.x` oraz `jphysiol.1973.sp010273`. Nie przeprowadzono kontroli kodowania wszystkich znaków w warstwie źródłowej. | Nie przedstawiać jako usterek; sprawdzić klikalność DOI przy składzie. |
| R2/R3: brak formalnej teorii gier | Uwaga zasadna tylko jako potencjalne rozszerzenie. Polecenie dopuszczało jej użycie, nie wymagało jej; tytuł ani streszczenie nie obiecują teorii gier. | Opcjonalna, z wyraźnym uzasadnieniem kosztu i wartości dodanej. |
| R2/R3: tytuł i streszczenie obiecują optymalizację | Niepotwierdzone: mówią o modelu oceny i projekcie badania. Natomiast cel zadany autorowi obejmuje także optymalizację, której w tekście nie sformalizowano. | Konieczne rozstrzygnięcie zakresu: dodać model optymalizacji, jeśli ma odpowiadać pierwotnemu celowi, albo jawnie ograniczyć zakres tej pracy. Sama zmiana tytułu nie jest wymagana. |
| R2: jawna niespójność jednostek q i Q | Niepotwierdzona: q może opisywać wybrany wymiar na innej skali niż Q, a przykład dotyczy odsetka. Nie podano jednak związku między nimi. | Wyjaśnić relację, jednostki oraz warunki odejmowania, jeśli te wielkości mają być łączone. |
| R2: obowiązkowy parametr zgadywania i dolna asymptota | Zbyt kategoryczne. 2PL i model zaniku do zera mogą być uzasadnionymi uproszczeniami; ich adekwatność zależy od zadania i danych. | Sprawdzić wpływ zgadywania i porównać alternatywne modele; dodanie asymptoty lub 3PL jest opcjonalne. |
| R2: krytyka braku jawnej metrologicznej spójności pomiarowej | Uzasadniona potrzeba wyjaśnienia pojęć i ścieżki kalibracji, ale dla kompetencji latentnych nie należy wymagać fizycznego wzorca ani obiecywać spójności bez jej wykazania. | Określić zakres analogii, wielkość mierzoną i źródła niepewności. Typy A/B stosować tylko tam, gdzie mają uzasadnioną interpretację. |
| R1/R2: brak danych i kodu jako wyjaśnienie niewykonania symulacji | Brak danych empirycznych uniemożliwia ich walidację, lecz syntetyczne symulacje można wykonać samodzielnie. | Uczciwy status: symulacje nie zostały wykonane w ramach tej recenzji; wskazano scenariusze. |
| R3: określenie poziomu gotowości „TRL 2” | Nie podano kryteriów, a skala TRL nie jest tu oczywistym narzędziem oceny artykułu. | Pominąć. |

## 3. Problemy krytyczne i istotne

| Nr | Lokalizacja | Waga i status | Problem, znaczenie i proponowana poprawka |
|---|---|---|---|
| 1 | Streszczenie, s. 1; § 4–5, s. 11–16 | Krytyczna; potwierdzony brak w tekście | Brakuje jawnego celu badawczego w postaci pytań, porównywanych estimandów i kryteriów sukcesu. Badanie ocenia klasyfikację, a nie optymalizuje samego procesu kształcenia. Zapisać dwa oddzielne cele: trafność reguł i przyszłą optymalizację; określić pytania oraz zakres P01. |
| 2 | § 5, s. 15–16 | Krytyczna; potwierdzony brak w tekście | Nie zdefiniowano progów oceny końcowej, dodatkowego zadania, warunków odroczenia i procedury niezależnej klasyfikacji T. Bez tego nie da się odtworzyć porównania. Podać algorytmy i przykładową tabelę decyzji przed rekrutacją; ustalić próg i rubrykę odniesienia niezależnie od porównywanych reguł. |
| 3 | § 4 i 5, s. 11, 15–16 | Krytyczna; prawdopodobny problem wymagający sprawdzenia | T pochodzi z niedoskonałego zadania transferowego. Szacowane błędy są niezgodnością z T, nie koniecznie błędami względem rzeczywistej kompetencji. Ograniczony wycinek transferu nie pokrywa szerokiego celu. Zaplanować więcej zadań, wielość oceniających, analizę czułości na błędną klasyfikację i wyraźnie ograniczyć zakres wnioskowania. |
| 4 | § 5, s. 15–16 | Krytyczna; potwierdzony brak w tekście | Brak populacji, doboru, liczebności, planu braków danych, jednostki grupowania i analizy porównania reguł. Wyznaczyć liczbę osób na podstawie precyzji lub mocy dla sparowanej różnicy błędów i częstości T=0/1; uwzględnić grupy, kursy i odroczenia. |
| 5 | § 3.2, s. 5 | Istotna; prawdopodobny problem wymagający sprawdzenia | Model porządkowy wspólnego Q zakłada wskaźniki refleksyjne, choć jakość opisana jest jako odrębne właściwości praktyki. Położenie progów i skala czynników nie wystarczą do identyfikacji wielowymiarowego modelu bez dalszych ograniczeń. Uzasadnić strukturę ładunków i próby; w przeciwnym razie analizować kryteria oddzielnie. |
| 6 | § 3.3, s. 6–7 | Istotna; prawdopodobny problem wymagający sprawdzenia | „Osiągalna” jakość może być kontrfaktycznym wynikiem alternatywy, a nie obserwacją w tych samych warunkach; wybór najlepszego wariantu może zawyżyć lukę. Określić sposób szacowania, wspólne jednostki, niepewność, wykonalność i współzmienne oraz możliwe pogorszenie innych wymiarów. |
| 7 | § 4.1, s. 12–13 | Istotna; potwierdzony brak części warunków w tekście | Mianowniki udziałów punktów, prac, ankiet, audytów i konsultacji nie zawsze mają jawny warunek dodatniości; brak licznych definicji indeksów i obsługi braków. Zdefiniować iloraz wyłącznie dla dodatniego mianownika, raportować brak możliwości oszacowania, nie zero. |
| 8 | § 4.2, s. 13–14 | Istotna; prawdopodobny problem wymagający sprawdzenia | Model zaniku obejmuje pojedynczy odstęp i nie opisuje aktualizacji pamięci po kolejnej próbie; p₀=0 powoduje, że h nie jest identyfikowalne. Próbne przypomnienie może zmienić późniejsze pomiary. Zaplanować pomiar przy różnych odstępach, zależność historii prób i porównania z alternatywami. |
| 9 | § 4.3, s. 14–15 | Istotna; prawdopodobny problem wymagający sprawdzenia | Różnica θ̂ᵢⱼ−zᵢ i RMSE mają sens tylko dla równorzędnych wyników na wspólnej skali i dla tego samego konstruktu. Zbieżność skali nie czyni wyniku transferowego prawdziwą wartością latentną. Określić łączenie skal i odrębnie analizować predykcję, kalibrację i niepewność odniesienia. |
| 10 | § 3.4–3.7 i 5, s. 7–11, 15–16 | Istotna; potwierdzony brak w tekście | Opisano możliwości modyfikacji dydaktyki, ale nie wskazano formalnej funkcji celu, polityki sterowania ani ograniczeń dla optymalizacji procesu. Dodać sprawdzalny, wielokryterialny model albo jasno zapowiedzieć optymalizację jako przyszły etap. |
| 11 | § 5, s. 15–16 | Istotna; prawdopodobny problem wymagający sprawdzenia | Dodatkowe zadanie praktyczne i zestaw referencyjny mogą współdzielić format, oceniających lub treści; „niezależny” nie musi znaczyć statystycznie i konstruktowo niezależny. Rozdzielić autorów zadań i oceniających, zaślepić oraz zbadać zależność błędów. |
| 12 | Całość, zwłaszcza § 1–2 i 6 | Istotna; brak danych do oceny | Nie porównano precyzyjnie propozycji z istniejącymi ujęciami oceny edukacyjnej, teorii decyzji i metrologii, więc oryginalność nie została wykazana. Dodać tabelę: istniejący model, wspólny element, różnica, nowa sprawdzalna konsekwencja. |
| 13 | § 3.6 i 5, s. 9, 15–16 | Istotna; potwierdzony brak w tekście | Artykuł uwzględnia dostępność pojęciowo, ale nie podaje zarządzania danymi, ochrony uczestników, prawa do zakwestionowania decyzji, analizy różnic między grupami ani ryzyka identyfikacji. Opisać zasady minimalizacji, dostępu, przechowywania, weryfikacji przez człowieka i odwołania; nie pozyskiwać rozpoznań bez uzasadnienia. |
| 14 | Cały PDF, przypisy 1–21 | Istotna; potwierdzony błąd redakcyjny | Nie ma końcowej bibliografii, a skrótowe przypisy nie spełniają kompletnego wzorca APA 7. Sporządzić pełny alfabetyczny wykaz i cytowania autor–rok, ujednolicić DOI; przypis prawny opisać według wymogów wydawcy. |

## 4. Ocena szczegółowa

### 4.1. Problem, odbiorcy i wkład

**§ 1, s. 1–2; § 5–6, s. 15–16; istotna; potwierdzony brak w tekście.** Przedmiotem rzeczywistego opracowania jest szkolnictwo wyższe, nie ogólny model pracy i nauki. Nie wynika z tego wada, o ile zakres zostanie jasno ograniczony. Przenoszenie na pracę lub ocenę nauki wymaga osobnego określenia celów, interesariuszy, konstruktu, konsekwencji błędu i przesłanek porównywalności. Proponowane pytanie główne: czy uzupełnienie reguły o uprzednio określony dowód praktyczny zmienia odsetki niezgodności z niezależnym, niedoskonałym odniesieniem i koszt decyzji? Odbiorcami mogą być projektanci ocen i badacze pomiaru edukacyjnego.

**§ 1, s. 1; istotna; prawdopodobny problem.** Ograniczanie celu do wyniku jednego testu jest trafnie krytykowane, jednak wskaźnik bywa także uzasadnionym celem operacyjnym: np. termin udzielenia informacji zwrotnej albo minimalny odsetek dostępnych materiałów. Należy odróżnić cel procesu, próg bezpieczeństwa oraz wskaźnik szerszego celu, a następnie wykazać zasadność każdego zastosowania. Maksymalizacja wskaźnika bez badania skutków nie jest konieczną konsekwencją wyznaczenia progu.

### 4.2. Konstrukty, cele i dane

**§ 2, s. 2–3; istotna; prawdopodobny problem.** Opisy wiedzy, retencji, transferu i samoregulacji są bogate, lecz brak mapy konstruktu do konkretnych zachowań, zadań, sytuacji, oceniających, warunków pomocy i zastosowań wyniku. Sporządzić macierz cel × zadanie × kryterium × czas × źródło błędu × decyzja. Dla transferu określić stopień nowości, dostęp do źródeł i doświadczenie w zadaniach podobnych. Komunikację, współpracę i autonomię oceniać jako odrębne profile, a nie utożsamiać z pojedynczym wynikiem transferu.

**§ 4.1, s. 12–13; istotna; prawdopodobny problem.** Porównanie dwóch wersji pracy może odzwierciedlać pomoc, informację zwrotną, zmianę zadania lub różnice oceniających. Przed interpretacją różnicy jakości jako postępu ustalić wspólną rubrykę i wzorzec pomocy, materiał, odstęp, procedurę oceny i zaślepienie. Równoważność form wymaga empirycznego wsparcia, a nie samej deklaracji.

### 4.3. Psychometria i metrologia

**§ 4.3, s. 14–15; istotna; prawdopodobny problem.** Tekst zasadnie rozróżnia błąd i niepewność oraz ogranicza analogię do metrologii. Warto doprecyzować, że VIM/GUM stosuje się tu jako ramę pojęciową i modelową, a nie automatyczną gwarancję spójności pomiarowej dla cechy psychologicznej. Przedstawić budżet źródeł niepewności stosowny do decyzji, w tym dobór zadań i oceniających, brak pokrycia konstruktu traktowany również jakościowo, błędy modelu i niepewność progu.

**§ 3.2 i 4.1, s. 5, 12; istotna; prawdopodobny problem.** CTT, IRT i wielowymiarowy model porządkowy mają odmienne założenia. Należy wskazać, które wskaźniki są skutkami wspólnej cechy, a które elementami definiującymi jakość procesu. W modelu refleksyjnym potrzebne są założenia lokalnej niezależności, struktura czynników, ograniczenia skali i odpowiednio bogate dane; dla wskaźników formatywnych wewnętrzna spójność nie jest warunkiem koniecznym. Analiza DIF i niezmienniczości wymaga odpowiedniej liczebności, kotwic i oceny częściowej niezmienniczości; jej brak ogranicza interpretację, a nie stanowi automatycznie dowodu dyskryminacji.

**§ 4.3 i 5, s. 14–16; istotna; potwierdzony brak w tekście.** Brak planu doboru próby, braków odpowiedzi i porównania uczestników z populacją. Wskazać jednostkę próbkowania, możliwą selekcję, rezygnację i nieobecność w pomiarze odroczonym, z góry ustalić analizy kompletności, imputacji i analizy czułości. Niezmienniczość w czasie jest konieczna dla porównywania interpretacji, ale jej testy nie eliminują wszystkich problemów pomiaru zmiany.

### 4.4. Model procesu, optymalizacja i falsyfikacja

**§ 3.7, 4.2 i 5; istotna; potwierdzony brak w tekście.** Model zapominania nie jest sam w sobie modelem całości uczenia ani optymalizacji. Potrzebny jest opis stanu kompetencji, oddziaływań, historii, wyników i kosztów oraz sposobu wybierania działań. Proponowany schemat do dalszego opracowania: dla dopuszczalnej polityki a maksymalizować wektor oczekiwanych efektów (retencja, transfer, autonomia), przy ograniczeniach czasu studenta i prowadzącego, dostępności, akceptowalnych różnic między grupami i ryzyka błędów. Porównywać rozwiązania Pareto; jeżeli konieczna jest suma ważona, ujawnić źródło wag i analizę wrażliwości. Nie przedstawiać tak sformułowanego celu jako empirycznie zwalidowanego.

Hipotezy falsyfikowalne powinny wskazywać populację, interwencję, porównanie, wynik i czas, np. czy dodatkowy dowód zmniejsza niezgodność z niezależnym odniesieniem o z góry ustaloną różnicę przy ograniczeniu kosztu i odroczeń. Zestawienie samych reguł bez zmiany sposobu nauczania nie identyfikuje wpływu ich stosowania na zachowanie studentów.

### 4.5. Poznanie, neurodydaktyka i różnice indywidualne

**§ 3.5–3.7, s. 8–11; istotna; prawdopodobny problem.** Poprawnie zastrzeżono, że pojemność z zadania laboratoryjnego nie jest limitem liczby pojęć na wykładzie, a badania snu i plastyczności nie wyznaczają długości zajęć. Łańcuch od mechanizmu przez interwencję do wyniku nadal wymaga modelu pośredniczącego i niezależnej oceny przyczynowej. Należy oddzielić empirycznie wspierane efekty przypominania i rozłożenia nauki od hipotez o konkretnym kursie i populacji.

Przeciążenie nie jest bezpośrednio wykazane przez czas, błędy lub deklarowany wysiłek. Te miary są niejednoznaczne, co artykuł słusznie zauważa; potrzebny jest wcześniej określony zestaw wskaźników oraz porównanie wyjaśnień konkurencyjnych. Indywidualizacja oznacza testowanie warunków i dostępności, nie sztywne przypisywanie osób do „stylów”. Analiza nieobecności lub odmowy udziału powinna obejmować możliwe bariery, bez wnioskowania o diagnozie.

### 4.6. Praca wykładowcy i wymagania

**§ 3.1–3.4, s. 4–8; istotna; prawdopodobny problem.** Podział na kompetencję, praktykę i warunki jest mocny, ale wymaga procedury ustalania zakresu kontroli prowadzącego oraz dowodów na wykonalność alternatyw. Osoby oceniające powinny dokumentować zasoby i uprawnienia, a wykładowca powinien mieć możliwość wyjaśnienia kontekstu. Kontrasty przyczynowe wymagają uwzględnienia innych zajęć, selekcji i możliwych efektów grupowych.

Wejściówka, praca domowa i projekt mogą być jednocześnie interwencjami i źródłami obserwacji. Ich liczba ani niechęć do nich nie przesądzają skuteczności. Przy porównaniach uwzględnić koszt czasu, jakość informacji zwrotnej, alternatywne formy aktywności, skumulowanie terminów i opóźnione efekty. Opinie studentów służą ocenie doświadczeń i barier także wtedy, gdy nie są miarą przyczynowego efektu nauczania.

### 4.7. Zachęty, sprawiedliwość i prywatność

**§ 1 i 5–6; istotna; potwierdzony brak w tekście.** Tekst wskazuje niebezpieczeństwo zastąpienia celu miernikiem, ale nie przedstawia operacyjnego audytu zachowań strategicznych. Należy zbadać zmiany doboru zadań, rezygnację z trudniejszych studentów, zawężanie programu, manipulacje progami i przenoszenie kosztów na studentów. Stosować różne typy dowodów i zadania z odpowiednio chronionej puli, kontrolę odroczonych efektów i możliwość zakwestionowania wyniku; rotacja i utajnianie nie mogą zastąpić przejrzystych kryteriów.

Behawioralna teoria gier jest użyteczną opcją, ale tekst nie formułuje gry. Przykładowo student, prowadzący i instytucja wybierają działania przy różnych kosztach, informacjach i bodźcach; reguła może zmieniać ich strategie. Należy określić graczy, informacje, kolejność i wypłaty oraz przetestować różne racjonalności i nierówne zasoby. Model gry nie stanowi dowodu, że faktyczni uczestnicy zachowują się strategicznie.

### 4.8. Język, struktura i prezentacja

**Całość; redakcyjna; potwierdzony problem.** Tekst jest zasadniczo zrozumiały i ostrożny, ale wielokrotnie wraca do rozróżnień cel–wskaźnik, jakość–skuteczność i obciążenie–efekt. Przenieść podstawowe definicje do jednej tabeli, numerować równania, dodać mapę symboli i uporządkować sekcje: problem, stan wiedzy, model, projekt, ograniczenia. Rycina 1 (s. 16) przedstawia elementy procedury, ale nie wyjaśnia kierunków relacji ani tego, czy odniesienie i reguły są niezależnymi obserwacjami. Zastosować opisane strzałki i określić, że odniesienie jest niedoskonałe. W tej wersji nie ma tabel do oceny.

## 5. Audyt wszystkich rodzin równań

Poniżej ujęto każde równanie i jawnie zdefiniowane ilorazy; brak numeracji utrudnia odnoszenie się do tekstu. Ocena wymiarów dotyczy podanych definicji, nie nieudostępnionego kodu.

1. **Zbiór Aₗₘ = {a ∈ Sₗₘ : r(a;φₗ,cₗₘ) ≤ bₗₘ}, § 3.1, s. 4.** Poprawna struktura ograniczenia wektorowego przy zgodnych wymiarach r i b oraz składowym porównaniu. Określić indeks czasu i wspólne okno, wymiary, niepewność zasobów, zależność kosztów od liczby osób i wymóg niepustości zbioru. Kompetencja φ nie powinna bez danych stawać się stałym ograniczeniem możliwości.
2. **N·t_fb, § 3.1, s. 4.** Minuty są zgodne przy N pracach i stałym czasie na pracę. W praktyce podać rozkład czasu, koszty stałe, ponowne oceny i inne zadania; ilustracja nie jest estymatorem całego nakładu.
3. **Qₗₘ=(Q₁,…,Q_K), § 3.2, s. 5.** Profil jest poprawny jako definicja, lecz doprecyzować indeksy l,m przy składowych, skalę oraz to, czy Q to wielkości obserwowalne, latentne czy kryteria formatywne.
4. **logit Pr(Yₗₘⱼᵣᵤ≥s)=αⱼ+λⱼᵀQₗₘ+βⱼᵀxₗₘⱼᵣᵤ+vᵣ+wₗₘᵤ−κⱼₛ, § 3.2, s. 5.** Rosnące progi poprawnie porządkują prawdopodobieństwa przekroczenia; określić zakres s, liczbę kategorii, rozkłady i średnie efektów losowych, zależności oraz założenie proporcjonalnych ilorazów szans. α i wszystkie progi są redundantne bez ograniczenia położenia. Ustalenie α=0 jest jednym z możliwych ograniczeń, lecz nie rozwiązuje rotacji, skali i struktury wielowymiarowego Q. Ocenić sieć powiązań oceniających i jednostek.
5. **Δₖ,τ(a,a′;c)=E[Vᵢₖτ(a)−Vᵢₖτ(a′)|c], § 3.2, s. 6.** Definicja poprawna jako kontrast potencjalnych wyników; określić populację, czas, interwencję i jednostkę przydziału. Do identyfikacji potrzebne są m.in. porównywalność, dodatnie prawdopodobieństwo przydziału oraz spójność; możliwe przenikanie oddziaływań między studentami narusza prosty model bez interferencji. P01 nie estymuje kontrastu.
6. **Luki [q_cel−q_obs]₊ i [q_osiąg−q_obs]₊, [x]₊=max(0,x), § 3.3, s. 6.** Algebra zgodna z wyższym lepszym wynikiem i podanym przykładem 30 oraz 15 p.p. Różnice wymagają skali interwałowej lub innej uprawnionej do odejmowania, nie wyłącznie porządkowej; oszacować przedziały z uwzględnieniem korelacji i nieciągłości przy zerze. Ujemna różnica jest ucięta, więc brak dodatniej luki nie dowodzi równości.
7. **Δₖ=E[Yₖ,τ(d₂)−Yₖ,τ(d₁)], § 3.7, s. 10.** Poprawny kontrast dwóch wariantów po określonym czasie. Wprowadzić indeks osoby i populację; d jest wielowymiarowe, jeśli jednocześnie zmieniają się liczba zadań, czas i wsparcie. Wcześniej zdefiniować margines równoważności, brakujące obserwacje i osobne wyniki retencji/transferu.
8. **Yᵢⱼ|θᵢ(t),cᵢ∼pⱼ(·|θᵢ(t),cᵢ), § 4, s. 11.** Ogólna rodzina rozkładów jest formalnie dopuszczalna, ale nie identyfikuje parametrów ani dynamiki; podać czas odczytu tᵢⱼ, zależność od grupy/kursu i historii oraz model braków. Bez dodatkowych założeń nie jest operacyjnym modelem pomiaru.
9. **p⁺ᵣ(c)=Pr(Dᵣ=1|T=0,c), p⁻ᵣ(c)=Pr(Dᵣ=0|T=1,c), § 4, s. 11.** Poprawne jako warunkowe wskaźniki niezgodności z T; odroczenia pozostają w mianownikach i dlatego obniżają obie wartości. Koniecznie raportować Pr(D=?|T=0,c) i Pr(D=?|T=1,c), proporcje T, koszty oraz niepewność. Porównanie z różnymi odsetkami odroczeń nie może opierać się wyłącznie na p⁺ i p⁻.
10. **Sᵢ(J)=Σsᵢⱼ/Σmⱼ, § 4.1, s. 11–12.** Wymaga niepustego J, mⱼ>0 i 0≤sᵢⱼ≤mⱼ, jeśli ma należeć do [0,1]. Określić, czy J jest wspólne i co dzieje się z brakami, poprawkami oraz zadaniami nieobowiązkowymi. Nie jest udziałem całej wiedzy.
11. **logit Pr(Yᵢⱼ=1)=aⱼᵀθᵢ(t)−bⱼ+γⱼᵀxᵢⱼ, § 4.1, s. 12.** Poprawna ilustracja wielowymiarowego modelu logistycznego; określić binarność, kotwiczenie, lokalną niezależność i identyfikację kierunków oraz skal. b jest parametrem położenia logitu; w wielowymiarowym modelu nie jest bez dodatkowych założeń jedną trudnością na skali θ. Zmienna formatu musi mieć odpowiednie zróżnicowanie i brak pełnego pomieszania z osobą lub zadaniem; sama interakcja DIF może wymagać rozszerzenia modelu.
12. **Zᵢ=ΣwℓSᵢℓ, wℓ≥0, Σwℓ=1; q_g−1≤Zᵢ<q_g, § 4.1, s. 12.** Suma i kategorie są spójne przy porównywalnych, zdefiniowanych składnikach, uporządkowanych progach i jednoznacznym końcu skali. Dodać warunki graniczne, braków i poprawek. Wagi regulaminowe są cechą reguły, nie dowodem trafności; jedynie liczbowy wynik, nie kategorie ocen, może mieć uzasadnione własności interwałowe.
13. **Hᵢ=n_odd/n_wym, ΔR=R⁽²⁾−R⁽¹⁾, Rᵢ i R_g, § 4.1, s. 12.** Iloraz wymaga dodatniego mianownika i jednolitego zakresu obowiązku; ΔR wymaga wspólnej skali dopuszczającej różnice oraz porównywalności prób i pomocy. Wektor rubryki jest adekwatny; opisać rolę raterów i brak danych o indywidualnym wkładzie.
14. **Aᵢ=n_udok/n_dost, pⱼg=nⱼg/n_odpⱼ, rⱼ=n_odpⱼ/n_uprⱼ, § 4.1, s. 12–13.** Udziały wymagają dodatnich mianowników oraz spójnych definicji okazji, odpowiedzi ważnej i osoby uprawnionej. Przy n=0 wynik jest nieokreślony. Udział liczby wypowiedzi nie stanowi wprost miary jakości lub zaangażowania; selektywność odpowiedzi wymaga analizy.
15. **Bₖ=n_spełn/n_ocen, C_plan=h_plan/h_wym, C_dost(τ)=n≤τ/n_zgł, § 4.1, s. 13.** Wymagają dodatnich mianowników; C_plan może przekraczać 1, jeśli godziny planowane przewyższają wymagane. C_dost wymaga zdefiniowania początku, końca i pełnej obserwacji zgłoszenia, wielokrotnych zgłoszeń oraz sposobu pomiaru dostępności; pomija potrzeby niezgłoszone.
16. **Profil (tᵢ,eᵢ,n_błᵢ,n_przerwᵢ), § 4.1, s. 13.** Zachowanie oddzielnych jednostek jest prawidłowe; określić skalę wysiłku, okres obserwacji, okazje do błędu i klasyfikację przerwania. Porównanie liczników wymaga uwzględnienia ekspozycji.
17. **pᵢₖ(Δt)=pᵢₖ,₀·2^(−Δt/hᵢₖ), § 4.2, s. 13.** Bez wymiaru, gdy Δt/h jest ilorazem czasów; zakres [0,1] zapewniony przy podanych założeniach. Przy Δt=h wynik jest równy p₀/2. Model wymusza monotoniczny zanik do zera i stałe h bez powtórek; może być nieadekwatny przy zgadywaniu, asymptocie lub heterogeniczności. Gdy p₀=0, h nie wpływa na obserwacje; mało zróżnicowane czasy i dane binarne mogą powodować słabą identyfikację.
18. **log(hᵢₖ/h_ref)=μ+uᵢ+vₖ, § 4.2, s. 13.** Logarytm ilorazu czasów jest bezwymiarowy. Wycentrowanie pomaga identyfikacji; wskazać rozkłady, liczbę obserwacji na osobę i treść, ewentualne interakcje oraz założenie wspólnej struktury. Wielokrotne próby po różnych odstępach, gdy same ćwiczą pamięć, wymagają modelu historii lub osobnych prób.
19. **X=T_X+E, § 4.3, s. 14.** Tożsamość CTT z prawdziwym wynikiem zdefiniowanym przez oczekiwanie powtórzeń procedury; odróżnić go od kompetencji. Dalsze wnioski o wariancjach i rzetelności wymagają właściwych założeń o błędach, a nie wynikają z samej tożsamości.
20. **eᵢⱼ=θ̂ᵢⱼ−zᵢ, Bias=średnia e, RMSE=√średniej e², § 4.3, s. 14–15.** Algebra i jednostki zgodne tylko po uzasadnieniu wspólnej skali oraz pomiaru tego samego zakresu. Jawnie zdefiniować indeks uśredniania, kontekst i liczebność. Jeśli z jest innym konstruktem, stosować predykcję lub zgodność, a nie nazywać różnicy błędem estymacji cechy. Cov(θ̂,z) ma znaczenie dla wariancji różnicy.
21. **Var(Y|θ)=E[Var(Y|θ,C)|θ]+Var(E[Y|θ,C]|θ), § 4.3, s. 15.** Prawo wariancji całkowitej jest poprawne przy istnieniu drugich momentów i właściwych rozkładów warunkowych. Identyfikacja składników wymaga obserwacji porównywalnych warunków przy tej samej wartości nieobserwowanego θ; tekst powinien odróżnić tożsamość matematyczną od możliwości empirycznej estymacji. Dla kategorii porządkowych nie stosować bez uzasadnienia interwałowej wariancji kodów.

## 6. Plan walidacji modelu

### 6.1. Walidacja teoretyczna

1. Zdefiniować zakres zastosowań i jednostkę decyzji; sporządzić macierz konstruktu i graf zależności między wiedzą wstępną, wymaganiami, procesem, wynikami, selekcją i kontekstem.
2. Porównać wkład z istniejącymi ramami projektowania oceny, generalizowalności, trafności i decyzji w warunkach niepewności. Wyjaśnić, co jest syntezą, a co nową, możliwą do sprawdzenia regułą.
3. Udokumentować założenia modeli, ograniczenia identyfikowalności i warunki dopuszczalności działań; osobno zdefiniować prawa uczestników i ochronę danych.

### 6.2. Testy numeryczne do wykonania

Nie otrzymano kodu ani danych empirycznych. **Poniższych symulacji nie wykonano w tej recenzji**; można je przeprowadzić na danych syntetycznych. Można je zrealizować w Pythonie, publikując kod, parametry, ziarna i przedziały niepewności Monte Carlo.

- **Decyzje i odroczenia:** symulować sparowane wyniki dwóch reguł i T przy różnych częstościach kompetencji, czułości i swoistości odniesienia. Uwzględnić korelację błędów zadań, koszty i odroczenia 0–40%. Raportować p⁺, p⁻, odroczenia w obu stratach T, ryzyko ważone kosztami oraz częstość niezgodnych par; pokazać przypadek, w którym odraczanie wszystkich daje oba wskaźniki błędu równe zero.
- **Retencja:** zasymulować p₀∈{0, 0,5, 0,9}, h∈{2, 7, 30} dni i kilka rozkładów odstępów. Sprawdzić odzysk parametrów, pokrycie przedziałów, sytuację p₀=0, wpływ powtórnych prób oraz dopasowanie alternatyw z asymptotą. Te wartości są wyłącznie scenariuszami testowymi.
- **Identyfikacja pomiaru:** generować dane z jedną i kilkoma cechami, nakładającymi się ocenami raterów oraz strukturą bez wspólnych jednostek; sprawdzić odzysk parametrów i wrażliwość na kotwice, DIF i zależności między zadaniami.
- **Wykonalność i optymalizacja:** zmieniać liczbę studentów, czas informacji zwrotnej, limit zasobów oraz wagę celów; raportować granicę Pareto i przypadki pustego zbioru. Sprawdzić, czy optymalizacja wyniku krótkiego testu może pogarszać odroczony transfer.
- **Braki i sprawiedliwość:** symulować różnice barier i nieobecności zależne od wyniku, porównać pełne przypadki, uzasadnioną imputację i scenariusze MNAR. Nierówność metryk interpretować w kontekście częstości i niepewności, bez pochopnego orzekania o przyczynach.

### 6.3. Walidacja empiryczna P01

Przed zbieraniem danych przygotować protokół i prerejestrację: populacja, rekrutacja, kontekst, kryteria kwalifikacji, dwie w pełni zdefiniowane reguły, T i konsekwencje odroczenia. Ustalić główny wynik, margines praktycznej różnicy, procedurę oceny niepewności, sposób analizy grup oraz kryteria przerwania lub zmiany protokołu. Dobrać liczebność na podstawie sparowanych porównań, częstości T=0 i T=1, spodziewanych braków i grupowania, a nie liczby wszystkich osób w oderwaniu od rzadkich klas.

Zaprojektować kilka zadań odniesienia obejmujących różne sytuacje i przynajmniej część podwójnie oceniać w zaślepieniu; zbadać zmienność osób, zadań i raterów. Ograniczyć współdzielone treści, format i oceniających między regułami a odniesieniem; wykazać, jakie cechy odniesienie faktycznie obejmuje. Ocenić niepewność T poprzez powtórzenia i analizy czułości. Raportować sparowane różnice z przedziałami, koszty, odroczenia, braki, kalibrację i rozbieżności dla grup tylko przy wystarczających danych. Wyniki opisać jako zgodność z referencją, a nie bezpośrednią prawdą o całym profilu kompetencji.

Następnie oddzielnie zbadać skutki stosowania reguł dla zachowań, obciążenia i wyników, najlepiej w odpowiednio zaprojektowanym badaniu porównawczym. Długofalowe funkcjonowanie absolwentów wymaga odrębnej obserwacji podłużnej i uwzględnienia selekcji oraz kontekstu rynku pracy.

## 7. Literatura: weryfikacja i pozycje wymagające sprawdzenia

Zweryfikowano wybiórczo strony wydawców i teksty lub streszczenia; poniższe stwierdzenia nie oznaczają sprawdzenia wszystkich analiz statystycznych ani całej bibliografii.

| Źródło i lokalizacja w artykule | Wynik weryfikacji | Wniosek |
|---|---|---|
| National Research Council, *Knowing What Students Know*, 2001, przyp. 2 | [Strona National Academies](https://nap.nationalacademies.org/catalog/10019/knowing-what-students-know-the-science-and-design-of) potwierdza publikację i temat. [DOI](https://doi.org/10.17226/10019). | Adekwatne źródło ram projektowania oceny; wykazać konkretnie, co opracowanie dodaje do istniejącej ramy. |
| Marsh, SEEQ, 1982, przyp. 6 | [Strona wydawcy](https://doi.org/10.1111/j.2044-8279.1982.tb02505.x) potwierdza wielowymiarowe narzędzie ankietowe. | Uzasadnia wielowymiarowość doświadczeń; nie dowodzi, że współczesna ankieta w innym kontekście ma automatycznie te same właściwości. |
| Carrell i West, 2010, przyp. 4 | [Strona wydawcy](https://doi.org/10.1086/653808) potwierdza badanie losowego przydziału do prowadzących. | Kontekst i projekt wspierają ostrożne rozdzielenie wyników bieżących i późniejszych; nie uogólniać wielkości efektów na dowolną uczelnię. |
| Rogowsky, Calhoun i Tallal, 2015, przyp. 12 | [Pełny tekst APA](https://www.apa.org/pubs/journals/features/edu-a0037478.pdf), [DOI](https://doi.org/10.1037/a0037478). | Badanie nie potwierdziło przewidywanego dopasowania w konkretnym zadaniu rozumienia; nie jest dowodem, że żadne dostosowanie formy nauczania nigdy nie pomaga. |
| Settles i Meeder, 2016, przyp. 17 | [Tekst i metadane ACL](https://aclanthology.org/P16-1174/), [DOI](https://doi.org/10.18653/v1/P16-1174). | Potwierdza model czasu połowicznego zaniku w uczeniu słownictwa; nie waliduje obecnego modelu dla transferu ani wszystkich kompetencji. |
| JCGM 106:2012, przyp. 21 | [BIPM](https://www.bipm.org/en/doi/10.59161/JCGM106-2012). | Źródło dotyczy niepewności w ocenie zgodności; zastosowanie do kompetencji wymaga jawnego uzasadnienia analogii i modelu pomiarowego. |

**Niezweryfikowane indywidualnie:** pozostałe pozycje z przypisów 1–21, w tym Biggs, Zimmerman, Rubinstein i współautorzy, Hill i współautorzy, Roediger i Karpicke, McDaniel i współautorzy, Deslauriers i współautorzy, Luck i Vogel, Bliss i Lømo, Rasch i współautorzy, Sweller i Cooper, Cepeda i współautorzy, Lord, Paas, Kane, Brennan oraz VIM i GUM-6. Nie twierdzę, że są błędne. Sprawdzić pełne metadane, zgodność konkretnych twierdzeń z treścią, kontekst populacji oraz właściwą wersję dokumentów. W szczególności sprawdzić aktualność i dokładne brzmienie podstawy prawnej w przypisie 1 przed publikacją; nie przeprowadzono w tej recenzji jego kontroli prawnej.

Istotne twierdzenia wymagające uzupełnienia źródeł lub sprawdzenia: możliwość generalizacji wniosków o transferze na kompetencje zawodowe; działanie poszczególnych form wymagań w określonym kursie; zależność między intensywnością pracy a wynikiem odroczonym; porównywalność różnych form dostępności; wielkość i kierunek skutków reguł motywacyjnych. Rozróżnić hipotezy, uzasadnienie teoretyczne i bezpośrednie dowody.

## 7A. Dodatkowe ustalenia po scaleniu recenzji

**Zasadne i wymagające uwzględnienia:** wprowadzić przy pierwszym użyciu oznaczenie P01, bez arbitralnego nazywania badania pilotażem; wyjaśnić, jak oceniana jest kompetencja prowadzącego φₗ, jeśli ma wejść do praktycznych decyzji; opisać ryzyko, że wykonywanie dodatkowego zadania praktycznego przed odniesieniem zmienia wynik odniesienia. Możliwe rozwiązania to rejestracja kolejności, uwzględnienie czasu ekspozycji i osobny eksperyment oceniający reaktywność. Opisać metody ustalania progów przez ekspertów i analizę ich wrażliwości; nie ma jednej obowiązkowej metody standard setting.

Dla decyzji oprócz p⁺ i p⁻ oraz warunkowych odroczeń warto raportować liczbę osób w każdej kategorii T i D, macierz decyzji oraz niezgodność wśród osób, dla których wydano decyzję, wyraźnie oznaczając zmianę mianownika. PPV i NPV względem T są przydatne, jeżeli istotne jest prawdopodobieństwo klasyfikacji odniesienia przy danej decyzji; zależą od częstości T i nie stanowią prawdopodobieństw prawdziwej kompetencji. ROC jest opcjonalna i wymaga ciągłego wyniku lub uporządkowanych progów oraz oceny przydatności dla reguły z odroczeniem.

Uzupełnić rozważania o celowym dostosowywaniu zachowań do miernika, na przykład przez zmianę doboru zadań lub wykluczanie trudniejszych przypadków, oraz o wielokryterialny audyt niezamierzonych konsekwencji. Literatura o prawie Goodharta i Campbella może uporządkować dyskusję, ale nazwanie prawa nie zastępuje analizy konkretnego mechanizmu. W części o ankietach odróżnić potencjalne źródła stronniczości od ich oszacowanej wielkości; nie zakładać, że wysoka ocena zawsze świadczy o łatwym zaliczeniu.

**Opcjonalne, zależne od zakresu i danych:** formalna behawioralna teoria gier; rozbudowana taksonomia obciążenia poznawczego lub szczegółowe omówienie przeplatania zadań; modele 3PL i retencji z asymptotą; bayesowskie przedziały luk; dodatkowe źródło odniesienia o innym formacie; odroczony pomiar i analiza długofalowa, jeśli artykuł ma formułować wnioski o trwałości. Odrębne modele i badania nie są warunkiem każdej pracy koncepcyjnej, ale stają się potrzebne, gdy zależą od nich deklarowane wnioski. Analizy niezmienniczości dobiera się do modelu, skali i liczebności; klasyczna sekwencja konfiguracyjna–metryczna–skalarna nie jest uniwersalną receptą dla wszystkich modeli IRT.

## 8. Priorytetowy plan poprawek

### Przed dalszym rozwijaniem modelu

1. Ustalić zakres P01, pytania badawcze i konstrukty, oddzielić porównanie reguł od optymalizacji dydaktyki.
2. Zdefiniować obie reguły, odniesienie, odroczenie, populację oraz główne mierniki i koszty. Określić, jak niepewność T wpływa na wnioski.
3. Uzgodnić strukturę modelu jakości: profil kryteriów czy model refleksyjny; uzupełnić ograniczenia identyfikacyjne i domeny równań.
4. Wybrać możliwy do udokumentowania wkład względem literatury oraz zaplanować hipotezy falsyfikowalne i testy numeryczne.

### Przed przekazaniem do recenzji czasopisma

5. Sporządzić protokół P01 z doborem próby, uzasadnieniem liczebności, projektem zadań i raterów, zaślepieniem, brakami, analizami czułości oraz planem raportowania wyników i niepewności.
6. Opisać ochronę danych, dostępność, prawo do wyjaśnienia i kwestionowania decyzji, nadzór człowieka oraz analizę skutków ubocznych.
7. Zweryfikować pełną literaturę i podstawę prawną; dodać porównanie z istniejącymi modelami. Jeśli manuskrypt ma pozostać koncepcyjny, jasno wskazać, że walidacja empiryczna i optymalizacja są przyszłymi pracami.

### Poprawki redakcyjne

8. Dodać bibliografię zgodną z APA 7, spójne cytowania, słownik oznaczeń i numerację równań; poprawić opis ryciny 1.
9. Skrócić powtórzenia, ujednolicić zakres nazw „kompetencja”, „cel”, „jakość” i „skuteczność”; sprawdzić formatowanie wzorów i odnośników.

**Ostateczna rekomendacja:** kontynuować prace nad artykułem po zasadniczych poprawkach metodologicznych. W obecnej postaci nie rekomenduję zgłoszenia jako zwalidowanego modelu optymalizacji ani jako badania empirycznego; możliwe jest przygotowanie zgłoszenia jako pracy koncepcyjno-metodologicznej po usunięciu wskazanych luk, precyzyjnym określeniu wkładu i dostosowaniu wymogów do wybranego czasopisma.
