class InsightRanker:
    """
    Ranks insights by business importance
    """

    def rank(self, insights: list):

        scored = []

        for i in insights:

            score = self._calculate_score(i)
            i["score"] = score

            scored.append(i)

        # sort high → low importance
        scored.sort(key=lambda x: x["score"], reverse=True)

        return scored

    # -------------------------
    # SCORING ENGINE
    # -------------------------
    def _calculate_score(self, insight):

        raw = insight.get("raw_stats", {})
        p = raw.get("p_value", 1)
        effect = raw.get("cramers_v", raw.get("correlation", 0))

        score = 0

        # -------------------------
        # SIGNIFICANCE SCORE
        # -------------------------
        if p < 0.01:
            score += 40
        elif p < 0.05:
            score += 30
        elif p < 0.1:
            score += 10
        else:
            score += 0

        # -------------------------
        # EFFECT SIZE SCORE
        # -------------------------
        effect_abs = abs(effect)

        if effect_abs > 0.5:
            score += 40
        elif effect_abs > 0.3:
            score += 25
        elif effect_abs > 0.1:
            score += 10
        else:
            score += 0

        # -------------------------
        # BUSINESS BONUS RULES
        # -------------------------
        if "gender" in str(insight.get("variables", "")).lower():
            score += 5  # demographic boost

        if "price" in str(insight.get("variables", "")).lower():
            score += 10  # pricing is high value

        return score