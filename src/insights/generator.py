import numpy as np


class InsightGenerator:
    """
    Converts statistical outputs → business insights
    SaaS layer above stat engine
    """

    def generate(self, stat_results: list):

        insights = []

        for r in stat_results:

            if r.get("test") == "chi_square":
                insights.append(self._chi_square_insight(r))

            elif r.get("test") == "correlation":
                insights.append(self._correlation_insight(r))

        return insights

    # -------------------------
    # CHI-SQUARE INSIGHT ENGINE
    # -------------------------
    def _chi_square_insight(self, r):

        col1 = r["col1"]
        col2 = r["col2"]
        p = r["p_value"]
        v = r.get("cramers_v", 0)

        # -------------------------
        # SIGNIFICANCE LOGIC
        # -------------------------
        if p < 0.05:
            significance = "statistically significant relationship"
            action = "This suggests meaningful segmentation opportunity."
        else:
            significance = "no statistically significant relationship"
            action = "This suggests uniform behavior across groups."

        # -------------------------
        # EFFECT SIZE LOGIC
        # -------------------------
        if v < 0.1:
            strength = "very weak association"
        elif v < 0.3:
            strength = "weak association"
        elif v < 0.5:
            strength = "moderate association"
        else:
            strength = "strong association"

        return {
            "type": "insight",
            "method": "chi_square",
            "variables": f"{col1} vs {col2}",

            "stat_summary": significance,
            "effect_strength": strength,

            "business_insight": self._build_business_sentence(
                col1, col2, significance, strength
            ),

            "recommendation": self._recommendation(p, v),

            "raw_stats": r
        }

    # -------------------------
    # CORRELATION INSIGHT ENGINE
    # -------------------------
    def _correlation_insight(self, r):

        corr = r.get("correlation", 0)
        p = r["p_value"]

        if p < 0.05:
            significance = "statistically significant correlation"
        else:
            significance = "no statistically significant correlation"

        if abs(corr) < 0.2:
            strength = "very weak correlation"
        elif abs(corr) < 0.5:
            strength = "moderate correlation"
        else:
            strength = "strong correlation"

        return {
            "type": "insight",
            "method": "correlation",
            "variables": f"{r['col1']} vs {r['col2']}",

            "stat_summary": significance,
            "effect_strength": strength,

            "business_insight": (
                f"There is a {strength} between {r['col1']} and {r['col2']}."
            ),

            "recommendation": self._recommendation(p, corr),

            "raw_stats": r
        }

    # -------------------------
    # BUSINESS SENTENCE BUILDER
    # -------------------------
    def _build_business_sentence(self, col1, col2, significance, strength):

        return (
            f"The relationship between {col1} and {col2} shows "
            f"{significance} with a {strength}. "
            f"This indicates that consumer behavior may or may not vary across segments."
        )

    # -------------------------
    # RECOMMENDATION ENGINE
    # -------------------------
    def _recommendation(self, p, effect):

        if p < 0.05 and abs(effect) > 0.3:
            return "Strong segmentation strategy recommended."
        elif p < 0.05:
            return "Moderate segmentation possible."
        else:
            return "No segmentation needed; use universal strategy."