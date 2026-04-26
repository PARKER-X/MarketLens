from src.insights.ranker import InsightRanker


def test_ranker():

    sample_insights = [
        {
            "variables": "gender vs build_muscle",
            "raw_stats": {
                "p_value": 0.18,
                "cramers_v": 0.12
            }
        },
        {
            "variables": "price vs purchase_intent",
            "raw_stats": {
                "p_value": 0.01,
                "cramers_v": 0.55
            }
        },
        {
            "variables": "age vs protein_usage",
            "raw_stats": {
                "p_value": 0.04,
                "cramers_v": 0.32
            }
        }
    ]

    ranker = InsightRanker()
    ranked = ranker.rank(sample_insights)

    print("\n=== RANKED INSIGHTS ===")
    for r in ranked:
        print(r["variables"], "-> score:", r["score"])

    assert ranked[0]["score"] >= ranked[-1]["score"]

    print("\n✅ Ranker test passed")


if __name__ == "__main__":
    test_ranker()