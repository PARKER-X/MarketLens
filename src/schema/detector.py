import pandas as pd


class SchemaDetector:
    """
    Product-level schema intelligence engine.

    Purpose:
    - Understand survey structure (not just columns)
    - Group related fields into question blocks
    """

    def detect(self, df: pd.DataFrame):
        schema = {
            "categorical_single": [],
            "likert_single": [],
            "matrix_frequency": [],
            "matrix_likert": []
        }

        columns = df.columns.tolist()

        # STEP 1: detect categorical single-choice
        schema["categorical_single"] = self._detect_categorical(columns)

        # STEP 2: detect likert single questions
        schema["likert_single"] = self._detect_likert(columns)

        # STEP 3: detect matrix groups
        schema["matrix_frequency"] = self._detect_matrix(columns, "frequency")
        schema["matrix_likert"] = self._detect_matrix(columns, "likert")

        return schema

    # ----------------------------
    # 1. CATEGORICAL DETECTION
    # ----------------------------
    def _detect_categorical(self, columns):
        keywords = ["gender", "age", "city", "income", "education"]

        return [
            col for col in columns
            if any(k in col.lower() for k in keywords)
        ]

    # ----------------------------
    # 2. LIKERT DETECTION
    # ----------------------------
    def _detect_likert(self, columns):
        keywords = ["activity", "intake", "likelihood"]

        return [
            col for col in columns
            if any(k in col.lower() for k in keywords)
        ]

    # ----------------------------
    # 3. MATRIX DETECTION
    # ----------------------------
    def _detect_matrix(self, columns, matrix_type):
        groups = {}

        for col in columns:
            parts = col.split("_")

            # detect prefix pattern like protein_sources_dairy
            if len(parts) >= 2:
                key = "_".join(parts[:-1])

                if key not in groups:
                    groups[key] = []

                groups[key].append(col)

        # return only meaningful groups
        return [
            group for group in groups.values()
            if len(group) > 2
        ]