import json
from client import USE_MOCK, client
from mock_responses import MOCK_RESEARCHER

# --- Tool definitions (same shape whether mock or live) ---

TOOLS = [
    {
        "name": "get_prior_period_data",
        "description": "Returns the prior quarter's budget vs actual variance for a given line item.",
        "input_schema": {
            "type": "object",
            "properties": {
                "line_item": {"type": "string", "description": "e.g. 'Revenue', 'COGS'"},
                "period":    {"type": "string", "description": "e.g. 'Q2 2025'"},
            },
            "required": ["line_item", "period"],
        },
    },
    {
        "name": "get_industry_benchmark",
        "description": "Returns the industry peer average variance for a given line item.",
        "input_schema": {
            "type": "object",
            "properties": {
                "line_item": {"type": "string"},
                "industry":  {"type": "string", "description": "e.g. 'Manufacturing', 'Retail'"},
            },
            "required": ["line_item", "industry"],
        },
    },
    {
        "name": "get_fx_impact",
        "description": "Returns the estimated FX impact on a revenue line for a given region and period.",
        "input_schema": {
            "type": "object",
            "properties": {
                "region": {"type": "string", "description": "e.g. 'APAC', 'EMEA'"},
                "period": {"type": "string"},
            },
            "required": ["region", "period"],
        },
    },
]

# --- Mock tool execution ---

def _execute_tool(name: str, inputs: dict) -> str:
    if name == "get_prior_period_data":
        return json.dumps({"line_item": inputs["line_item"], "prior_variance_pct": -3.1, "period": inputs["period"]})
    if name == "get_industry_benchmark":
        benchmarks = {"Revenue": 2.4, "Cost of Goods Sold": 3.1, "Operating Expenses": 1.8}
        return json.dumps({"line_item": inputs["line_item"], "peer_avg_variance_pct": benchmarks.get(inputs["line_item"], 2.0)})
    if name == "get_fx_impact":
        return json.dumps({"region": inputs["region"], "fx_impact_usd": -950000, "rate_change_pct": -4.2})
    return json.dumps({"error": "unknown tool"})


SYSTEM_PROMPT = """You are a financial research analyst. Given variance analysis output,
use the available tools to gather prior period comparisons, industry benchmarks, and FX
context. Synthesize the findings into a concise research brief that will inform executive
commentary."""


def run_researcher(analyst_output: str, variance_data: dict) -> str:
    if USE_MOCK:
        return MOCK_RESEARCHER

    messages = [{
        "role": "user",
        "content": f"Variance analysis:\n{analyst_output}\n\nRaw data:\n{json.dumps(variance_data, indent=2)}\n\nGather relevant context using the available tools.",
    }]

    # Agentic loop — keep going until Claude stops calling tools
    while True:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=2048,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            return next(b.text for b in response.content if hasattr(b, "text"))

        # Process tool calls
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = _execute_tool(block.name, block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                })

        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})
