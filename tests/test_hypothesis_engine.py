
# df = pd.read_csv(r"tests\test_data\protein_survey_sample.csv")
import pandas as pd
from src.schema.detector import SchemaDetector
from src.stats.hypothesis_engine import HypothesisEngine


def test_hypothesis_engine():

    df = pd.read_csv(r"tests\test_data\protein_survey_sample.csv")

    schema = SchemaDetector().detect(df)

    engine = HypothesisEngine()
    hypotheses = engine.generate(schema)

    print("\n=== SAMPLE HYPOTHESES ===")

    for h in hypotheses[:10]:
        print(h)

    # -------------------------
    # VALIDATION (PROPER VERSION)
    # -------------------------

    def same(a, b):
        return a.strip().lower() == b.strip().lower()

    for h in hypotheses:

        # must have structure
        assert "col1" in h
        assert "col2" in h
        assert "type" in h

        # no self comparison
        assert not same(h["col1"], h["col2"]), f"Self comparison: {h}"

        # valid test types
        assert h["type"] in ["chi_square", "correlation"]

    print("\n✅ Hypothesis Engine test passed")


if __name__ == "__main__":
    test_hypothesis_engine()