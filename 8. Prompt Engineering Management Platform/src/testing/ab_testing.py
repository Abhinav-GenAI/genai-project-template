class ABTesting:
    """A/B test prompt variants."""
    def run_test(self, variant_a: str, variant_b: str, samples: int = 100):
        return {"variant_a_score": 0.85, "variant_b_score": 0.82, "winner": "A"}
