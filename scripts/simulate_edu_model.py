#!/usr/bin/env python3
"""Symulacje syntetyczne P01. Parametry nie są oszacowaniami rzeczywistymi."""
import argparse
import json
import math
import random
import statistics
from pathlib import Path


SCENARIOS = {
    # mean test, retention, transfer, resources (hours)
    "zgodnosc": {"A": (70, 70, 70, 2), "B": (50, 50, 50, 3)},
    "rozbieznosc": {"A": (90, 40, 30, 2), "B": (80, 60, 60, 3)},
    "kompromis": {"A": (80, 75, 40, 2), "B": (80, 55, 70, 3)},
    "blisko": {"A": (70, 60, 55, 2), "B": (70, 58, 56, 3)},
}


def choose(means, costs, budget, weight):
    feasible = [key for key in means if costs[key] <= budget]
    if not feasible:
        return None
    if len(feasible) == 1:
        return feasible[0] if means[feasible[0]] is not None else None
    if any(means[key] is None for key in feasible):
        return None
    scores = {key: weight * means[key][0] + (1 - weight) * means[key][1]
              for key in feasible}
    best_score = max(scores.values())
    winners = [key for key, score in scores.items() if score == best_score]
    return winners[0] if len(winners) == 1 else None


def experiment(rng, scenario, repetitions, n, missing, weight, budget):
    sigma, counts = 12.0, {"A": 0, "B": 0, "odroczono": 0, "blad_testu": 0, "test_odroczono": 0}
    truth = {k: (v[1], v[2]) for k, v in scenario.items()}
    cost = {k: v[3] for k, v in scenario.items()}
    oracle = choose(truth, cost, budget, weight)
    if oracle is None:
        feasible = any(value <= budget for value in cost.values())
        result = {"wykonalne": feasible, "oracle": None, "powtorzenia": repetitions}
        if feasible:
            result["powod"] = "remis_wzorca"
        return result
    for _ in range(repetitions):
        observed = {}
        for variant, values in scenario.items():
            observations = [
                (rng.gauss(values[0], sigma), rng.gauss(values[1], sigma),
                 rng.gauss(values[2], sigma))
                for _ in range(n) if rng.random() >= missing
            ]
            if len(observations) < 10:
                observed[variant] = None
                continue
            observed[variant] = tuple(statistics.mean(row[k] for row in observations)
                                      for k in range(3))
        # Objective decision uses retention and transfer; proxy uses test only.
        pair = {k: None if v is None else (v[1], v[2]) for k, v in observed.items()}
        selected = choose(pair, cost, budget, weight)
        test_pair = {k: None if v is None else (v[0], v[0]) for k, v in observed.items()}
        test_selected = choose(test_pair, cost, budget, weight)
        counts[selected if selected else "odroczono"] += 1
        if test_selected is None:
            counts["test_odroczono"] += 1
        elif test_selected != oracle:
            counts["blad_testu"] += 1
    decided = repetitions - counts["odroczono"]
    wrong = counts["B" if oracle == "A" else "A"]
    return {
        "wykonalne": True, "oracle": oracle, "powtorzenia": repetitions,
        "wybor_A": counts["A"], "wybor_B": counts["B"],
        "odroczenia": counts["odroczono"],
        "blad_wyboru_na_wszystkie_proby": wrong / repetitions,
        "blad_wyboru_wsrod_rozstrzygnietych": wrong / decided if decided else None,
        "bledny_wybor_testowy_na_wszystkie_proby": counts["blad_testu"] / repetitions,
        "test_odroczenia": counts["test_odroczono"],
        "mc_se_odroczen": math.sqrt((counts["odroczono"] / repetitions) * (1 - counts["odroczono"] / repetitions) / repetitions),
        "mc_se_bledu": math.sqrt((wrong / repetitions) * (1 - wrong / repetitions) / repetitions),
    }


def fit_half_life(counts, n, p0=0.8):
    times = (2.0, 7.0, 14.0)
    grid = [i / 10 for i in range(10, 301)]  # 1.0–30.0 days
    def likelihood(h):
        total = 0.0
        for t, successes in zip(times, counts):
            p = p0 * 2 ** (-t / h)
            total += successes * math.log(p) + (n - successes) * math.log1p(-p)
        return total
    return max(grid, key=likelihood)


def recovery(rng, repetitions, n_per_time):
    true_h, p0, times = 7.0, 0.8, (2.0, 7.0, 14.0)
    estimates = []
    for _ in range(repetitions):
        counts = [sum(rng.random() < p0 * 2 ** (-t / true_h)
                      for _ in range(n_per_time)) for t in times]
        estimates.append(fit_half_life(counts, n_per_time, p0))
    bias = statistics.mean(estimates) - true_h
    return {"powtorzenia": repetitions, "proby_na_odstep": n_per_time,
            "h_prawdziwe_dni": true_h, "p0_znane": p0, "srednie_h_dni": statistics.mean(estimates),
            "obciazenie_dni": bias, "rmse_dni": math.sqrt(statistics.mean((v - true_h) ** 2 for v in estimates)),
            "mc_se_obciazenia_dni": statistics.stdev(estimates) / math.sqrt(repetitions),
            "trafienia_brzegu_siatki": sum(v in (1.0, 30.0) for v in estimates)}


def run(seed, repetitions, recovery_repetitions):
    rng = random.Random(seed)
    configs = [
        ("zgodnosc", 0.5, 3, 0.1),
        ("blisko", 0.5, 3, 0.1),
        ("rozbieznosc", 0.5, 3, 0.1),
        ("rozbieznosc_limit", 0.5, 2, 0.1),
        ("rozbieznosc_brak", 0.5, 3, 0.8),
        ("kompromis_retencja", 0.75, 3, 0.1),
        ("kompromis_transfer", 0.25, 3, 0.1),
    ]
    outputs = {}
    for name, weight, budget, missing in configs:
        key = name.split("_")[0]
        outputs[name] = experiment(rng, SCENARIOS[key], repetitions, 40, missing, weight, budget)
        outputs[name]["zalozenia"] = {"waga_retencji": weight, "budzet_godzin": budget,
                                      "p_braku": missing, "n_na_wariant": 40,
                                      "sd_bledu": 12, "min_obserwacji": 10}
    outputs["brak_wykonalnego"] = experiment(rng, SCENARIOS["zgodnosc"], repetitions, 40, 0.1, 0.5, 1)
    return {
        "typ": "wylacznie syntetyczne",
        "seed": seed,
        "opis": "Normalne odczyty bez obcinania, niezależne błędy SD=12; brak niezależny od wyniku. Nie estymuje F ani modelu na danych ELA.",
        "srednie_test_retencja_transfer_koszt": SCENARIOS,
        "warianty": outputs,
        "odzysk_h": recovery(rng, recovery_repetitions, 80),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261218)
    parser.add_argument("--repetitions", type=int, default=2000)
    parser.add_argument("--recovery-repetitions", type=int, default=500)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.repetitions < 1 or args.recovery_repetitions < 2:
        parser.error("repetitions >= 1, recovery-repetitions >= 2")
    result = json.dumps(run(args.seed, args.repetitions, args.recovery_repetitions),
                        ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
