class BenchmarkRunner:
    def run(self, model, benchmark_name: str):
        print(f"Running {benchmark_name} on {model}")
        return {"accuracy": 0.75, "samples": 100}
