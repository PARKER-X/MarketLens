import pandas as pd
from scipy.stats import chi2_contingency


class StatsEngine:
    """
    SaaS-grade statistical engine v2.

    Purpose:
    - Run group-aware hypothesis testing
    - Convert schema → business insights
    """

    def run_chi_square(self, df: pd.DataFrame, col1: str, col2: str):

        table = pd.crosstab(df[col1], df[col2])

        chi2, p, dof, expected = chi2_contingency(table)

        return {
            "test": "chi_square",
            "col1": col1,
            "col2": col2,
            "chi2": round(chi2, 4),
            "p_value": round(p, 6),
            "significant": p < 0.05,
            "insight": self._interpret(p, col1, col2)
        }

    # ----------------------------
    # AUTO HYPOTHESIS GENERATOR
    # ----------------------------
    def generate_hypotheses(self, schema):

        hypotheses = []

        categorical = schema.get("categorical_single", [])
        likert = schema.get("likert_single", [])
        matrix = schema.get("matrix_likert", [])

        # RULE 1: categorical vs likert
        for cat in categorical:
            for lk in likert:
                hypotheses.append((cat, lk))

        # RULE 2: categorical vs matrix groups
        for cat in categorical:
            for group in matrix:
                hypotheses.append((cat, group["name"]))

        return hypotheses

    # ----------------------------
    # INTERPRETATION LAYER
    # ----------------------------
    def _interpret(self, p, col1, col2):

        if p < 0.01:
            return f"Strong relationship between {col1} and {col2}"
        elif p < 0.05:
            return f"Moderate relationship between {col1} and {col2}"
        else:
            return f"No significant relationship between {col1} and {col2}"