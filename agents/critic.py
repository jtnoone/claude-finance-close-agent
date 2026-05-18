import json
from client import USE_MOCK, client
from mock_responses import MOCK_CRITIC

SYSTEM_PROMPT = """You are a finance editorial reviewer. Score the provided close commentary
on three dimensions and return ONLY valid JSON — no prose outside the JSON block.

Scoring rubric:
- factual_accuracy (0-10): Do all numbers match the source variance data? Is causality correct?
- executive_tone (0-10): Is the language board-appropriate? Clear and direct without jargon?
- completeness (0-10): Are all significant variances (>2% or >$500K) addressed? Is there an outlook?

Return this exact shape:
{
  "factual_accuracy": {"score": int, "max": 10, "notes": "string"},
  "executive_tone":   {"score": int, "max": 10, "notes": "string"},
  "completeness":     {"score": int, "max": 10, "notes": "string"},
  "overall": {
    "verdict": "PASS" or "FAIL",
    "total_score": int,
    "max_score": 30
  }
}

PASS = total_score >= 24. FAIL = total_score < 24."""


def run_critic(commentary: str, analyst_output: str) -> dict:
    if USE_MOCK:
        return MOCK_CRITIC

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": (
                f"VARIANCE ANALYSIS (ground truth):\n{analyst_output}\n\n"
                f"COMMENTARY TO REVIEW:\n{commentary}"
            ),
        }],
    )

    raw = response.content[0].text.strip()
    # Strip markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    return json.loads(raw.strip())
