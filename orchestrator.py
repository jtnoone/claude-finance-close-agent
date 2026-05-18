from dataclasses import dataclass
from data.sample_variances import VarianceReport
from agents.analyst import run_analyst
from agents.researcher import run_researcher
from agents.writer import run_writer
from agents.critic import run_critic
from client import USE_MOCK


@dataclass
class PipelineResult:
    period: str
    company: str
    analyst_output: str
    researcher_output: str
    commentary: str
    eval_scores: dict
    passed: bool

    def summary(self) -> str:
        scores = self.eval_scores
        total = scores["overall"]["total_score"]
        verdict = scores["overall"]["verdict"]
        return (
            f"[{verdict}] {self.company} {self.period} — "
            f"Score: {total}/30 | "
            f"Accuracy: {scores['factual_accuracy']['score']}/10 | "
            f"Tone: {scores['executive_tone']['score']}/10 | "
            f"Completeness: {scores['completeness']['score']}/10"
        )


def run_pipeline(report: VarianceReport) -> PipelineResult:
    mode = "MOCK" if USE_MOCK else "LIVE"
    print(f"\n[{mode}] Running pipeline for {report.company} — {report.period}")

    variance_data = report.to_dict()

    print("  → Analyst agent...")
    analyst_output = run_analyst(variance_data)

    print("  → Researcher agent...")
    researcher_output = run_researcher(analyst_output, variance_data)

    print("  → Writer agent...")
    commentary = run_writer(analyst_output, researcher_output)

    print("  → Critic agent...")
    eval_scores = run_critic(commentary, analyst_output)

    return PipelineResult(
        period=report.period,
        company=report.company,
        analyst_output=analyst_output,
        researcher_output=researcher_output,
        commentary=commentary,
        eval_scores=eval_scores,
        passed=eval_scores["overall"]["verdict"] == "PASS",
    )


if __name__ == "__main__":
    from data.sample_variances import ACME_Q3
    result = run_pipeline(ACME_Q3)
    print("\n" + "="*60)
    print(result.summary())
    print("\nCOMMENTARY:")
    print(result.commentary)
    print("\nEVAL DETAILS:")
    for dim in ["factual_accuracy", "executive_tone", "completeness"]:
        s = result.eval_scores[dim]
        print(f"  {dim}: {s['score']}/10 — {s['notes']}")
