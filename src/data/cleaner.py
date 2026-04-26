import pandas as pd
import numpy as np


class DataCleaner:
    """
    SaaS-grade data cleaning layer for survey engine.

    Purpose:
    - Fix messy survey inputs
    - Standardize missing values
    - Normalize text
    - Ensure statistical engine reliability
    """

    def clean(self, df: pd.DataFrame):

        df = df.copy()

        # STEP 1: Standardize column names (double safety)
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace("-", "_")
        )

        # STEP 2: Remove duplicate rows
        df = df.drop_duplicates()

        # STEP 3: Normalize missing values
        df = self._handle_missing(df)

        # STEP 4: Clean string columns
        df = self._clean_strings(df)

        # STEP 5: Convert numeric-like columns
        df = self._convert_numeric(df)

        return df

    # -------------------------
    # Missing values handling
    # -------------------------
    def _handle_missing(self, df):

        # replace common survey missing patterns
        df = df.replace(["", " ", "NA", "N/A", "null", "None"], np.nan)

        # strategy:
        # categorical → mode
        # numeric → median

        for col in df.columns:

            if df[col].dtype == "object":
                df[col] = df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else "unknown")
            else:
                df[col] = df[col].fillna(df[col].median())

        return df

    # -------------------------
    # String normalization
    # -------------------------
    def _clean_strings(self, df):

        obj_cols = df.select_dtypes(include="object").columns

        for col in obj_cols:
            df[col] = df[col].str.strip().str.lower()

        return df

    # -------------------------
    # Numeric conversion
    # -------------------------
    def _convert_numeric(self, df):

        for col in df.columns:

            if df[col].dtype == "object":

                # try converting Likert-like numbers
                try:
                    df[col] = pd.to_numeric(df[col])
                except:
                    pass

        return df