# P01: symulacje syntetyczne modelu E1.6

**Status:** wykonane symulacje komputerowe, dane wyłącznie syntetyczne. Nie są to dane ELA, pomiary studentów ani empiryczna walidacja modelu. Pełne wyniki: [simulation_e16.json](../manuscripts/P01/results/simulation_e16.json). Wartości i zależności w scenariuszach zostały przyjęte do ilustracji.

## Projekt

Skrypt `scripts/simulate_edu_model.py` stosuje generator `random.Random(20261218)`, 2000 powtórzeń każdego scenariusza oraz 500 replikacji odzysku parametru retencji. Każdy wariant ma 40 niezależnych obserwacji. Generowane odczyty testu, retencji i transferu mają rozkład normalny ze średnią daną w tabeli, niezależnym błędem SD = 12 i nie są obcinane do 0–100. Są to bezwymiarowe jednostki modelu, a nie rzeczywiste oceny. Braki są losowane niezależnie od wartości; nie analizowano braków MNAR ani korelacji błędów.

| Scenariusz | Wariant A: test, retencja, transfer, koszt godz. | Wariant B: test, retencja, transfer, koszt godz. |
| --- | --- | --- |
| Zgodność | 70, 70, 70, 2 | 50, 50, 50, 3 |
| Bliskie cele | 70, 60, 55, 2 | 70, 58, 56, 3 |
| Rozbieżność | 90, 40, 30, 2 | 80, 60, 60, 3 |
| Kompromis | 80, 75, 40, 2 | 80, 55, 70, 3 |

Reguła porównuje ważone średnie odczytów retencji i transferu spośród wariantów wykonalnych; „wzorzec” to najlepszy wykonalny wariant według znanych w symulacji średnich generujących dane, nie rzeczywista kompetencja. Osobno symuluje się wybór wyłącznie według testu. Błąd liczy się względem tego wzorca. Mniej niż 10 dostępnych obserwacji w którymś z porównywanych wykonalnych wariantów lub dokładny remis powoduje odroczenie. Prawdopodobieństwo braku wynosi domyślnie 0,1. W tabeli błąd testu i odsetek błędu celu są liczone względem **wszystkich** powtórzeń, więc nie obejmują odroczeń jako błędów; odroczenia należy odczytywać osobno. Przy pełnym braku rozstrzygnięć błąd warunkowy pozostaje nieokreślony.

## Wyniki, seed 20261218

| Scenariusz | Waga retencji / transferu | Budżet | Brak | Wzorzec | Wybór A / B | Odroczenia | Błędny wybór celu / wszystkie | Błędny wybór testu / wszystkie |
| --- | --- | ---: | ---: | --- | --- | ---: | ---: | ---: |
| Zgodność | 0,5 / 0,5 | 3 | 0,1 | A | 2000 / 0 | 0 | 0/2000 | 0/2000 |
| Bliskie cele | 0,5 / 0,5 | 3 | 0,1 | A | 1166 / 834 | 0 | 834/2000 | 1039/2000 |
| Rozbieżność | 0,5 / 0,5 | 3 | 0,1 | B | 0 / 2000 | 0 | 0/2000 | 2000/2000 |
| Rozbieżność, mniejszy budżet | 0,5 / 0,5 | 2 | 0,1 | A | 2000 / 0 | 0 | 0/2000 | 0/2000 |
| Rozbieżność, dużo braków | 0,5 / 0,5 | 3 | 0,8 | B | 0 / 144 | 1856 | 0/2000 | 142/2000 |
| Kompromis, retencja | 0,75 / 0,25 | 3 | 0,1 | A | 1999 / 1 | 0 | 1/2000 | 1023/2000 |
| Kompromis, transfer | 0,25 / 0,75 | 3 | 0,1 | B | 0 / 2000 | 0 | 0/2000 | 991/2000 |

Dla bliskich celów oszacowany udział błędów celu wyniósł 0,417, a standardowy błąd Monte Carlo ok. 0,0110. Przy 80% braków odroczono 1856/2000 prób, SE Monte Carlo ok. 0,0058; niski udział błędów względem wszystkich prób wynika również z odroczeń. Reguła testowa odroczyła w tym scenariuszu 1856 prób i dokonała błędnego wyboru w 142 z 144 rozstrzygniętych. Dla budżetu 1 żaden wariant nie był wykonalny i żadnej decyzji nie wyznaczono. Zero błędów w 2000 replikacjach nie dowodzi zerowego prawdopodobieństwa: przy niezależnych powtórzeniach przybliżona górna granica 95% według reguły trzech wynosi 3/2000 = 0,0015.

Scenariusz rozbieżności ma ją wbudowaną w średnie: wynik testu premiuje A, podczas gdy przy równych wagach retencji i transferu wzorcem jest B. Nie jest to dowód, że taki mechanizm występuje w rzeczywistych danych. Przykład bliskich celów pokazuje wpływ błędu pomiaru przy niewielkiej różnicy oczekiwanych efektów. Różne wagi w scenariuszu kompromisu zmieniają wzorzec decyzji, a ograniczenie zasobów zmienia zbiór wykonalny.

## Odzysk parametru modelu retencji

Generowano niezależne wyniki binarne z założonego modelu `p(t)=0,8 × 2^(−t/7)`, dla odstępów 2, 7 i 14 dni, po 80 prób na odstęp. Przy **znanym** `p₀=0,8` dopasowano `h` metodą największej wiarygodności na siatce od 1 do 30 dni co 0,1 dnia. Dla 500 replikacji średnia estymata wyniosła 7,014 dnia, obciążenie 0,014 dnia, RMSE 0,846 dnia, SE Monte Carlo obciążenia 0,0379 dnia; nie odnotowano estymat na brzegu siatki.

To test odzysku pod modelem zgodnym z generowaniem danych, przy znanym `p₀`, a nie walidacja krzywej zapominania. Nie badano wspólnej identyfikacji `p₀` i `h`, zróżnicowania osób i zadań, wpływu powtórnej próby na pamięć ani pokrycia przedziałów.

## Odtwarzanie i ograniczenia

```bash
python scripts/simulate_edu_model.py --seed 20261218 --repetitions 2000 --recovery-repetitions 500 --output wynik_symulacji.json
python -m unittest discover -s tests -p test_edu_simulations.py
```

Skrypt nie korzysta z zewnętrznych pakietów ani z danych ELA. Odroczenie jest prostą regułą minimalnej liczby obserwacji, bez szacowania indywidualnej niepewności. Model nie wyznacza działania `F` z artykułu, nie testuje jego identyfikowalności empirycznej i nie wskazuje rzeczywistej metody nauczania. Braki zależne od wyniku, skorelowane błędy, inne rozkłady oraz zmiany przy innym ziarnie są dalszymi analizami wrażliwości.
