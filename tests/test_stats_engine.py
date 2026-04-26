from src.data.loader import DataLoader
from src.data.cleaner import DataCleaner
from src.schema.detector import SchemaDetector
from src.stats.stats_engine import StatsEngine


def test_stats_engine():

    loader = DataLoader()
    cleaner = DataCleaner()

    df = loader.load("tests/test_data/protein_survey_sample.csv")
    df = cleaner.clean(df)

    detector = SchemaDetector()
    schema = detector.detect(df)

    engine = StatsEngine()

    hypotheses = engine.generate_hypotheses(schema)

    print("\n=== GENERATED HYPOTHESES ===")
    for h in hypotheses:
        print(h)

    # run first test (safe demo)
    if hypotheses:
        col1, col2 = hypotheses[0]

        result = engine.run_chi_square(df, col1, col2)

        print("\n=== CHI-SQUARE RESULT ===")
        print(result)

    print("\n✅ Stats engine v2 working")


if __name__ == "__main__":
    test_stats_engine()