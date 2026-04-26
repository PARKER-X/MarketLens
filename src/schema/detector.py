import pandas as pd
import re
from collections import defaultdict


class SchemaDetector:
    """
    SaaS-grade Survey Schema Detector v3.

    Converts flat CSV → structured survey blocks
    """

    def detect(self, df: pd.DataFrame):

        schema = {
            "categorical_single": [],
            "likert_single": [],
            "matrix_likert": [],
            "matrix_frequency": []
        }

        columns = df.columns.tolist()

        # STEP 1: detect categorical (basic identity fields)
        schema["categorical_single"] = self._detect_categorical(columns)

        # STEP 2: detect Likert single columns (by values, not name)
        schema["likert_single"] = self._detect_likert_by_values(df)

        # STEP 3: detect matrix groups (core improvement)
        matrix_groups = self._detect_matrix_groups(columns)

        for name, cols in matrix_groups.items():

            if self._is_frequency_group(df, cols):
                schema["matrix_frequency"].append({
                    "name": name,
                    "columns": cols
                })
            else:
                schema["matrix_likert"].append({
                    "name": name,
                    "columns": cols
                })

        return schema

    # -------------------------
    # CATEGORICAL DETECTION
    # -------------------------
    def _detect_categorical(self, columns):

        keywords = [
            "name", "gender", "age", "city",
            "income", "qualification", "education",
            "reside", "location"
        ]

        return [col for col in columns if any(k in col.lower() for k in keywords)]

    # -------------------------
    # LIKERT DETECTION (VALUE-BASED)
    # -------------------------
    def _detect_likert_by_values(self, df):

        likert_cols = []

        for col in df.columns:

            sample = df[col].dropna().astype(str).str.lower()

            if len(sample) == 0:
                continue

            likert_hits = 0

            for v in sample:

                if v in [
                    "very likely", "likely", "neutral", "unlikely", "very unlikely",
                    "very important", "important", "neutral", "not important",
                    "extremely important"
                ]:
                    likert_hits += 1

            if likert_hits / len(sample) > 0.6:
                likert_cols.append(col)

        return likert_cols

    # -------------------------
    # MATRIX GROUP DETECTION
    # -------------------------
    def _detect_matrix_groups(self, columns):

        groups = defaultdict(list)

        for col in columns:

            # extract question stem before last bracket or separator
            base = re.sub(r"\[.*\]", "", col).strip()

            base = base.split("?")[0].strip()

            groups[base].append(col)

        # filter only real groups (>=2 columns)
        return {k: v for k, v in groups.items() if len(v) >= 2}

    # -------------------------
    # FREQUENCY GROUP CHECK
    # -------------------------
    def _is_frequency_group(self, df, cols):

        freq_keywords = [
            "times/week", "daily", "never", "weekly", "frequency"
        ]

        for col in cols:

            sample = df[col].dropna().astype(str).str.lower()

            if any(any(k in v for k in freq_keywords) for v in sample):
                return True

        return False