"""
Eval suite for the finance close pipeline.
Runs entirely in mock mode — no API key needed.
"""
import pytest
from data.sample_variances import ACME_Q3, RETAIL_Q2
from orchestrator import run_pipeline


@pytest.fixture(scope="module")
def acme_result():
    return run_pipeline(ACME_Q3)


@pytest.fixture(scope="module")
def retail_result():
    return run_pipeline(RETAIL_Q2)


# --- Analyst agent ---

class TestAnalyst:
    def test_analyst_output_is_non_empty(self, acme_result):
        assert len(acme_result.analyst_output) > 100

    def test_analyst_mentions_revenue(self, acme_result):
        assert "Revenue" in acme_result.analyst_output

    def test_analyst_mentions_cogs(self, acme_result):
        assert any(k in acme_result.analyst_output for k in ["COGS", "Cost of Goods"])

    def test_analyst_mentions_variance_categories(self, acme_result):
        categories = ["VOLUME", "PRICE", "MIX", "FX", "TIMING"]
        assert any(c in acme_result.analyst_output for c in categories)


# --- Researcher agent ---

class TestResearcher:
    def test_researcher_output_is_non_empty(self, acme_result):
        assert len(acme_result.researcher_output) > 100

    def test_researcher_provides_context(self, acme_result):
        context_keywords = ["prior", "benchmark", "industry", "FX", "peer"]
        assert any(k.lower() in acme_result.researcher_output.lower() for k in context_keywords)


# --- Writer agent ---

class TestWriter:
    def test_commentary_is_non_empty(self, acme_result):
        assert len(acme_result.commentary) > 200

    def test_commentary_contains_dollar_figures(self, acme_result):
        assert "$" in acme_result.commentary or "M " in acme_result.commentary

    def test_commentary_has_outlook(self, acme_result):
        outlook_keywords = ["outlook", "Q4", "quarter", "forward", "expect"]
        assert any(k.lower() in acme_result.commentary.lower() for k in outlook_keywords)

    def test_commentary_does_not_contradict_numbers(self, acme_result):
        # Revenue was a miss — commentary should not describe it as favorable
        rev_section = acme_result.commentary.lower()
        assert "revenue" in rev_section
        assert "favorable revenue" not in rev_section


# --- Critic/eval agent ---

class TestCritic:
    def test_eval_returns_all_dimensions(self, acme_result):
        scores = acme_result.eval_scores
        assert "factual_accuracy" in scores
        assert "executive_tone" in scores
        assert "completeness" in scores
        assert "overall" in scores

    def test_eval_scores_are_in_range(self, acme_result):
        scores = acme_result.eval_scores
        for dim in ["factual_accuracy", "executive_tone", "completeness"]:
            assert 0 <= scores[dim]["score"] <= 10

    def test_pipeline_passes(self, acme_result):
        assert acme_result.passed, (
            f"Pipeline failed with score {acme_result.eval_scores['overall']['total_score']}/30"
        )

    def test_pipeline_passes_on_second_dataset(self, retail_result):
        assert retail_result.passed


# --- End-to-end ---

class TestEndToEnd:
    def test_summary_is_formatted(self, acme_result):
        summary = acme_result.summary()
        assert "PASS" in summary or "FAIL" in summary
        assert acme_result.company in summary

    def test_both_reports_complete_without_error(self, acme_result, retail_result):
        assert acme_result.commentary
        assert retail_result.commentary
