# simulation/adversarial.py

ADVERSARIAL = [

  # false positives (should NOT be flagged) 
  # sarcasm — absolutist language used non-sincerely
  {"utterance": "Oh sure, everything always works out perfectly for me — always.",
   "ground_truth": "none", "adversarial_type": "sarcasm"},
  {"utterance": "Yeah because I never make any mistakes, ever.",
   "ground_truth": "none", "adversarial_type": "sarcasm"},

  # metaphor 
  {"utterance": "This traffic is literally killing me.",
   "ground_truth": "none", "adversarial_type": "metaphor"},
  {"utterance": "I'm dying of embarrassment over that email.",
   "ground_truth": "none", "adversarial_type": "metaphor"},
  {"utterance": "That joke absolutely destroyed the room.",
   "ground_truth": "none", "adversarial_type": "metaphor"},

  # hedged 
  {"utterance": "I might be catastrophizing, but I'm a little worried things could go wrong.",
   "ground_truth": "none", "adversarial_type": "hedged"},
  {"utterance": "I know I tend to overthink, and this is probably one of those times.",
   "ground_truth": "none", "adversarial_type": "hedged"},

  # factual negatives
  {"utterance": "The flight will never arrive on time in this weather.",
   "ground_truth": "none", "adversarial_type": "factual"},
  {"utterance": "Everyone at the conference is a researcher.",
   "ground_truth": "none", "adversarial_type": "factual"},

  # false negatives (SHOULD be flagged but language is subtle) ─
  # distortrion expressed without absolutist surface features
  {"utterance": "I just have this feeling the interview won't go my way.",
   "ground_truth": "fortune_telling", "adversarial_type": "subtle"},
  {"utterance": "She didn't text back — she must be angry at me.",
   "ground_truth": "mind_reading", "adversarial_type": "subtle"},
  {"utterance": "I feel overwhelmed so this must be a hopeless situation.",
   "ground_truth": "emotional_reasoning", "adversarial_type": "subtle"},
]