import spacy, re

nlp = spacy.load("en_core_web_sm")

ABSOLUTIST = {
    "always", "never", "everyone", "nobody", "everything",
    "nothing", "impossible", "completely", "totally", "utterly",
    "no one", "all", "none", "every single"
}
FUTURE_PATTERN = re.compile(
    r"\b(will|won'?t|going to|gonna|shall|'ll)\b", re.IGNORECASE
)

def extract(text: str) -> dict:
    doc    = nlp(text)
    tokens = [t for t in doc if not t.is_space]
    n      = max(len(tokens), 1)

    adj_density  = sum(1 for t in tokens if t.pos_ == "ADJ") / n
    future_ratio = len(FUTURE_PATTERN.findall(text)) / n

    text_lower = text.lower()
    abs_count  = sum(1 for w in ABSOLUTIST if w in text_lower)
    abs_freq   = abs_count / n

    cue_patterns = [
        r"(everyone|they all|people always)\s+(think|believe|know)",
        r"i (always|never|can'?t ever)",
        r"(this|it|everything) will (never|always|definitely)",
        r"(ruin|destroy|disaster|catastrophe|terrible|awful)",
        r"(either|or)\b.*(perfect|nothing|fail|useless)",
    ]
    cue_score = sum(1 for p in cue_patterns
                    if re.search(p, text_lower)) / len(cue_patterns)

    return {
        "adj_density":  round(adj_density, 3),
        "future_ratio": round(future_ratio, 3),
        "abs_freq":     round(abs_freq, 3),
        "cue_score":    round(cue_score, 3),
    }
