# Claude Finance Close Agent

A multi-agent AI system that automates financial close commentary. Give it budget vs. actual variance data and it produces CFO-ready narrative analysis, scored for quality before delivery.

Built with the [Claude API](https://docs.anthropic.com/en/api/overview) and the Anthropic Python SDK.

## How it works

Four Claude agents run in sequence:

```
VarianceReport → Analyst → Researcher → Writer → Critic → PipelineResult
```

| Agent | Model | Role |
|-------|-------|------|
| **Analyst** | claude-haiku-4-5 | Identifies variances >2% or >$500K, categorizes as VOLUME / PRICE / MIX / FX / TIMING |
| **Researcher** | claude-haiku-4-5 (with tools) | Agentic loop — gathers prior period data, industry benchmarks, FX impact |
| **Writer** | claude-sonnet-4-6 (extended thinking) | Drafts structured CFO commentary: opening → per-variance paragraphs → outlook |
| **Critic** | claude-haiku-4-5 | Scores output on factual accuracy, executive tone, and completeness (pass = 24/30) |

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env
```

Without an API key the system runs in **mock mode**, using pre-recorded responses — all tests pass without hitting the API.

## Usage

**Streamlit UI**
```bash
streamlit run app.py
```
Select a sample dataset from the sidebar, click **Run Pipeline**, and review results across four tabs: Commentary, Eval Scores, Agent Outputs, and Raw JSON.

**FastAPI**
```bash
uvicorn api.main:app --reload
# POST /analyze  — body: VarianceReport JSON
# GET  /health
```

**CLI**
```bash
python orchestrator.py
```

## Tests

```bash
pytest evals/test_pipeline.py -v        # all tests
pytest evals/test_pipeline.py::TestWriter -v  # single class
```

Five test classes cover each agent individually and the full end-to-end pipeline: `TestAnalyst`, `TestResearcher`, `TestWriter`, `TestCritic`, `TestEndToEnd`.

## Sample datasets

Two datasets are included in `data/sample_variances.py`:

- **ACME_Q3** — manufacturing company with an APAC revenue miss (−8.1%), COGS overrun, and OpEx savings
- **RETAIL_Q2** — retail company with a North America revenue beat (+4.9%) and a significant marketing overspend (+27.5%)
