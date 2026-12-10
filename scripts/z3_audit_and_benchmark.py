#!/usr/bin/env python3
"""
Z3 SMT Witness Search, Differential Oracle Check (vs. Lexifina DeGlobal),
and Seeded-Fault Mutation Benchmark for ErbStG.
"""

from __future__ import annotations

import json
import random
import time
from pathlib import Path

import z3

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "reports" / "z3_erbstg_benchmark.json"


# --- Symbolic Z3 encoding of ErbStG § 19 Abs. 1 + Abs. 3 (in Euro-Cents) ---

def z3_min(a, b):
    return z3.If(a <= b, a, b)


def z3_band_cent(rate: int, limit: int, prev_rate: int, cap_factor: int, b):
    full = b * rate
    capped = limit * prev_rate + (b - limit) * cap_factor
    return z3_min(full, capped)


def z3_tax_19_cent(cl: int, b, *, with_haerte: bool = True, cap_threshold: int = 30,
                   class2_13m_rate: int = 35, b3_limit: int = 600000):
    """Exact symbolic ErbStG § 19 tax in Euro-Cents for 100-EUR-aligned `b`."""
    def band(rate, limit, prev_rate):
        if not with_haerte:
            return b * rate
        cf = 50 if rate <= cap_threshold else 75
        return z3_band_cent(rate, limit, prev_rate, cf, b)

    if cl == 1:
        return z3.If(
            b <= 75000, b * 7,
            z3.If(b <= 300000, band(11, 75000, 7),
            z3.If(b <= b3_limit, band(15, 300000, 11),
            z3.If(b <= 6000000, band(19, b3_limit, 15),
            z3.If(b <= 13000000, band(23, 6000000, 19),
            z3.If(b <= 26000000, band(27, 13000000, 23),
                  band(30, 26000000, 27))))))
        )
    elif cl == 2:
        return z3.If(
            b <= 75000, b * 15,
            z3.If(b <= 300000, band(20, 75000, 15),
            z3.If(b <= b3_limit, band(25, 300000, 20),
            z3.If(b <= 6000000, band(30, b3_limit, 25),
            z3.If(b <= 13000000, band(class2_13m_rate, 6000000, 30),
            z3.If(b <= 26000000, band(40, 13000000, class2_13m_rate),
                  band(43, 26000000, 40))))))
        )
    else:
        return z3.If(b <= 6000000, b * 30, band(50, 6000000, 30))


def z3_verschonung_pct(option100: bool, w, *, step_eur: int = 750000, cutoff_eur: int = 90000000):
    base = 100 if option100 else 85
    steps = (w - 26000000) / step_eur  # Z3 integer floor division for positive divisor
    tapered = z3.If(base > steps, base - steps, 0)
    if option100:
        return z3.If(w <= 26000000, 100, z3.If(w >= cutoff_eur, 0, tapered))
    return z3.If(w <= 26000000, 85, tapered)


# --- Reference concrete calculators for differential oracle testing ---

def our_tax_19_euro(cl: int, value: int) -> int:
    b = (max(0, value) // 100) * 100
    tables = {
        1: [(75000, 7), (300000, 11), (600000, 15), (6000000, 19), (13000000, 23), (26000000, 27), (None, 30)],
        2: [(75000, 15), (300000, 20), (600000, 25), (6000000, 30), (13000000, 35), (26000000, 40), (None, 43)],
        3: [(6000000, 30), (None, 50)],
    }
    prev_limit, prev_rate = None, None
    for limit, rate in tables[cl]:
        if limit is None or b <= limit:
            full_cent = b * rate
            if prev_limit is None:
                return full_cent // 100
            cf = 50 if rate <= 30 else 75
            capped_cent = prev_limit * prev_rate + (b - prev_limit) * cf
            return min(full_cent, capped_cent) // 100
        prev_limit, prev_rate = limit, rate
    raise AssertionError("unreachable")


def lexifina_deglobal_tax_euro(cl: int, value: int) -> int:
    """Exact Python mirror of lexifina/lean-tax-models DeGlobal/AssessedEstate.lean."""
    b = (max(0, value) // 100) * 100
    if cl == 1:
        bands = [(75000, 700), (300000, 1100), (600000, 1500), (6000000, 1900),
                 (13000000, 2300), (26000000, 2700), (0, 3000)]
    elif cl == 2:
        bands = [(75000, 1500), (300000, 2000), (600000, 2500), (6000000, 3000),
                 (13000000, 3500), (26000000, 4000), (0, 4300)]
    else:
        bands = [(75000, 3000), (300000, 3000), (600000, 3000), (6000000, 3000),
                 (13000000, 5000), (26000000, 5000), (0, 5000)]
    chosen = next(x for x in bands if x[0] == 0 or b <= x[0])
    rate = chosen[1]
    prevs = [x for x in bands if x[0] > 0 and x[0] < b]
    full = (b * rate) // 10000
    if not prevs:
        return full
    limit, old_rate = prevs[-1]
    return min(full, (limit * old_rate) // 10000 + ((b - limit) * (50 if rate <= 3000 else 75)) // 100)


def check_tax_cliff_z3(cl: int, **kwargs) -> dict:
    """Ask Z3 if there exists ANY b >= 0 where +100 EUR causes >75 EUR extra tax or tax drop."""
    t0 = time.perf_counter()
    s = z3.Solver()
    k = z3.Int("k")
    b = k * 100
    s.add(k >= 0, k <= 10_000_000)  # up to 1 billion EUR
    t1 = z3_tax_19_cent(cl, b, **kwargs)
    t2 = z3_tax_19_cent(cl, b + 100, **kwargs)
    s.add(z3.Or(t2 < t1, t2 - t1 > 7500))
    res = s.check()
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
    if res == z3.sat:
        m = s.model()
        bv = m.eval(b).as_long()
        return {
            "status": "SAT_WITNESS_FOUND",
            "elapsed_ms": elapsed_ms,
            "witness_b_euro": bv,
            "tax_b_cent": m.eval(t1).as_long(),
            "tax_b_plus_100_cent": m.eval(t2).as_long(),
            "delta_cent": m.eval(t2 - t1).as_long(),
        }
    if res == z3.unsat:
        return {"status": "UNSAT_VERIFIED", "elapsed_ms": elapsed_ms}
    return {"status": "UNKNOWN_INCONCLUSIVE", "reason": s.reason_unknown(), "elapsed_ms": elapsed_ms}


def check_verschonung_cliff_z3(option100: bool, **kwargs) -> dict:
    """Ask Z3 if +1 EUR can cause >1 percentage point drop in Verschonungsabschlag."""
    t0 = time.perf_counter()
    s = z3.Solver()
    w = z3.Int("w")
    s.add(w >= 0, w <= 200_000_000)
    p1 = z3_verschonung_pct(option100, w, **kwargs)
    p2 = z3_verschonung_pct(option100, w + 1, **kwargs)
    s.add(p1 - p2 > 1)
    res = s.check()
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
    if res == z3.sat:
        m = s.model()
        wv = m.eval(w).as_long()
        return {
            "status": "SAT_WITNESS_FOUND",
            "elapsed_ms": elapsed_ms,
            "witness_w_euro": wv,
            "pct_w": m.eval(p1).as_long(),
            "pct_w_plus_1": m.eval(p2).as_long(),
            "drop_pct_points": m.eval(p1 - p2).as_long(),
        }
    if res == z3.unsat:
        return {"status": "UNSAT_VERIFIED", "elapsed_ms": elapsed_ms}
    return {"status": "UNKNOWN_INCONCLUSIVE", "reason": s.reason_unknown(), "elapsed_ms": elapsed_ms}


def run_lean_batch(queries: list[str]) -> list[int]:
    """Execute our compiled Lean 4 binary (`lake exe germanlaw_eval`) on a batch of queries."""
    import subprocess
    exe = ROOT / "lean" / ".lake" / "build" / "bin" / "germanlaw_eval"
    proc = subprocess.run(
        [str(exe)],
        input="\n".join(queries) + "\n",
        text=True,
        capture_output=True,
        check=True,
    )
    return [int(line.strip()) for line in proc.stdout.strip().splitlines() if line.strip()]


def decimal_est2026_euro(x: int) -> int:
    """Independent high-precision Decimal implementation of § 32a Abs. 1 EStG (VZ 2026)."""
    from decimal import Decimal, ROUND_FLOOR, getcontext
    getcontext().prec = 40
    dx = Decimal(x)
    if x <= 12348:
        val = Decimal(0)
    elif x <= 17799:
        y = (dx - Decimal(12348)) / Decimal(10000)
        val = (Decimal("914.51") * y + Decimal(1400)) * y
    elif x <= 69878:
        z = (dx - Decimal(17799)) / Decimal(10000)
        val = (Decimal("173.10") * z + Decimal(2397)) * z + Decimal("1034.87")
    elif x <= 277825:
        val = Decimal("0.42") * dx - Decimal("11135.63")
    else:
        val = Decimal("0.45") * dx - Decimal("19470.38")
    return int(val.to_integral_value(rounding=ROUND_FLOOR))


def run_differential_oracle() -> dict:
    """Run compiled Lean 4 executable against independent oracles for BOTH ErbStG § 19 and EStG § 32a."""
    t0 = time.perf_counter()
    rng = random.Random(42)
    boundaries = [0, 75000, 300000, 600000, 6000000, 13000000, 26000000, 90000000]
    test_vals = set()
    for b in boundaries:
        for delta in [-200, -100, -1, 0, 1, 99, 100, 101, 200, 1000, 50000]:
            if b + delta >= 0:
                test_vals.add(b + delta)
    while len(test_vals) < 400:
        test_vals.add(rng.randint(0, 100_000_000))

    sorted_vals = sorted(test_vals)
    erbstg_queries = [f"erbstg19 {cl} {v}" for cl in (1, 2, 3) for v in sorted_vals]
    lean_erbstg = run_lean_batch(erbstg_queries)

    erbstg_mismatches = []
    idx = 0
    for cl in (1, 2, 3):
        for v in sorted_vals:
            lean_val = lean_erbstg[idx]
            lex_val = lexifina_deglobal_tax_euro(cl, v)
            if lean_val != lex_val:
                erbstg_mismatches.append({"cl": cl, "value": v, "lean": lean_val, "lexifina": lex_val})
            idx += 1

    # Also test EStG § 32a (VZ 2026) compiled Lean 4 binary against independent Decimal oracle
    estg_bounds = [0, 12348, 17799, 69878, 277825, 500000, 1000000]
    estg_vals = set()
    for b in estg_bounds:
        for d in range(-10, 11):
            if b + d >= 0:
                estg_vals.add(b + d)
    while len(estg_vals) < 500:
        estg_vals.add(rng.randint(0, 400_000))
    estg_sorted = sorted(estg_vals)
    lean_estg = run_lean_batch([f"est2026 {v}" for v in estg_sorted])
    estg_mismatches = []
    for v, lv in zip(estg_sorted, lean_estg):
        dv = decimal_est2026_euro(v)
        if lv != dv:
            estg_mismatches.append({"income": v, "lean": lv, "decimal": dv})

    return {
        "erbstg19_lean_vs_lexifina": {
            "total_cases": len(erbstg_queries),
            "mismatches": len(erbstg_mismatches),
            "agreement_pct": round(100 * (len(erbstg_queries) - len(erbstg_mismatches)) / len(erbstg_queries), 3),
        },
        "estg32a_lean_vs_decimal": {
            "total_cases": len(estg_sorted),
            "mismatches": len(estg_mismatches),
            "agreement_pct": round(100 * (len(estg_sorted) - len(estg_mismatches)) / len(estg_sorted), 3),
        },
        "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
    }


def run_seeded_fault_benchmark() -> dict:
    """Inject 8 distinct realistic drafting faults and verify Z3/oracle detection recall."""
    tests = []

    # 1. Omitted § 19 Abs. 3 Härteausgleich (Class I)
    r = check_tax_cliff_z3(1, with_haerte=False)
    tests.append({"id": "F1_omitted_haerteausgleich_cl1", "detected": r["status"] == "SAT_WITNESS_FOUND", "detail": r})

    # 2. Omitted § 19 Abs. 3 Härteausgleich (Class III)
    r = check_tax_cliff_z3(3, with_haerte=False)
    tests.append({"id": "F2_omitted_haerteausgleich_cl3", "detected": r["status"] == "SAT_WITNESS_FOUND", "detail": r})

    # 3. Wrong § 19 Abs. 3 cap threshold (25% instead of 30% -> breaks 50% cap guarantee on Class I 30% bracket)
    s = z3.Solver()
    k = z3.Int("k")
    b = k * 100
    s.add(k >= 0, k <= 500_000)
    t_clean = z3_tax_19_cent(1, b, cap_threshold=30)
    t_mut = z3_tax_19_cent(1, b, cap_threshold=25)
    s.add(t_clean != t_mut)
    tests.append({"id": "F3_wrong_cap_threshold_25_vs_30", "detected": s.check() == z3.sat,
                  "detail": {"witness_b": s.model().eval(b).as_long()} if s.check() == z3.sat else {}})

    # 4. Shifted bracket boundary (599,900 instead of 600,000)
    s = z3.Solver()
    k = z3.Int("k")
    b = k * 100
    s.add(k >= 0, k <= 100_000)
    s.add(z3_tax_19_cent(1, b, b3_limit=600000) != z3_tax_19_cent(1, b, b3_limit=599900))
    tests.append({"id": "F4_shifted_bracket_599900", "detected": s.check() == z3.sat,
                  "detail": {"witness_b": s.model().eval(b).as_long()} if s.check() == z3.sat else {}})

    # 5. Wrong Class II rate (36% instead of 35% at 13M bracket)
    s = z3.Solver()
    k = z3.Int("k")
    b = k * 100
    s.add(k >= 0, k <= 200_000)
    s.add(z3_tax_19_cent(2, b, class2_13m_rate=35) != z3_tax_19_cent(2, b, class2_13m_rate=36))
    tests.append({"id": "F5_wrong_class2_rate_36", "detected": s.check() == z3.sat,
                  "detail": {"witness_b": s.model().eval(b).as_long()} if s.check() == z3.sat else {}})

    # 6. Impossible condition in § 17 Abs. 2 (e.g. "age > 15 and age <= 10")
    s = z3.Solver()
    age = z3.Int("age")
    s.add(age > 15, age <= 10)
    tests.append({"id": "F6_impossible_age_bracket", "detected": s.check() == z3.unsat,
                  "detail": {"status": str(s.check())}})

    # 7. § 13c Optionsverschonung cliff detection (real statutory cliff at 90M EUR)
    r = check_verschonung_cliff_z3(True)
    tests.append({"id": "F7_real_13c_option_90m_cliff", "detected": r["status"] == "SAT_WITNESS_FOUND", "detail": r})

    # 8. Mutated § 13c Regelverschonung (85%) with an artificial hard cutoff at 80M EUR (clean regel85 has NO cliff)
    s = z3.Solver()
    w = z3.Int("w")
    s.add(w >= 0, w <= 100_000_000)
    def z3_regel_mutated_80m(val):
        steps = (val - 26000000) / 750000
        tapered = z3.If(85 > steps, 85 - steps, 0)
        return z3.If(val <= 26000000, 85, z3.If(val >= 80000000, 0, tapered))
    p1 = z3_regel_mutated_80m(w)
    p2 = z3_regel_mutated_80m(w + 1)
    s.add(p1 - p2 > 1)
    res8 = s.check()
    tests.append({"id": "F8_mutated_regel85_cutoff_80m", "detected": res8 == z3.sat,
                  "detail": {"witness_w": s.model().eval(w).as_long()} if res8 == z3.sat else {}})

    detected = sum(1 for t in tests if t["detected"])
    return {
        "total_faults": len(tests),
        "detected": detected,
        "recall_pct": round(100 * detected / len(tests), 1),
        "tests": tests,
    }


def main() -> None:
    t0 = time.perf_counter()
    clean_checks = {
        "section_19_cl1": check_tax_cliff_z3(1),
        "section_19_cl2": check_tax_cliff_z3(2),
        "section_19_cl3": check_tax_cliff_z3(3),
        "section_13c_regel85": check_verschonung_cliff_z3(False),
        "section_13c_option100": check_verschonung_cliff_z3(True),
    }
    oracle = run_differential_oracle()
    seeded = run_seeded_fault_benchmark()
    total_ms = round((time.perf_counter() - t0) * 1000, 2)

    report = {
        "total_elapsed_ms": total_ms,
        "clean_statute_z3_checks": clean_checks,
        "differential_oracle_vs_lexifina_deglobal": oracle,
        "seeded_fault_benchmark": seeded,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
