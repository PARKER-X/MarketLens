import pandas as pd
from src.stats.stat_engine_v2 import StatEngineV2
from src.schema.detector import SchemaDetector
from src.stats.hypothesis_engine import HypothesisEngine


def test_stat_engine_v2():

    # -------------------------
    # LOAD DATA
    # -------------------------
    df = pd.read_csv(r"tests\test_data\protein_survey_sample.csv")

    # -------------------------
    # SCHEMA
    # -------------------------
    schema = SchemaDetector().detect(df)

    # -------------------------
    # HYPOTHESES
    # -------------------------
    engine = HypothesisEngine()
    hypotheses = engine.generate(schema)

    print(f"\nGenerated hypotheses: {len(hypotheses)}")

    # -------------------------
    # RUN STATS ENGINE
    # -------------------------
    stat_engine = StatEngineV2()
    results = stat_engine.run(df, hypotheses)

    print("\n=== SAMPLE RESULTS ===")
    for r in results[:5]:
        print(r)

    # -------------------------
    # VALIDATION RULES
    # -------------------------

    assert len(results) > 0, "No statistical results generated"

    for r in results:

        # must have test type
        assert "test" in r

        # must have hypothesis attached
        assert "hypothesis" in r

        # must contain either result or error (never empty)
        assert (
            "chi2" in r or
            "correlation" in r or
            "error" in r
        )

        # significance must exist
        assert "significant" in r

    print("\n✅ Stat Engine v2 test passed")


if __name__ == "__main__":
    test_stat_engine_v2()