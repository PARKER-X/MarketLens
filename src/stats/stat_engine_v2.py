import pandas as pd
import scipy.stats as stats
import numpy as np


class StatEngineV2:
    """
    Executes hypotheses into statistical results
    with proper column mapping (CRITICAL FIX)
    """

    # -------------------------
    # NORMALIZE COLUMN NAME
    # -------------------------
    def normalize(self, col: str):
        return col.strip().lower()

    # -------------------------
    # MAIN RUN FUNCTION
    # -------------------------
    def run(self, df: pd.DataFrame, hypotheses: list):

        results = []

        # 🔑 COLUMN MAP (FIX FOR YOUR BUG)
        df_columns = {
            self.normalize(c): c for c in df.columns
        }

        for h in hypotheses:

            col1 = h["col1"]
            col2 = h["col2"]

            col1_n = self.normalize(col1)
            col2_n = self.normalize(col2)

            # skip if not in dataset
            if col1_n not in df_columns or col2_n not in df_columns:
                continue

            real_col1 = df_columns[col1_n]
            real_col2 = df_columns[col2_n]

            data = df[[real_col1, real_col2]].dropna()

            if len(data) < 5:
                continue

            if h["type"] == "chi_square":
                results.append(
                    self._chi_square(data, real_col1, real_col2, h)
                )

            elif h["type"] == "correlation":
                results.append(
                    self._correlation(data, real_col1, real_col2, h)
                )

        return results

    # -------------------------
    # CHI-SQUARE TEST
    # -------------------------
    def _chi_square(self, data, col1, col2, h):

        try:
            table = pd.crosstab(data[col1], data[col2])

            chi2, p, dof, expected = stats.chi2_contingency(table)

            # effect size (Cramér’s V)
            n = table.to_numpy().sum()
            min_dim = min(table.shape) - 1

            cramers_v = np.sqrt(chi2 / (n * min_dim)) if min_dim > 0 else 0

            return {
                "test": "chi_square",
                "col1": col1,
                "col2": col2,
                "chi2": float(chi2),
                "p_value": float(p),
                "df": int(dof),
                "cramers_v": float(cramers_v),
                "significant": p < 0.05,
                "hypothesis": h
            }

        except Exception as e:

            return {
                "test": "chi_square",
                "col1": col1,
                "col2": col2,
                "error": str(e),
                "significant": False,
                "hypothesis": h
            }

    # -------------------------
    # CORRELATION TEST
    # -------------------------
    def _correlation(self, data, col1, col2, h):

        try:

            x = pd.to_numeric(data[col1], errors="coerce")
            y = pd.to_numeric(data[col2], errors="coerce")

            mask = ~(x.isna() | y.isna())

            if mask.sum() < 5:
                return {
                    "test": "correlation",
                    "error": "insufficient numeric data",
                    "significant": False,
                    "hypothesis": h
                }

            corr, p = stats.pearsonr(x[mask], y[mask])

            return {
                "test": "correlation",
                "col1": col1,
                "col2": col2,
                "correlation": float(corr),
                "p_value": float(p),
                "significant": p < 0.05,
                "hypothesis": h
            }

        except Exception as e:

            return {
                "test": "correlation",
                "error": str(e),
                "significant": False,
                "hypothesis": h
            }