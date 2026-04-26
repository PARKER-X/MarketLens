class HypothesisEngine:
    """
    Generates meaningful statistical hypotheses
    from survey schema (production-safe version)
    """

    def __init__(self):

        self.invalid_vars = {
            "name", "email", "id", "timestamp"
        }

    # -------------------------
    # MAIN ENTRY
    # -------------------------
    def generate(self, schema):

        hypotheses = []

        categorical = self._clean(schema.get("categorical_single", []))
        likert = schema.get("likert_single", [])

        # normalize everything
        categorical = [self._normalize(c) for c in categorical]
        likert = [self._normalize(l) for l in likert]

        hypotheses += self._demo_vs_attitude(categorical, likert)
        hypotheses += self._demo_vs_matrix(categorical, schema)
        hypotheses += self._attitude_vs_attitude(likert)

        return hypotheses

    # -------------------------
    # CLEAN VARIABLES
    # -------------------------
    def _clean(self, cols):
        return [
            c for c in cols
            if not any(inv in c.lower() for inv in self.invalid_vars)
        ]

    # -------------------------
    # NORMALIZATION (IMPORTANT FIX)
    # -------------------------
    def _normalize(self, text: str):
        return text.strip().lower()

    # -------------------------
    # RULE 1: DEMO × ATTITUDE
    # -------------------------
    def _demo_vs_attitude(self, categorical, likert):

        hypotheses = []

        demo_vars = [
            c for c in categorical
            if any(k in c for k in ["age", "gender", "income", "city", "education"])
        ]

        for d in demo_vars:
            for l in likert:

                if d == l:
                    continue

                hypotheses.append({
                    "type": "chi_square",
                    "col1": d,
                    "col2": l,
                    "reason": "Demographic vs attitude relationship"
                })

        return hypotheses

    # -------------------------
    # RULE 2: DEMO × MATRIX
    # -------------------------
    def _demo_vs_matrix(self, categorical, schema):

        hypotheses = []

        matrices = schema.get("matrix_likert", []) + schema.get("matrix_frequency", [])

        demo_vars = [
            c for c in categorical
            if any(k in c for k in ["age", "gender", "income", "city"])
        ]

        for matrix in matrices:

            matrix_name = self._normalize(matrix["name"])

            for d in demo_vars:

                if d == matrix_name:
                    continue

                hypotheses.append({
                    "type": "chi_square",
                    "col1": d,
                    "col2": matrix_name,
                    "reason": "Demographic vs behavior matrix"
                })

        return hypotheses

    # -------------------------
    # RULE 3: ATTITUDE × ATTITUDE
    # -------------------------
    def _attitude_vs_attitude(self, likert):

        hypotheses = []

        for i in range(min(5, len(likert))):
            for j in range(i + 1, min(5, len(likert))):

                if likert[i] == likert[j]:
                    continue

                hypotheses.append({
                    "type": "correlation",
                    "col1": likert[i],
                    "col2": likert[j],
                    "reason": "Attitude relationship"
                })

        return hypotheses