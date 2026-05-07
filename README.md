# Cognitive Distortion Detection Simulation

A computational simulation for evaluating cognitive distortion classification in spoken dialogue. The system is grouned in Beck's cognitive distortion framework and generates synthetic utterances across distortion categories, classifies them using an LLM pipeline  with linguistic features, and outputs (evaluation) metrics ie accuracy, calibration, latency, and adversarial failure analysis.

## What this project does

The simulation generates utterances via Beck's cognitive distortion categories at multiple severity levels (mild, moderate, severe), runs each utterance through a classification pipeline, logs results to a SQLite database, and produces a full evaluation report. No human participants are required — the simulation is the empirical study.

## Project structure
## FILES:

### `simulation/generator.py`
Defines a template library of utterances for each Beck distortion category at mild, moderate, and severe severity levels. Uses slot-filling (`{V}` = situation, `{X}` = subject) with randomized vocabulary to generate many variants. The `generate_corpus(n_per_cell)` function returns a list of labeled utterance dicts. Increase `n_per_cell` to scale up the corpus size.

### `simulation/adversarial.py`
A hand-crafted set of utterances designed to probe classifier failure modes. Organized into four types:
- **Sarcasm** — absolutist language used non-sincerely (should NOT be flagged)
- **Metaphor** — catastrophizing-like surface form without literal meaning (should NOT be flagged)
- **Hedged** — genuine distortion content with metalinguistic qualification (should NOT be flagged)
- **Subtle** — genuine distortions expressed without obvious surface features (SHOULD be flagged)

### `simulation/runner.py`

### `simulation/analysis.py`

### `simulation/report.py`

### `features/extractor.py`

### `classifier/prompt.py`

### `classifier/llm.py`

## Tech stack

* Python 3.12
* [spaCy](https://spacy.io)
* [anthropic](https://pypi.org/project/anthropic/)| API client for LLM classification
* [pandas](https://pandas.pydata.org) Data loading and manipulation for analysis 
* [scikit-learn](https://scikit-learn.org) Classification metrics (accuracy, precision, recall, F1) 
* [matplotlib](https://matplotlib.org) Calibration reliability diagram
* [numpy](https://numpy.org) Numerical operations for calibration binning 
* SQLite3 stdlib Logging all classification events, features, and results 
* re stdlib Regex-based lexicon matching and distortion cue patterns 
* json Parsing structured LLM JSON output

## Environment setup

### Prerequisites
- Python 3.12+
- A GitHub Codespace, or any Linux/Mac environment
- An Anthropic API key
- 
### 1. Clone the repository

```bash
git clone https://github.com/yourusername/distortion-simulation.git
cd distortion-simulation
```

### 2. Install dependencies

```bash
pip3 install spacy anthropic pandas scikit-learn matplotlib numpy
```

### 3. Downloading spaCy English model

```bash
python3 -m spacy download en_core_web_sm
```

### 4. Setting API key

**For the current session only:**
```bash
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

**Permanently (add to shell config):**
```bash
echo 'export ANTHROPIC_API_KEY="sk-ant-your-key-here"' >> ~/.bashrc
source ~/.bashrc
``

### 5. Verify setup

```bash
# confirm spaCy model loaded
python3 -c "import spacy; nlp = spacy.load('en_core_web_sm'); print('spaCy OK')"

# confirm API key is set
echo $ANTHROPIC_API_KEY

# confirm anthropic SDK works
python3 -c "import anthropic; print('anthropic OK')"
```

## Running the simulation

### Step 1 — Run the simulation

```bash
python3 -m simulation.runner
```

 increase corpus size, open `simulation/runner.py` and change:
```python
run_simulation(n_per_cell=8)   # increase this #
```

### Step 2 — Analyze results

```bash
python3 -m simulation.analysis
```


### Step 3 — Generate HTML report (optional, recommended)

```bash
python3 simulation/report.py
```

### Step 4 — Export to CSV (optional)

```bash
sqlite3 -header -csv simulation/results.db \
  "SELECT * FROM results;" > simulation/results.csv
```
## Common errors and fixes

## Results

**Overall accuracy** 
**PerCategory accuracy**
**Adversarial results** 
**Calibration** 
**Latency**

## References

- Beck, A. T. (1979). *Cognitive therapy and the emotional disorders.* Penguin Books.
- Beck, J. S. (2011). *Cognitive behavior therapy: Basics and beyond* (2nd ed.). Guilford Press.
- Burns, D. D. (1980). *Feeling good: The new mood therapy.* William Morrow.
- Al-Mosaiwi, M., & Johnstone, T. (2018). In an absolute state: Elevated use of absolutist words is a marker specific to anxiety, depression, and suicidal ideation. *Clinical Psychological Science, 6*(4), 529–542.
- Pennebaker, J. W., Boyd, R. L., Jordan, K., & Blackburn, K. (2015). *The development and psychometric properties of LIWC2015.* University of Texas at Austin.
- Niculescu-Mizil, A., & Caruana, R. (2005). Predicting good probabilities with supervised learning. *Proceedings of the 22nd ICML.*

---
## Bayan Mohamed * Yale University Senior Thesis
