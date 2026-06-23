"""
anonymize.py — k-anonymity pipeline for GDPR-style de-identification.

Generalises/suppresses quasi-identifiers until every record shares its
quasi-identifier combination with at least (k-1) others, then writes a
before/after compliance report.

Usage:
    python anonymize.py                      # runs on a generated demo dataset
    python anonymize.py --input people.csv --k 5 --quasi age,zipcode,gender
"""
import argparse
import pandas as pd
import numpy as np


# ---------- generalisation strategies ----------
def generalise_age(series: pd.Series, width: int = 10) -> pd.Series:
    lo = (series // width) * width
    return lo.astype(int).astype(str) + "-" + (lo + width - 1).astype(int).astype(str)


def generalise_zip(series: pd.Series, keep: int = 3) -> pd.Series:
    s = series.astype(str).str.zfill(5)
    return s.str.slice(0, keep) + "*" * (5 - keep)


def suppress(series: pd.Series) -> pd.Series:
    return pd.Series(["*"] * len(series), index=series.index)


def k_anonymity_groups(df: pd.DataFrame, quasi: list[str]) -> pd.Series:
    return df.groupby(quasi).transform("size")


def enforce_k(df: pd.DataFrame, quasi: list[str], k: int) -> pd.DataFrame:
    """Progressively coarsen quasi-identifiers until k-anonymity holds,
    suppressing only the residual rows that no generalisation could fix."""
    out = df.copy()
    age_widths = [10, 20, 40]          # ladder of age-band widths
    zip_keeps = [3, 2, 1, 0]           # ladder of zip prefix lengths (0 = full mask)
    ai, zi = 0, 0

    def regenerate():
        if "age" in quasi and np.issubdtype(df["age"].dtype, np.number):
            out["age"] = generalise_age(df["age"], width=age_widths[ai])
        if "zipcode" in quasi:
            keep = zip_keeps[zi]
            out["zipcode"] = generalise_zip(df["zipcode"], keep=keep) if keep else "*"

    regenerate()
    # alternately widen age then zip until k is met or ladders exhausted
    while k_anonymity_groups(out, quasi).min() < k:
        advanced = False
        if zi < len(zip_keeps) - 1:
            zi += 1; advanced = True
        elif ai < len(age_widths) - 1:
            ai += 1; advanced = True
        if not advanced:
            break
        regenerate()

    # suppress any residual rare rows only (last resort, minimal)
    rare = k_anonymity_groups(out, quasi) < k
    if rare.any():
        for col in quasi:
            out.loc[rare, col] = "*"
    return out


def report(before: pd.DataFrame, after: pd.DataFrame, quasi: list[str], k: int) -> str:
    g_before = before.groupby(quasi).size()
    g_after = after.groupby(quasi).size()
    lines = [
        "GDPR k-ANONYMITY COMPLIANCE REPORT",
        "=" * 40,
        f"Target k: {k}",
        f"Records: {len(before)}",
        f"Quasi-identifiers: {', '.join(quasi)}",
        "",
        f"BEFORE  -> smallest group size: {g_before.min()}  (k-anonymous: {g_before.min() >= k})",
        f"AFTER   -> smallest group size: {g_after.min()}  (k-anonymous: {g_after.min() >= k})",
        "",
        f"Unique quasi-combos before: {before[quasi].drop_duplicates().shape[0]}",
        f"Unique quasi-combos after:  {after[quasi].drop_duplicates().shape[0]}",
        f"Records fully suppressed: {int((after[quasi] == '*').all(axis=1).sum())}",
        "",
        "RESULT: " + ("✅ COMPLIANT — dataset satisfies k-anonymity."
                      if g_after.min() >= k else
                      "⚠️ NOT fully compliant — increase generalisation or k."),
    ]
    return "\n".join(lines)


def demo_data(n: int = 300) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    return pd.DataFrame({
        "name": [f"person_{i}" for i in range(n)],
        "age": rng.integers(18, 80, n),
        "zipcode": rng.integers(10000, 99999, n),
        "gender": rng.choice(["M", "F", "X"], n),
        "diagnosis": rng.choice(["flu", "asthma", "diabetes", "none"], n),  # sensitive attr
    })


def main(input_path, k, quasi):
    df = pd.read_csv(input_path) if input_path else demo_data()
    quasi = [q.strip() for q in quasi.split(",")]

    anon = enforce_k(df, quasi, k)
    # drop direct identifiers entirely
    for ident in ("name", "email", "ssn", "phone"):
        if ident in anon.columns:
            anon = anon.drop(columns=ident)

    anon.to_csv("anonymized.csv", index=False)
    rep = report(df, anon, quasi, k)
    with open("compliance_report.txt", "w") as f:
        f.write(rep)
    print(rep)
    print("\nWrote anonymized.csv and compliance_report.txt")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=None)
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--quasi", default="age,zipcode,gender")
    a = ap.parse_args()
    main(a.input, a.k, a.quasi)
