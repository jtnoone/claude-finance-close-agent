# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run Streamlit web UI
streamlit run app.py

# Run FastAPI REST server
uvicorn api.main:app --reload

# Run pipeline directly (CLI)
python orchestrator.py

# Run tests
pytest evals/test_pipeline.py -v

# Run a single test class
pytest evals/test_pipeline.py::TestWriter -v
```

## Environment

Copy `.env.example` to `.env` and set `ANTHROPIC_API_KEY`. Without a key, the system runs in **mock mode** using pre-recorded responses from `mock_responses.py` — all tests pass in mock mode without hitting the API.

## Architecture

A four-agent pipeline that takes structured variance data (budget vs. actual) and produces CFO-level commentary. Agents run sequentially; each agent's output feeds into the next.

```
VarianceReport → Analyst → Researcher → Writer → Critic → PipelineResult
```

**Agent model assignments:**
- **Analyst** (`agents/analyst.py`) — `claude-haiku-4-5`: identifies variances >2% or >$500K, categorizes into VOLUME / PRICE / MIX / FX / TIMING
- **Researcher** (`agents/researcher.py`) — `claude-haiku-4-5` with tool use: agentic loop calling 3 mock tools (`get_prior_period_data`, `get_industry_benchmark`, `get_fx_impact`)
- **Writer** (`agents/writer.py`) — `claude-sonnet-4-6` with extended thinking: generates structured CFO commentary (opening → per-variance paragraphs → outlook)
- **Critic** (`agents/critic.py`) — `claude-haiku-4-5`: scores output JSON on `factual_accuracy`, `executive_tone`, `completeness` (0–10 each); pipeline passes at ≥24/30

**Key files:**
- `orchestrator.py` — chains agents, returns `PipelineResult`
- `client.py` — Anthropic SDK init; switches between mock/live based on `ANTHROPIC_API_KEY`
- `data/sample_variances.py` — `VarianceLine` / `VarianceReport` data models + two sample datasets (ACME_Q3 manufacturing, RETAIL_Q2 retail)
- `api/main.py` — FastAPI endpoints: `POST /analyze`, `GET /health`
- `app.py` — Streamlit UI: dataset selection, pipeline run, tabbed results display

**Data models:**
- `VarianceLine`: `line_item`, `budget`, `actual`, `region`, computed `variance` and `variance_pct`
- `VarianceReport`: `period`, `company`, `industry`, `lines: List[VarianceLine]`
- `PipelineResult`: metadata + `analyst_output`, `researcher_output`, `commentary`, `eval_scores`, `passed: bool`
