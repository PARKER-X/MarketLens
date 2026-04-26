import pandas as pd
import re
from collections import defaultdict


class SchemaDetector:
    """
    SaaS-grade schema intelligence engine v2.

    Purpose:
    - Detect survey question structure
    - Group matrix questions
    - Classify variables for statistical engine
    """

    def detect(self, df: pd.DataFrame):

        schema = {
            "categorical_single": [],
            "likert_single": [],
            "matrix_frequency": [],
            "matrix_likert": []
        }

        columns = df.columns.tolist()

        # STEP 1: single variables
        schema["categorical_single"] = self._detect_categorical(columns)
        schema["likert_single"] = self._detect_likert(columns)

        # STEP 2: matrix detection (core improvement)
        matrix_groups = self._detect_matrix_groups(columns)

        # STEP 3: classify matrix types
        for group_name, cols in matrix_groups.items():

            if self._is_frequency_matrix(cols):
                schema["matrix_frequency"].append({
                    "name": group_name,
                    "columns": cols
                })

            else:
                schema["matrix_likert"].append({
                    "name": group_name,
                    "columns": cols
                })

        return schema

    # -------------------------
    # categorical detection
    # -------------------------
    def _detect_categorical(self, columns):

        keywords = ["gender", "age", "city", "income", "education"]

        return [
            col for col in columns
            if any(k in col for k in keywords)
        ]

    # -------------------------
    # likert detection
    # -------------------------
    def _detect_likert(self, columns):

        keywords = ["activity", "intake", "likelihood"]

        return [
            col for col in columns
            if any(k in col for k in keywords)
        ]

    # -------------------------
    # MATRIX GROUPING (IMPORTANT)
    # -------------------------
    def _detect_matrix_groups(self, columns):

        groups = defaultdict(list)

        for col in columns:

            # split by underscore pattern
            parts = col.split("_")

            if len(parts) > 1:
                key = "_".join(parts[:-1])
                groups[key].append(col)

        # keep only real matrix groups
        return {
            k: v for k, v in groups.items()
            if len(v) >= 2
        }

    # -------------------------
    # frequency matrix detection
    # -------------------------
    def _is_frequency_matrix(self, cols):

        frequency_keywords = ["times", "week", "daily", "frequency"]

        return any(
            any(k in col for k in frequency_keywords)
            for col in cols
        )