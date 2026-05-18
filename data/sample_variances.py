from dataclasses import dataclass, field
from typing import List

@dataclass
class VarianceLine:
    line_item: str
    budget: float
    actual: float
    region: str

    @property
    def variance(self) -> float:
        return self.actual - self.budget

    @property
    def variance_pct(self) -> float:
        return (self.variance / self.budget) * 100


@dataclass
class VarianceReport:
    period: str
    company: str
    industry: str
    lines: List[VarianceLine] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "period": self.period,
            "company": self.company,
            "industry": self.industry,
            "variances": [
                {
                    "line_item": l.line_item,
                    "budget": l.budget,
                    "actual": l.actual,
                    "variance": l.variance,
                    "variance_pct": round(l.variance_pct, 1),
                    "region": l.region,
                }
                for l in self.lines
            ],
        }


# --- Sample datasets ---

ACME_Q3 = VarianceReport(
    period="Q3 2025",
    company="Acme Corp",
    industry="Manufacturing",
    lines=[
        VarianceLine("Revenue",           28_500_000, 26_200_000, "APAC"),
        VarianceLine("Cost of Goods Sold",21_000_000, 22_100_000, "Global"),
        VarianceLine("Operating Expenses",18_500_000, 18_100_000, "Global"),
    ],
)

RETAIL_Q2 = VarianceReport(
    period="Q2 2025",
    company="RetailCo",
    industry="Retail",
    lines=[
        VarianceLine("Revenue",           45_000_000, 47_200_000, "North America"),
        VarianceLine("Cost of Goods Sold",31_500_000, 30_800_000, "Global"),
        VarianceLine("Marketing Spend",    4_000_000,  5_100_000, "North America"),
        VarianceLine("Operating Expenses",  8_000_000, 7_900_000, "Global"),
    ],
)

SAMPLE_REPORTS = {
    "acme_q3": ACME_Q3,
    "retail_q2": RETAIL_Q2,
}
