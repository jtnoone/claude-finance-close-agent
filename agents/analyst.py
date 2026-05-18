import json
from client import USE_MOCK, client
from mock_responses import MOCK_ANALYST

SYSTEM_PROMPT = """You are a senior financial analyst. Given budget vs actual variance data,
identify all significant variances (>2% or >$500K), categorize each as VOLUME, PRICE, MIX,
FX, or TIMING, and flag any that warrant management attention. Be precise with numbers."""


def run_analyst(variance_data: dict) -> str:
    if USE_MOCK:
        return MOCK_ANALYST

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": f"Analyze these variances:\n\n{json.dumps(variance_data, indent=2)}",
        }],
    )
    return response.content[0].text
