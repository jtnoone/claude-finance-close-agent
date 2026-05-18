MOCK_ANALYST = """
VARIANCE ANALYSIS — Q3 2025

Significant variances identified (threshold: >2% or >$500K):

1. Revenue | APAC Region
   Budget: $28,500,000 | Actual: $26,200,000 | Variance: -$2,300,000 (-8.1%)
   Category: VOLUME + FX
   Note: Miss concentrated in APAC; FX headwind estimated at ~4% of variance

2. Cost of Goods Sold | Global
   Budget: $21,000,000 | Actual: $22,100,000 | Variance: +$1,100,000 (+5.2%)
   Category: PRICE
   Note: Raw material cost inflation above plan; warrants procurement review

3. Operating Expenses | Global
   Budget: $18,500,000 | Actual: $18,100,000 | Variance: -$400,000 (-2.2%)
   Category: TIMING
   Note: Favorable — headcount timing delay pushed ~$400K into Q4

NET VARIANCE: -$3,000,000 vs budget
"""

MOCK_RESEARCHER = """
CONTEXTUAL RESEARCH — Q3 2025

Prior Period Comparison:
- Q2 2025 revenue variance vs budget: -3.1% (Q3 worse at -8.1%)
- Q2 2025 COGS variance vs budget: +2.8% (Q3 worse at +5.2%)
- Trend: deteriorating on both revenue and cost lines

Industry Benchmarks (Manufacturing sector):
- Peer group avg COGS inflation YTD: +3.1% (Acme tracking at +5.2% — above peers)
- Peer group avg revenue growth: +2.4% YoY (Acme APAC contracting)

FX Context:
- USD/AUD rate shift Q3: AUD weakened 4.2% vs USD
- Estimated APAC revenue FX impact: ~-$950,000 of the -$2,300,000 miss
- Remaining volume miss (ex-FX): ~-$1,350,000

Procurement Note:
- Acme's top 3 raw material suppliers raised contract rates avg +6.1% in Q3
- Industry average supplier rate increase: +3.4%
- Acme paying 2.7pp above industry — renegotiation opportunity identified
"""

MOCK_WRITER = """
Q3 2025 FINANCIAL CLOSE COMMENTARY

Net results came in $3.0M below budget for the quarter, reflecting persistent
headwinds in APAC revenue and above-market cost pressure, partially offset by
favorable operating expense timing.

Revenue — APAC
The $2.3M revenue shortfall (8.1% below plan) was the primary driver of the
miss. Currency movements accounted for approximately $950K of the variance,
with the Australian dollar weakening 4.2% against the USD during the period.
The remaining $1.35M reflects volume softness in the region, which has now
underperformed plan for two consecutive quarters. A targeted review of APAC
pipeline and go-to-market strategy is recommended ahead of Q4 planning.

Cost of Goods Sold
COGS overran budget by $1.1M (5.2%), driven entirely by raw material price
inflation. Notably, Acme's supplier rate increases of 6.1% outpaced the
industry average of 3.4% by 2.7 percentage points, suggesting a procurement
renegotiation opportunity. Management should prioritize supplier contract
reviews in Q4.

Operating Expenses
OpEx delivered a $400K favorable variance against budget, attributable to
headcount timing as several planned Q3 hires have been deferred to Q4. This
favorable timing is expected to reverse in the coming quarter and should not
be treated as a structural improvement.

Outlook
With APAC volume trends worsening and cost inflation above peer benchmarks,
Q4 will require active mitigation on both fronts. FX tailwinds are possible
if the AUD recovers, but volume recovery remains the critical path to
full-year budget achievement.
"""

MOCK_CRITIC = {
    "factual_accuracy": {"score": 9, "max": 10, "notes": "All three major variances addressed with correct figures. FX split on APAC revenue is well-supported by researcher context."},
    "executive_tone":   {"score": 8, "max": 10, "notes": "Largely appropriate. 'Renegotiation opportunity' is slightly informal — consider 'strategic sourcing review' in final version."},
    "completeness":     {"score": 9, "max": 10, "notes": "Revenue, COGS, and OpEx all covered. Outlook section adds forward context. Could briefly acknowledge what IS tracking to plan."},
    "overall":          {"verdict": "PASS", "total_score": 26, "max_score": 30},
}
