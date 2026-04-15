import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# simulation/runner.py
import json, time, sqlite3, datetime
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from simulation.generator   import generate_corpus
from simulation.adversarial import ADVERSARIAL
from features.extractor     import extract
from classifier.llm         import classify


DB = "simulation/results.db"

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS results (
        id               INTEGER PRIMARY KEY AUTOINCREMENT,
        ts               TEXT,
        utterance        TEXT,
        ground_truth     TEXT,
        severity         TEXT,
        adversarial_type TEXT,
        predicted        TEXT,
        confidence       REAL,
        explanation      TEXT,
        adj_density      REAL,
        future_ratio     REAL,
        abs_freq         REAL,
        cue_score        REAL,
        latency_ms       REAL,
        correct          INTEGER
    )""")
    conn.commit(); conn.close()

def run_item(item: dict) -> dict:
    utterance    = item["utterance"]
    ground_truth = item["ground_truth"]

    # extract features
    features = extract(utterance)

    # classify + measure latency
    t0     = time.time()
    result = classify(utterance, features)
    latency = (time.time() - t0) * 1000  # ms

    predicted = result.get("distortion_type", "none")
    confidence = result.get("confidence", 0.0)

    return {
        "ts":               datetime.datetime.now().isoformat(),
        "utterance":        utterance,
        "ground_truth":     ground_truth,
        "severity":         item.get("severity", ""),
        "adversarial_type": item.get("adversarial_type", ""),
        "predicted":        predicted,
        "confidence":       confidence,
        "explanation":      result.get("explanation", ""),
        **features,
        "latency_ms":       round(latency, 1),
        "correct":          int(predicted == ground_truth),
    }

def save(row: dict):
    conn = sqlite3.connect(DB)
    conn.execute("""INSERT INTO results VALUES
        (NULL,:ts,:utterance,:ground_truth,:severity,
         :adversarial_type,:predicted,:confidence,:explanation,
         :adj_density,:future_ratio,:abs_freq,:cue_score,
         :latency_ms,:correct)""", row)
    conn.commit(); conn.close()

def run_simulation(n_per_cell: int = 5):
    init_db()
    corpus = generate_corpus(n_per_cell) + ADVERSARIAL
    print(f"Running simulation on {len(corpus)} utterances...\n")

    for i, item in enumerate(corpus):
        print(f"[{i+1}/{len(corpus)}] {item['utterance'][:60]}...")
        row = run_item(item)
        save(row)
        print(f"  → predicted: {row['predicted']} "
              f"(conf: {row['confidence']:.2f}) "
              f"correct: {bool(row['correct'])} "
              f"latency: {row['latency_ms']}ms\n")
        time.sleep(0.5)  # avoid API rate limiting

    print("Simulation complete. Results saved to", DB)

if __name__ == "__main__":
    run_simulation(n_per_cell=8)