import pandas as pd
import numpy as np
from scipy import stats


class TTestEngine:
    """
    Independent t-test for comparing 2 groups
    """

    def run(self, df: pd.DataFrame, col1: str, col2: str):

        if col1 not in df.columns or col2 not in df.columns:
            return {"error": "columns not found"}

        data = df[[col1, col2]].dropna()

        # -------------------------
        # GROUP CHECK
        # -------------------------
        groups = data[col1].unique()

        if len(groups) != 2:
            return {
                "error": f"T-test requires exactly 2 groups, found {len(groups)}"
            }

        g1 = data[data[col1] == groups[0]][col2]
        g2 = data[data[col1] == groups[1]][col2]

        # convert to numeric (Likert support)
        g1 = pd.to_numeric(g1, errors="coerce").dropna()
        g2 = pd.to_numeric(g2, errors="coerce").dropna()

        if len(g1) < 3 or len(g2) < 3:
            return {"error": "insufficient data"}

        # -------------------------
        # T-TEST
        # -------------------------
        t_stat, p_value = stats.ttest_ind(g1, g2, equal_var=False)

        # effect size (Cohen's d)
        mean1, mean2 = np.mean(g1), np.mean(g2)
        std_pooled = np.sqrt((np.var(g1) + np.var(g2)) / 2)

        cohens_d = (mean1 - mean2) / std_pooled if std_pooled != 0 else 0

        # -------------------------
        # RESULT
        # -------------------------
        return {
            "test": "t_test",
            "group_col": col1,
            "value_col": col2,

            "group1": str(groups[0]),
            "group2": str(groups[1]),

            "mean1": float(mean1),
            "mean2": float(mean2),

            "t_stat": float(t_stat),
            "p_value": float(p_value),

            "cohens_d": float(cohens_d),

            "significant": p_value < 0.05,

            "interpretation": self._interpret(p_value, cohens_d)
        }

    # -------------------------
    # BUSINESS INTERPRETATION
    # -------------------------
    def _interpret(self, p, d):

        if p < 0.05:
            sig = "significant difference"
        else:
            sig = "no significant difference"

        if abs(d) < 0.2:
            effect = "negligible effect"
        elif abs(d) < 0.5:
            effect = "small effect"
        elif abs(d) < 0.8:
            effect = "medium effect"
        else:
            effect = "large effect"

        return f"{sig} with {effect}"