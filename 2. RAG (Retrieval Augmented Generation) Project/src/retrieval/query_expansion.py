from typing import List

class QueryExpansion:
    """
    Expands the original query to improve retrieval recall.
    """
    def expand(self, query: str) -> List[str]:
        """
        Generate multiple variations of the query.
        """
        # Mock implementation: just return the original query + a variation
        return [query, f"{query} detailed explanation"]
