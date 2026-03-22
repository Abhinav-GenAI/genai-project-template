class SyntheticGenerator:
    def generate(self, num_samples=100):
        return [{"question": f"Q{i}", "answer": f"A{i}"} for i in range(num_samples)]
