from src.insights.generator import InsightGenerator


def test_insight_generator():

    sample_stats = [
        {
            "test": "chi_square",
            "col1": "gender",
            "col2": "build_muscle",
            "p_value": 0.18,
            "cramers_v": 0.12
        }
    ]

    engine = InsightGenerator()
    insights = engine.generate(sample_stats)

    print("\n=== INSIGHTS ===")
    for i in insights:
        print(i)

    assert len(insights) > 0
    assert "business_insight" in insights[0]
    assert "recommendation" in insights[0]

    print("\n✅ Insight Engine test passed")


if __name__ == "__main__":
    test_insight_generator()