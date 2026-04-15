# simulation/analysis.py
import sqlite3, pandas as pd
from sklearn.metrics import (
    classification_report, confusion_matrix,
    accuracy_score
)
import matplotlib.pyplot as plt
import numpy as np

DB = "simulation/results.db"

def load() -> pd.DataFrame:
    conn = sqlite3.connect(DB)
    df   = pd.read_sql("SELECT * FROM results", conn)
    conn.close()
    return df

def report(df: pd.DataFrame):
    print("=" * 60)
    print("OVERALL ACCURACY")
    print(f"  {accuracy_score(df.ground_truth, df.predicted):.3f}")

    print("\nPER-CATEGORY CLASSIFICATION REPORT")
    print(classification_report(df.ground_truth, df.predicted))

    print("\nBY SEVERITY")
    for sev in ["mild", "moderate", "severe"]:
        sub = df[df.severity == sev]
        if len(sub):
            acc = accuracy_score(sub.ground_truth, sub.predicted)
            print(f"  {sev:10s}  acc={acc:.3f}  n={len(sub)}")

    print("\nADVERSARIAL RESULTS")
    adv = df[df.adversarial_type != ""]
    for atype in adv.adversarial_type.unique():
        sub = adv[adv.adversarial_type == atype]
        acc = accuracy_score(sub.ground_truth, sub.predicted)
        print(f"  {atype:20s}  acc={acc:.3f}  n={len(sub)}")

    print("\nLATENCY")
    print(f"  median: {df.latency_ms.median():.0f}ms")
    print(f"  p95:    {df.latency_ms.quantile(0.95):.0f}ms")

def calibration_plot(df: pd.DataFrame):
    """Reliability diagram — does confidence match accuracy?"""
    bins    = np.linspace(0, 1, 11)
    centers, accs, counts = [], [], []
    for lo, hi in zip(bins[:-1], bins[1:]):
        mask = (df.confidence >= lo) & (df.confidence < hi)
        if mask.sum() == 0: continue
        centers.append((lo + hi) / 2)
        accs.append(df[mask].correct.mean())
        counts.append(mask.sum())

    plt.figure(figsize=(6, 5))
    plt.plot([0, 1], [0, 1], 'k--', alpha=0.4, label="Perfect calibration")
    plt.bar(centers, accs, width=0.08, alpha=0.7,
            color="#c4531a", label="Model")
    plt.xlabel("Confidence"); plt.ylabel("Accuracy")
    plt.title("Reliability Diagram")
    plt.legend(); plt.tight_layout()
    plt.savefig("simulation/calibration.png", dpi=150)
    print("Saved: simulation/calibration.png")

def error_taxonomy(df: pd.DataFrame):
    """Print false positives and negatives by type."""
    fp = df[(df.ground_truth == "none") & (df.predicted != "none")]
    fn = df[(df.ground_truth != "none") & (df.predicted == "none")]
    print(f"\nFalse positives: {len(fp)}")
    for _, row in fp.iterrows():
        print(f"  [{row.adversarial_type}] {row.utterance[:70]}")
        print(f"    → predicted: {row.predicted} ({row.confidence:.2f})")
    print(f"\nFalse negatives: {len(fn)}")
    for _, row in fn.iterrows():
        print(f"  [{row.adversarial_type}] {row.utterance[:70]}")
        print(f"    → predicted: {row.predicted} ({row.confidence:.2f})")

if __name__ == "__main__":
    df = load()
    report(df)
    calibration_plot(df)
    error_taxonomy(df)