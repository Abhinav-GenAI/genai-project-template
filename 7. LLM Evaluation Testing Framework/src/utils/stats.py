import statistics

def compute_stats(values):
    return {"mean": statistics.mean(values), "std": statistics.stdev(values)}
