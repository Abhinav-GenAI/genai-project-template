class DatasetSampler:
    def sample(self, dataset, n=100):
        return dataset.select(range(min(n, len(dataset))))
