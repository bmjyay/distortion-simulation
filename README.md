# Debuzz — Cognitive Distortion Detection Simulation

A computational simulation for evaluating real-time cognitive distortion classification in spoken dialogue. Grounded in Beck's cognitive distortion framework, the system generates synthetic utterances across distortion categories, classifies them using an LLM pipeline augmented with linguistic features, and produces empirical evaluation metrics including accuracy, calibration, latency, and adversarial failure analysis.

This project forms the empirical component of a Cognitive Science senior thesis at Yale University.

## What this project does

The simulation programmatically generates hundreds of utterances spanning Beck's cognitive distortion categories at multiple severity levels (mild, moderate, severe), runs each utterance through a 4-stage classification pipeline, logs every result to a SQLite database, and produces a full evaluation report. An adversarial test set probes failure modes including sarcasm, metaphor, hedging, and context-dependent cases.

No human participants are required — the simulation is the empirical study.

## Project structure

```
distortion-simulation/
│
├── simulation/
│   ├── __init__.py
│   ├── generator.py        #  generates utterances from templates
│   ├── adversarial.py      # (adversarial) test cases designed to break the classifier
│   ├── runner.py           # main simulation loop — runs all utterances through pipeline
│   ├── analysis.py         # computes metrics, prints report, generates calibration plot
│   ├── report.py           # generates HTML report viewable in browser
│   └── results.db          # SQLite database (created after first run)
│
├── features/
│   ├── __init__.py
│   └── extractor.py        # extracts 4 linguistic features per utterance using spaCy
│
├── classifier/
│   ├── __init__.py
│   ├── prompt.py           # Beck-grounded system prompt for the LLM classifier
│   └── llm.py              # calls LLM API and parses JSON classification output
│
└── README.md
```
## File descriptions

### `simulation/generator.py`
Defines a template library of utterances for each Beck distortion category at mild, moderate, and severe severity levels. Uses slot-filling (`{V}` = situation, `{X}` = subject) with randomized vocabulary to generate many variants. The `generate_corpus(n_per_cell)` function returns a list of labeled utterance dicts. Increase `n_per_cell` to scale up the corpus size.

### `simulation/adversarial.py`
A hand-crafted set of utterances designed to probe classifier failure modes. Organized into four types:
- **Sarcasm** — absolutist language used non-sincerely (should NOT be flagged)
- **Metaphor** — catastrophizing-like surface form without literal meaning (should NOT be flagged)
- **Hedged** — genuine distortion content with metalinguistic qualification (should NOT be flagged)
- **Subtle** — genuine distortions expressed without obvious surface features (SHOULD be flagged)

### `simulation/runner.py`
The main entry point. Loads the full corpus (scripted + adversarial), runs each utterance through the feature extractor and LLM classifier, measures end-to-end latency, and saves every result to SQLite. Includes a 0.5 second delay between API calls to avoid rate limiting.

### `simulation/analysis.py`
Reads the results database and computes: overall accuracy, per-distortion precision/recall/F1, calibration metrics, adversarial breakdown by failure mode type, latency statistics (median, p95), and a full error taxonomy of false positives and false negatives. Also generates a calibration reliability diagram saved as `simulation/calibration.png`.

### `simulation/report.py`
Generates a self-contained HTML report (`simulation/report.html`) with color-coded accuracy tables, adversarial results, and an error log. Download and open in any browser.

### `features/extractor.py`
Extracts four linguistically motivated features per utterance using spaCy and regex, grounded in the linguistic markers associated with Beck's distortion categories:

| Feature | Description | Associated Distortions |
|---|---|---|
| `adj_density` | Ratio of adjective tokens to total tokens | Catastrophizing, emotional reasoning |
| `future_ratio` | Proportion of future-tense verb constructions | Fortune-telling, catastrophizing |
| `abs_freq` | Absolutist quantifier frequency (always, never, everyone, nothing) | All-or-nothing thinking, overgeneralization |
| `cue_score` | Pattern match against Beck-derived distortion templates | Mind-reading, labeling, jumping to conclusions |

### `classifier/prompt.py`
Defines the system prompt sent to the LLM on every classification call. The prompt grounds the model in Beck's framework, lists the distortion categories, describes what each linguistic feature means, and instructs the model to return calibrated low-confidence outputs when evidence is ambiguous. Explicitly instructs the model not to flag sarcasm, metaphor, or hedged statements.

### `classifier/llm.py`
Wraps the LLM API call. Sends each utterance with its feature scores to the LLM, parses the returned JSON (`distortion_type`, `confidence`, `explanation`), and handles errors gracefully. Strips markdown fences from responses before parsing.

## Tech stack

| Tool | Version | Purpose |
|---|---|---|
| Python | 3.12 | Primary language |
| [spaCy](https://spacy.io) | ≥3.7 | POS tagging and dependency parsing for feature extraction |
| [anthropic](https://pypi.org/project/anthropic/) | ≥0.94 | API client for LLM classification |
| [pandas](https://pandas.pydata.org) | ≥2.0 | Data loading and manipulation for analysis |
| [scikit-learn](https://scikit-learn.org) | ≥1.3 | Classification metrics (accuracy, precision, recall, F1) |
| [matplotlib](https://matplotlib.org) | ≥3.7 | Calibration reliability diagram |
| [numpy](https://numpy.org) | ≥1.26 | Numerical operations for calibration binning |
| SQLite3 | stdlib | Logging all classification events, features, and results |
| re | stdlib | Regex-based lexicon matching and distortion cue patterns |
| json | stdlib | Parsing structured LLM JSON output |

**LLM used:** set in `classifier/llm.py` (fast, low cost, suitable for simulation scale)
To switch to a more capable model, change the `model` field in `classifier/llm.py`.

## Environment setup

### Prerequisites
- Python 3.12+
- A GitHub Codespace, or any Linux/Mac environment
- An Anthropic API key (get one at [console.anthropic.com](https://console.anthropic.com))

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/distortion-simulation.git
cd distortion-simulation
```

### 2. Install dependencies

```bash
pip3 install spacy anthropic pandas scikit-learn matplotlib numpy
```

### 3. Download the spaCy English model

```bash
python3 -m spacy download en_core_web_sm
```

### 4. Set your API key

**For the current session only:**
```bash
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

**Permanently (add to shell config):**
```bash
echo 'export ANTHROPIC_API_KEY="sk-ant-your-key-here"' >> ~/.bashrc
source ~/.bashrc
```

**For GitHub Codespaces (most secure):**
Go to `github.com → Settings → Codespaces → Secrets` and add `ANTHROPIC_API_KEY` as a repository secret. It will be available automatically as an environment variable inside any codespace for this repo.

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

### Step 1 — Run the simulation (always run this first)

```bash
python3 -m simulation.runner
```

This will:
- Generate the full utterance corpus from templates
- Run all utterances through the feature extractor and LLM classifier
- Print live progress for every utterance
- Save all results to `simulation/results.db`
- Takes approximately 3–5 minutes for 188 utterances (0.5s delay per API call)

To increase corpus size, open `simulation/runner.py` and change:
```python
run_simulation(n_per_cell=8)   # increase this number
```

### Step 2 — Analyze results

```bash
python3 -m simulation.analysis
```

Prints a full text report to the terminal including overall accuracy, per-category metrics, adversarial breakdown, latency statistics, and false positive / false negative examples.

### Step 3 — Generate HTML report (optional, recommended)

```bash
python3 simulation/report.py
```

Saves `simulation/report.html`. Download it from the file explorer and open in a browser for a visual dashboard.

### Step 4 — Export to CSV (optional)

```bash
sqlite3 -header -csv simulation/results.db \
  "SELECT * FROM results;" > simulation/results.csv
```

Download `simulation/results.csv` and open in Excel or Google Sheets.


## Common errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'features'` | Python path issue | Make sure `sys.path` insert is at top of `runner.py` |
| `ModuleNotFoundError: No module named 'spacy'` | spaCy not installed | Run `pip3 install spacy && python3 -m spacy download en_core_web_sm` |
| `ModuleNotFoundError: No module named 'anthropic'` | Anthropic SDK not installed | Run `pip3 install anthropic` |
| `no such table: results` | Analysis run before simulation | Always run `runner.py` before `analysis.py` |
| `'ascii' codec can't encode character` | Curly quotes in prompt string | Use straight quotes `"` not `"` in `llm.py` user message |
| `KeyError: 'ANTHROPIC_API_KEY'` | API key not set | Run `export ANTHROPIC_API_KEY="sk-ant-..."` |
| `SyntaxError: invalid syntax` in `__init__.py` | Bash command written into file | Run `echo "" > simulation/__init__.py` to clear it |

## Interpreting results

**Overall accuracy** measures what proportion of utterances were classified into the correct distortion category (or correctly identified as `none`).

**Per-category accuracy** reveals which distortion types are hardest to detect. Categories with low accuracy are candidates for prompt improvement or additional features.

**Adversarial results** show where the classifier fails on edge cases:
- High false positive rate on sarcasm/metaphor → classifier over-relies on surface features
- High false negative rate on subtle cases → classifier misses distortions without explicit markers

**Calibration** measures whether the model's stated confidence matches its empirical accuracy. A perfectly calibrated model that says 0.8 confidence should be correct 80% of the time.

**Latency** is the time from utterance input to classification output. Target is under 3 seconds for real-time use on the Raspberry Pi hardware.


## Scaling up

To run a larger simulation:

```python
# in simulation/runner.py
run_simulation(n_per_cell=20)   # generates ~300+ utterances
```

To add more distortion categories, add entries to the `TEMPLATES` dict in `simulation/generator.py` following the same structure.

To add more adversarial cases, append entries to the `ADVERSARIAL` list in `simulation/adversarial.py`.

## Related hardware (Raspberry Pi prototype)

This simulation runs in a GitHub Codespace or any Python environment. The full real-time robot prototype runs on:

| Component | Role |
|---|---|
| Raspberry Pi 5 (4–8 GB) | Central compute — runs full pipeline on-device |
| Tonor USB conference microphone | Voice input, plug-and-play on Linux |
| Adafruit DRV2605L haptic driver | Buzz feedback via I2C GPIO |
| Vibrating mini motor disc | Physical haptic actuator |
| Waveshare 4.3" HDMI LCD | Status display / animated face |
| Piper TTS | On-device text-to-speech for verbal explanations |
| OpenAI Whisper (tiny/base) | On-device speech-to-text transcription |

## References

- Beck, A. T. (1979). *Cognitive therapy and the emotional disorders.* Penguin Books.
- Beck, J. S. (2011). *Cognitive behavior therapy: Basics and beyond* (2nd ed.). Guilford Press.
- Burns, D. D. (1980). *Feeling good: The new mood therapy.* William Morrow.
- Al-Mosaiwi, M., & Johnstone, T. (2018). In an absolute state: Elevated use of absolutist words is a marker specific to anxiety, depression, and suicidal ideation. *Clinical Psychological Science, 6*(4), 529–542.
- Pennebaker, J. W., Boyd, R. L., Jordan, K., & Blackburn, K. (2015). *The development and psychometric properties of LIWC2015.* University of Texas at Austin.
- Niculescu-Mizil, A., & Caruana, R. (2005). Predicting good probabilities with supervised learning. *Proceedings of the 22nd ICML.*

---
## Bayan Mohamed  Yale University Senior Thesis