import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import anthropic, json
from classifier.prompt import SYSTEM_PROMPT

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

def classify(text: str, features: dict) -> dict:
    user_msg = (
        f'Utterance: "{text}"\n\n'
        f'Linguistic features: {json.dumps(features)}'
    )
    try:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=256,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": user_msg}]
        )
        raw = response.content[0].text.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        result = json.loads(raw)
        print(f"  [LLM] {result}")
        return result
    except Exception as e:
        print(f"  [LLM ERROR] {e}")
        return {"distortion_type": "none", "confidence": 0.0, "explanation": ""}
