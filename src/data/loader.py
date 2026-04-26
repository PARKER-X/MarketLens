import pandas as pd
import os


class DataLoader:
    """
    SaaS-grade ingestion layer for Market Research Engine.

    Responsibilities:
    - Load CSV / Excel files
    - Normalize column names
    - Prevent downstream failures
    """

    def __init__(self):
        self.supported_formats = ["csv", "xlsx"]

    def load(self, file_path: str) -> pd.DataFrame:

        # 1. Validate file
        self._validate(file_path)

        # 2. Detect format
        file_type = self._get_file_type(file_path)

        # 3. Load file
        df = self._read_file(file_path, file_type)

        # 4. Normalize schema
        df = self._normalize_columns(df)

        return df

    def _validate(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

    def _get_file_type(self, file_path):
        return file_path.split(".")[-1].lower()

    def _read_file(self, file_path, file_type):

        if file_type == "csv":
            return pd.read_csv(file_path)

        if file_type == "xlsx":
            return pd.read_excel(file_path)

        raise ValueError(f"Unsupported format: {file_type}")

    def _normalize_columns(self, df):

        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace("-", "_")
        )

        return df