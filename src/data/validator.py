import pandas as pd


class DataValidator:
    """
    SaaS-grade survey validator (v2).

    Now understands:
    - Likert text scales
    - matrix survey blocks
    - categorical consistency
    """

    # -------------------------
    # LIKERT SCALE MAP (survey-aware)
    # -------------------------
    LIKERT_MAP = {
        # likelihood
        "very unlikely": 1,
        "unlikely": 2,
        "not sure": 3,
        "neutral": 3,
        "likely": 4,
        "very likely": 5,

        # importance
        "not important": 1,
        "slightly important": 2,
        "somewhat important": 2,
        "important": 4,
        "very important": 4,
        "extremely important": 5,

        # frequency
        "never": 1,
        "rarely": 2,
        "1 time/week": 2,
        "2-3 times a week": 3,
        "4-5 times a week": 4,
        "daily": 5
    }

    def validate(self, df: pd.DataFrame, schema: dict):

        report = {
            "likert_issues": [],
            "categorical_issues": [],
            "matrix_issues": [],
            "data_warnings": [],
            "quality_score": 100
        }

        report["likert_issues"] = self._validate_likert(df, schema)
        report["categorical_issues"] = self._validate_categorical(df, schema)
        report["matrix_issues"] = self._validate_matrix(df, schema)
        report["data_warnings"] = self._validate_raw_anomalies(df)

        # compute score
        total_issues = (
            len(report["likert_issues"]) +
            len(report["categorical_issues"]) +
            len(report["matrix_issues"]) +
            len(report["data_warnings"])
        )

        report["quality_score"] = max(0, 100 - total_issues * 8)

        return report

    # -------------------------
    # LIKERT VALIDATION (FIXED)
    # -------------------------
    def _validate_likert(self, df, schema):

        issues = []
        likert_cols = schema.get("likert_single", [])

        for col in likert_cols:

            if col not in df.columns:
                continue

            invalid_count = 0

            for val in df[col].dropna():

                v = str(val).strip().lower()

                # numeric check
                if v.isdigit():
                    if int(v) < 1 or int(v) > 5:
                        invalid_count += 1

                # text check
                elif v not in self.LIKERT_MAP:
                    invalid_count += 1

            if invalid_count > 0:
                issues.append({
                    "column": col,
                    "issue": "Invalid Likert responses detected",
                    "invalid_count": invalid_count
                })

        return issues

    # -------------------------
    # CATEGORICAL VALIDATION
    # -------------------------
    def _validate_categorical(self, df, schema):

        issues = []
        cat_cols = schema.get("categorical_single", [])

        for col in cat_cols:

            if col not in df.columns:
                continue

            unique_vals = df[col].dropna().unique()

            # detect empty or broken column
            if len(unique_vals) == 0:
                issues.append({
                    "column": col,
                    "issue": "Empty categorical column"
                })

            # detect too many unique values (noise indicator)
            elif len(unique_vals) > 50:
                issues.append({
                    "column": col,
                    "issue": "High cardinality categorical field (possible noise)"
                })

        return issues

    # -------------------------
    # MATRIX VALIDATION (IMPORTANT FIX)
    # -------------------------
    def _validate_matrix(self, df, schema):

        issues = []

        matrix_groups = (
            schema.get("matrix_likert", []) +
            schema.get("matrix_frequency", [])
        )

        for group in matrix_groups:

            cols = group.get("columns", [])

            if not cols:
                issues.append({
                    "group": group.get("name"),
                    "issue": "Missing matrix columns"
                })
                continue

            # check missing columns in dataframe
            missing = [c for c in cols if c not in df.columns]

            if missing:
                issues.append({
                    "group": group.get("name"),
                    "issue": "Missing columns in dataset",
                    "missing": missing
                })

        return issues

    # -------------------------
    # RAW DATA ANOMALY CHECK
    # -------------------------
    def _validate_raw_anomalies(self, df):

        warnings = []

        # detect empty columns (your dataset has them at end)
        empty_cols = [col for col in df.columns if df[col].isna().all()]

        for col in empty_cols:
            warnings.append({
                "column": col,
                "issue": "Completely empty column detected"
            })

        return warnings