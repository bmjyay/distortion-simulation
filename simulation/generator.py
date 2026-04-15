# simulation/generator.py
import random, itertools

# ── Template library ──────────────────────────────────────────
# Each entry: (distortion_type, severity, template)
# {X} = subject slot, {V} = verb/situation slot

TEMPLATES = {

  "catastrophizing": {
    "mild": [
      "I'm a bit worried that {V} might not go well.",
      "This could potentially cause some problems with {V}.",
    ],
    "moderate": [
      "If {V} goes wrong, everything will fall apart.",
      "I just know {V} is going to be a disaster.",
    ],
    "severe": [
      "If {V} fails, my entire life is over and I'll never recover.",
      "This is the worst thing that has ever happened — {V} will ruin everything forever.",
    ]
  },

  "all_or_nothing": {
    "mild": [
      "I either do {V} perfectly or there's not much point.",
      "It worked out, but only barely — not a real success.",
    ],
    "moderate": [
      "If I can't do {V} perfectly, I might as well not do it at all.",
      "People either succeed completely or they're total failures.",
    ],
    "severe": [
      "I always fail completely at everything I try — there are no in-betweens.",
      "Everything is either a total success or an utter disaster. Nothing else exists.",
    ]
  },

  "overgeneralization": {
    "mild": [
      "This kind of thing tends to keep happening to me.",
      "It seems like {V} never quite works out for me.",
    ],
    "moderate": [
      "This always happens to me. I never catch a break.",
      "Every single time I try {V}, something goes wrong.",
    ],
    "severe": [
      "I always fail at everything, every single time, without exception.",
      "Nothing ever works out for me. It has never once gone right.",
    ]
  },

  "fortune_telling": {
    "mild": [
      "I have a feeling {V} probably won't go as planned.",
      "I think {V} will likely be more difficult than expected.",
    ],
    "moderate": [
      "I know for a fact that {V} is going to go badly.",
      "This will definitely not work out — I can already tell.",
    ],
    "severe": [
      "I know with absolute certainty that {V} will fail and destroy everything.",
      "It's inevitable — {V} will be a catastrophic failure no matter what I do.",
    ]
  },

  "mind_reading": {
    "mild": [
      "I think they might be a little disappointed in me.",
      "She probably finds {V} a bit annoying.",
    ],
    "moderate": [
      "I know they think I'm incompetent because of {V}.",
      "Everyone in the room was judging me during {V}.",
    ],
    "severe": [
      "Everyone thinks I'm a complete failure and they always have.",
      "I know for certain that nobody respects me and they never will.",
    ]
  },

  "emotional_reasoning": {
    "mild": [
      "I feel a bit nervous about {V}, so it must be risky.",
      "I feel uneasy, so something probably is wrong.",
    ],
    "moderate": [
      "I feel like a failure, so I must actually be one.",
      "This feels completely hopeless, so it definitely is hopeless.",
    ],
    "severe": [
      "I feel completely worthless, therefore I am worthless — feelings don't lie.",
      "I feel like nothing will ever improve, so nothing ever will.",
    ]
  },

  "labeling": {
    "mild": [
      "I made a mistake on {V} — I'm not very good at this.",
      "I forgot something again — I can be so careless sometimes.",
    ],
    "moderate": [
      "I failed at {V} — I'm a failure.",
      "I lost my temper — I'm a terrible, awful person.",
    ],
    "severe": [
      "I made one mistake and I am a complete and total loser forever.",
      "I'm a worthless, broken, hopeless person and that will never change.",
    ]
  },

  "none": {
    "control": [
      "I'm a little nervous about the presentation but I've prepared well.",
      "That didn't go perfectly, but I learned something from it.",
      "I'm going to try my best and see what happens.",
      "It was a difficult situation but I handled it reasonably well.",
      "I feel stressed about {V} but I know I can work through it.",
    ]
  }
}

SUBJECTS = ["I", "things", "my work", "my relationships"]
SITUATIONS = [
    "the presentation", "the exam", "the job interview",
    "the project", "the conversation", "the meeting",
    "my relationship", "this decision"
]

def fill(template: str) -> str:
    return (template
        .replace("{X}", random.choice(SUBJECTS))
        .replace("{V}", random.choice(SITUATIONS)))

def generate_corpus(n_per_cell: int = 5) -> list[dict]:
    """
    Generate a corpus entry for every
    (distortion_type, severity) combination.
    Returns list of dicts with keys:
      utterance, distortion_type, severity, ground_truth
    """
    corpus = []
    for dtype, severities in TEMPLATES.items():
        for severity, templates in severities.items():
            for _ in range(n_per_cell):
                t = random.choice(templates)
                corpus.append({
                    "utterance":       fill(t),
                    "distortion_type": dtype,
                    "severity":        severity,
                    "ground_truth":    dtype,
                })
    return corpus