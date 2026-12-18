# MSC-EDU: pomiar efektów kształcenia akademickiego

**Typ:** samodzielny projekt manuskryptowy `msc-*`
**Program:** samodzielny projekt `msc-edu`
**Status:** planowany; brak wyników empirycznych
**Wersja szablonu:** 1.2.0
**Właściciel naukowy:** Mateusz Pomianek

## Cel i wkład naukowy

MSC-EDU bada, czy wskaźniki i reguły stosowane na uczelniach dostarczają podstaw do wnioskowania o rozwoju studenta. Punktem odniesienia są cele kształcenia i dowody dotyczące ich realizacji, a nie zgodność z obowiązującą procedurą. Wymogi administracyjne są przedmiotem oceny. Etyka, prawo i ochrona danych wyznaczają granice prowadzenia badania.

Opracowywana metoda ma wskazywać, kiedy regułę warto zachować, ograniczyć do określonej funkcji, uzupełnić lub zastąpić. Odległym celem jest samodzielne i odpowiedzialne funkcjonowanie absolwenta w zawodzie oraz życiu społecznym. Pierwsze planowane zastosowanie obejmuje dostępne dane zastane oraz symulacje. Porównanie indywidualnych decyzji z [autentycznymi zadaniami odniesienia](research/reference-tasks.md) pozostaje możliwym dalszym badaniem. Polskie uczelnie są kontekstem zastosowania, nie podstawą do wniosku o całym systemie bez odpowiedniej próby.

**Kanoniczny format artykułów:** LaTeX (`manuscripts/P01/main.tex`, `references.bib`); QMD/Markdown tylko jako jawnie skonfigurowane alternatywy. Rysunki TikZ zapisuj w osobnych plikach `manuscripts/P01/figures/*.tex` i dołączaj przez `\input{figures/nazwa.tex}`; nie umieszczaj środowisk `tikzpicture` w `main.tex`. Przed zgłoszeniem przełącz na oficjalny profil czasopisma. Zasady: [formaty redakcyjne](docs/journal-formats.md).

## Rejestr publikacji

| ID | Tytuł roboczy | Stan | Źródło |
| --- | --- | --- | --- |
| P01 | Kiedy miernik zastępuje cel? Metrologiczny model oceny kształcenia akademickiego | concept | [manuscripts/P01/README.md](manuscripts/P01/README.md) |

## Badanie i reprodukowalność

Protokół: [research/protocol.md](research/protocol.md). Plan analiz: [research/analysis-plan.md](research/analysis-plan.md). Etyka: [research/ethics.md](research/ethics.md). Dane: [research/data-management.md](research/data-management.md). Źródła dowodów: [research/evidence-register.csv](research/evidence-register.csv). Decyzje: [research/decisions.md](research/decisions.md). Aparatura: [docs/equipment.md](docs/equipment.md). Oprogramowanie: [config/dependencies.yaml](config/dependencies.yaml).

Wersje kodu oraz zależności muszą być przypięte do SHA, tagu lub digestu; brak zwalidowanego pomiaru oznacz `NOT_VERIFIED`, nie `PASS`.

## Otwarta nauka

Strona projektu: **NOT_CONFIGURED**. Prerejestracja: **NOT_REGISTERED**. Preprint: **NOT_PUBLISHED**. Zbiór danych: **NOT_PUBLISHED**. Identyfikatory DOI i URL dodawać dopiero po ich potwierdzeniu. Publiczna strona MkDocs korzysta wyłącznie z odrębnego `site/` i jawnej listy plików dopuszczonych do publikacji. Wewnętrzne `docs/` nigdy nie są źródłem witryny. Publikacja wymaga osobnego zatwierdzenia, szczególnie dla prywatnych repozytoriów.

## Architektura, bezpieczeństwo i dokumentacja

[Architektura projektu](ARCHITECTURE.md), [ADR](docs/adr/README.md), [ryzyka bezpieczeństwa](docs/security/threat-model.md), [zasady ochrony danych](SECURITY.md), [zarządzanie](GOVERNANCE.md), [standard dokumentacji](docs/documentation.md) [GitHub Pages](docs/pages.md) i [wydania naukowe](docs/releases.md). Materiały dla agentów pozostają poza witryną.

## Uruchamianie i jakość

```bash
python scripts/validate_repository.py --root . --phase scaffold
python scripts/validate_documentation.py
python scripts/validate_pages.py
python -m unittest discover -s tests -v
# po uzupełnieniu materiałów gotowych do publikacji:
python scripts/validate_repository.py --root . --phase publish
```


## Własność i licencja

Przed publikacją ustal autorstwo, instytucję, licencję kodu, prawne podstawy udostępniania materiałów i ewentualne licencje kwestionariuszy. Własny kod i dokumentacja szablonu są objęte Apache-2.0. Nie rozciąga to licencji na nowe manuskrypty, kwestionariusze, dane ani materiały osób trzecich. Zob. [NOTICE](NOTICE).

## Zotero i bibliografia

Zotero + Better BibTeX pozwala automatycznie eksportować odrębną kolekcję manuskryptu do `manuscripts/P01/references.bib`. CI sprawdza spójność cytowań lokalnie, bez konta i API. Konfiguracja: [docs/zotero.md](docs/zotero.md); komenda: `python scripts/check_zotero.py --root .`.
