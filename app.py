import streamlit as st
import json
from data.sample_variances import SAMPLE_REPORTS
from orchestrator import run_pipeline
from client import USE_MOCK

st.set_page_config(page_title="Finance Close Agent", layout="wide")

st.title("Multi-Agent Finance Close Assistant")
st.caption(f"Powered by Claude — {'Mock mode' if USE_MOCK else 'Live mode'}")

# --- Sidebar: dataset selection ---
with st.sidebar:
    st.header("Configuration")
    dataset_key = st.selectbox("Select sample report", list(SAMPLE_REPORTS.keys()))
    report = SAMPLE_REPORTS[dataset_key]
    st.markdown(f"**Company:** {report.company}")
    st.markdown(f"**Period:** {report.period}")
    st.markdown(f"**Industry:** {report.industry}")
    st.divider()
    st.markdown("**Variance data:**")
    for line in report.lines:
        variance_pct = line.variance_pct
        color = "🔴" if variance_pct > 2 else "🟢" if variance_pct < -2 else "⚪"
        st.markdown(f"{color} **{line.line_item}**: {variance_pct:+.1f}%")

# --- Main: run pipeline ---
if st.button("Run Pipeline", type="primary"):
    with st.spinner("Running agents..."):
        result = run_pipeline(report)

    st.success(result.summary())

    tab1, tab2, tab3, tab4 = st.tabs(["Commentary", "Eval Scores", "Agent Outputs", "Raw JSON"])

    with tab1:
        st.subheader("CFO Commentary")
        st.markdown(result.commentary)

    with tab2:
        st.subheader("Eval Scores")
        cols = st.columns(3)
        for i, dim in enumerate(["factual_accuracy", "executive_tone", "completeness"]):
            s = result.eval_scores[dim]
            with cols[i]:
                st.metric(dim.replace("_", " ").title(), f"{s['score']}/10")
                st.caption(s["notes"])
        verdict = result.eval_scores["overall"]["verdict"]
        total = result.eval_scores["overall"]["total_score"]
        st.divider()
        if result.passed:
            st.success(f"Overall: {verdict} — {total}/30")
        else:
            st.error(f"Overall: {verdict} — {total}/30")

    with tab3:
        st.subheader("Analyst Agent Output")
        st.text(result.analyst_output)
        st.subheader("Researcher Agent Output")
        st.text(result.researcher_output)

    with tab4:
        st.json(json.loads(json.dumps({
            "period": result.period,
            "company": result.company,
            "commentary": result.commentary,
            "eval_scores": result.eval_scores,
        }, default=str)))
