"""Term cover need estimator. Illustrative only; not insurance advice."""
from dataclasses import dataclass

@dataclass
class Family:
    annual_income: float
    years_of_support: int
    outstanding_loans: float
    future_goals: float
    liquid_assets: float
    existing_cover: float
    monthly_expenses: float
    def validate(self):
        if min(self.annual_income, self.monthly_expenses) <= 0:
            raise ValueError("income and expenses must be positive")
        if not 1 <= self.years_of_support <= 50: raise ValueError("support years unrealistic")

def income_replacement(family, discount_rate=7.0, income_growth=5.0):
    annual_need = family.monthly_expenses * 12; pv = 0.0
    for year in range(1, family.years_of_support + 1):
        need = annual_need * (1 + income_growth / 100) ** (year - 1)
        pv += need / (1 + discount_rate / 100) ** year
    return pv

def estimate(family):
    family.validate(); support = income_replacement(family)
    needs_based = support + family.outstanding_loans + family.future_goals
    gap = max(0.0, needs_based - family.liquid_assets - family.existing_cover)
    rule_of_thumb = family.annual_income * 15
    recommended = max(gap, min(rule_of_thumb, needs_based)) if gap else 0.0
    return {"support_pv": support, "needs_based": needs_based, "gap": gap,
            "rule_15x": rule_of_thumb, "recommended_additional": recommended,
            "multiple": (family.existing_cover + recommended) / family.annual_income}

def premium_rough(age, cover_lakh, smoker=False):
    base = 55 + max(0, age - 25) * 7
    if smoker: base *= 1.8
    return base * cover_lakh

def inr(x): return f"Rs {x:,.0f}"

def advice(family, result):
    tips = []
    if result["gap"] == 0: tips.append("Existing cover plus assets already meet this estimate.")
    else: tips.append(f"Consider additional cover near {inr(result['recommended_additional'])}.")
    tips.append("Prefer pure term cover to age 65-75; avoid mixing insurance with investment.")
    tips.append("Disclose health, smoking and income honestly to protect the claim.")
    tips.append("Review cover after a home loan, child, or big income change.")
    return tips

def demo():
    family = Family(1_200_000, 20, 2_500_000, 3_000_000, 800_000, 5_000_000, 60_000)
    result = estimate(family)
    print("=== Term Insurance Cover Estimator ===")
    print(f"Support need (PV): {inr(result['support_pv'])}")
    print(f"Needs-based total: {inr(result['needs_based'])} | 15x income: {inr(result['rule_15x'])}")
    print(f"Gap after assets/existing cover: {inr(result['gap'])}")
    print(f"Suggested additional cover: {inr(result['recommended_additional'])} "
          f"({result['multiple']:.1f}x income in total)")
    print(f"Rough premium at age 32: {inr(premium_rough(32, result['recommended_additional']/100000))}/year")
    for tip in advice(family, result): print("-", tip)

if __name__ == "__main__":
    demo()


# ---------------------------------------------------------------------------
# Practical checklist and reporting helpers
# ---------------------------------------------------------------------------
CHECKLIST = [
    "Buy before health issues raise premiums",
    "Check claim settlement and solvency ratios",
    "Nominate correctly and inform family",
    "Avoid riders you do not understand",
    "Recompute cover after major life events",
]

def print_checklist():
    """Print the practical checklist for this tool."""
    print("\nPractical checklist:")
    for index, item in enumerate(CHECKLIST, start=1):
        print(f"  {index}. {item}")

def checklist_progress(done_indexes):
    """Return completion percentage for checklist items marked done."""
    if not CHECKLIST:
        return 100.0
    done = {i for i in done_indexes if 1 <= i <= len(CHECKLIST)}
    return len(done) / len(CHECKLIST) * 100

def validate_positive(label, value):
    """Shared validation helper for future extensions of this tool."""
    if value is None or value <= 0:
        raise ValueError(f"{label} must be positive")
    return value

if __name__ == "__main__":
    print_checklist()
    print(f"Checklist progress (first 2 done): {checklist_progress([1, 2]):.0f}%")
