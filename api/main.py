from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from data.sample_variances import VarianceLine, VarianceReport
from orchestrator import run_pipeline, PipelineResult

app = FastAPI(title="Finance Close Agent", version="1.0.0")


class VarianceLineIn(BaseModel):
    line_item: str
    budget: float
    actual: float
    region: str


class AnalyzeRequest(BaseModel):
    period: str
    company: str
    industry: str
    variances: List[VarianceLineIn]


class AnalyzeResponse(BaseModel):
    period: str
    company: str
    commentary: str
    eval_scores: dict
    passed: bool
    summary: str


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest):
    try:
        report = VarianceReport(
            period=request.period,
            company=request.company,
            industry=request.industry,
            lines=[
                VarianceLine(v.line_item, v.budget, v.actual, v.region)
                for v in request.variances
            ],
        )
        result: PipelineResult = run_pipeline(report)
        return AnalyzeResponse(
            period=result.period,
            company=result.company,
            commentary=result.commentary,
            eval_scores=result.eval_scores,
            passed=result.passed,
            summary=result.summary(),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
def health():
    from client import USE_MOCK
    return {"status": "ok", "mode": "mock" if USE_MOCK else "live"}
