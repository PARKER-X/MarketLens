from src.data.loader import DataLoader
from src.data.cleaner import DataCleaner
from src.schema.detector import SchemaDetector


def test_schema_v2():

    loader = DataLoader()
    cleaner = DataCleaner()

    df = loader.load("tests/test_data/protein_survey_sample.csv")
    df = cleaner.clean(df)

    detector = SchemaDetector()
    schema = detector.detect(df)

    print("\n=== SCHEMA V2 OUTPUT ===")
    print(schema)

    assert "matrix_likert" in schema
    assert "matrix_frequency" in schema

    print("\n✅ Schema v2 test passed")


if __name__ == "__main__":
    test_schema_v2()