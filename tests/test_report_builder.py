from src.reports.builder import ReportBuilder


def test_report_builder():

    sample_insights = [
        {
            "business_insight": "No significant relationship between gender and motivation",
            "stat_summary": "no statistically significant relationship",
            "recommendation": "No segmentation needed"
        },
        {
            "business_insight": "Weak association found in protein preference",
            "stat_summary": "statistically significant relationship",
            "recommendation": "Moderate segmentation possible"
        }
    ]

    builder = ReportBuilder()
    report = builder.build(sample_insights, {"title": "Protein Market Study"})

    print("\n=== EXECUTIVE SUMMARY ===")
    print(report["executive_summary"])

    print("\n=== KEY INSIGHTS ===")
    for k in report["key_insights"]:
        print(k)

    print("\n=== RECOMMENDATIONS ===")
    for r in report["recommendations"]:
        print(r)

    assert "executive_summary" in report
    assert len(report["key_insights"]) > 0
    assert len(report["recommendations"]) > 0

    print("\n✅ Report Builder test passed")


if __name__ == "__main__":
    test_report_builder()