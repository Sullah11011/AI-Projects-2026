"""
siem_optimizer.py — reduce SIEM false positives with smarter correlation.

Generates a synthetic alert stream (or reads your own), then applies a set of
noise-reduction rules (deduplication, allow-listing, frequency thresholds,
business-hours context) and reports the before/after alert volume.

Usage:
    python siem_optimizer.py                 # synthetic demo
    python siem_optimizer.py --input alerts.csv
        (CSV columns: timestamp,source_ip,user,rule,severity)
"""
import argparse
import pandas as pd
import numpy as np

# IPs/users we trust (in real life: load from asset inventory / IdP)
ALLOW_IPS = {"10.0.0.5", "10.0.0.6"}          # known scanners / monitoring
ALLOW_USERS = {"svc_backup", "svc_monitor"}    # service accounts
NOISY_RULES = {"Login Success", "DNS Query", "Heartbeat"}  # low-value when isolated


def synth_alerts(n: int = 4000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    base = pd.Timestamp("2025-06-01 00:00:00")
    rules = (["Login Success"] * 40 + ["DNS Query"] * 25 + ["Heartbeat"] * 15 +
             ["Failed Login"] * 10 + ["Port Scan"] * 5 + ["Malware Signature"] * 3 +
             ["Privilege Escalation"] * 2)
    df = pd.DataFrame({
        "timestamp": [base + pd.Timedelta(seconds=int(s)) for s in rng.integers(0, 86400 * 3, n)],
        "source_ip": rng.choice([f"10.0.0.{i}" for i in range(1, 20)] + ["8.8.8.8", "45.33.1.9"], n),
        "user": rng.choice(["alice", "bob", "carol", "svc_backup", "svc_monitor"], n),
        "rule": rng.choice(rules, n),
        "severity": rng.choice(["low", "medium", "high"], n, p=[0.7, 0.25, 0.05]),
    })
    return df.sort_values("timestamp").reset_index(drop=True)


def reduce_noise(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    df = df.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    n0 = len(df)
    stats = {"original": n0}

    # 1) allow-list trusted infra / service accounts on low-severity noise
    mask_allow = ((df["source_ip"].isin(ALLOW_IPS) | df["user"].isin(ALLOW_USERS))
                  & (df["severity"] == "low"))
    df = df[~mask_allow]
    stats["after_allowlist"] = len(df)

    # 2) drop isolated low-value rules at low severity
    mask_noisy = df["rule"].isin(NOISY_RULES) & (df["severity"] == "low")
    df = df[~mask_noisy]
    stats["after_noisy_rules"] = len(df)

    # 3) deduplicate: same (ip, user, rule) within a 60s window -> keep one
    df = df.sort_values("timestamp")
    df["bucket"] = df["timestamp"].dt.floor("60s")
    df = df.drop_duplicates(subset=["source_ip", "user", "rule", "bucket"])
    df = df.drop(columns="bucket")
    stats["after_dedup"] = len(df)

    # 4) frequency threshold: a rule firing >200x from one IP is likely noise, not 200 incidents
    counts = df.groupby(["source_ip", "rule"])["severity"].transform("size")
    df = df[~((counts > 200) & (df["severity"] == "low"))]
    stats["after_frequency"] = len(df)

    stats["final"] = len(df)
    stats["reduction_pct"] = round((1 - len(df) / n0) * 100, 1)
    return df.reset_index(drop=True), stats


def main(input_path):
    df = pd.read_csv(input_path) if input_path else synth_alerts()
    clean, stats = reduce_noise(df)

    print("SIEM NOISE-REDUCTION REPORT")
    print("=" * 40)
    print(f"Original alerts:          {stats['original']:>6}")
    print(f" after allow-listing:     {stats['after_allowlist']:>6}")
    print(f" after noisy-rule filter: {stats['after_noisy_rules']:>6}")
    print(f" after dedup (60s window): {stats['after_dedup']:>6}")
    print(f" after frequency cap:     {stats['after_frequency']:>6}")
    print("-" * 40)
    print(f"FINAL high-signal alerts: {stats['final']:>6}")
    print(f"False-positive reduction: {stats['reduction_pct']}%")

    clean.to_csv("high_signal_alerts.csv", index=False)
    pd.Series(stats).to_csv("reduction_summary.csv")
    print("\nWrote high_signal_alerts.csv and reduction_summary.csv")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=None)
    main(ap.parse_args().input)
