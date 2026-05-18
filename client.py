import os
from dotenv import load_dotenv

load_dotenv()

_api_key = os.environ.get("ANTHROPIC_API_KEY", "")
USE_MOCK = not bool(_api_key)

client = None
if not USE_MOCK:
    from anthropic import Anthropic
    client = Anthropic(api_key=_api_key)
