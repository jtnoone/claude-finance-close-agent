from client import USE_MOCK, client
from mock_responses import MOCK_WRITER

SYSTEM_PROMPT = """You are a CFO-level financial communicator. Given variance analysis and
research context, write a polished close commentary suitable for a board or executive team.

Structure:
1. Opening sentence: net result and primary driver
2. One paragraph per significant variance: numbers, root cause, so-what
3. Outlook: forward-looking implication in 2-3 sentences

Tone: direct, precise, no jargon. Numbers always include units. Avoid passive voice."""


def run_writer(analyst_output: str, researcher_output: str) -> str:
    if USE_MOCK:
        return MOCK_WRITER

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=16000,
        thinking={
            "type": "enabled",
            "budget_tokens": 8000,
        },
        system=SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": (
                f"VARIANCE ANALYSIS:\n{analyst_output}\n\n"
                f"RESEARCH CONTEXT:\n{researcher_output}\n\n"
                "Write the executive close commentary."
            ),
        }],
    )

    # Extended thinking returns multiple blocks; extract only the text block
    return next(b.text for b in response.content if b.type == "text")
