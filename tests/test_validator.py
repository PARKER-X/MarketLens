from src.data.loader import DataLoader
from src.data.cleaner import DataCleaner
from src.schema.detector import SchemaDetector
from src.data.validator import DataValidator


def test_validator():

    loader = DataLoader()
    cleaner = DataCleaner()
    detector = SchemaDetector()
    validator = DataValidator()

    df = loader.load("tests/test_data/protein_survey_sample.csv")
    df = cleaner.clean(df)

    schema = detector.detect(df)

    report = validator.validate(df, schema)

    print("\n=== DATA QUALITY REPORT ===")
    print(report)

    assert "quality_score" in report

    print("\n✅ Validator test passed")


if __name__ == "__main__":
    test_validator()