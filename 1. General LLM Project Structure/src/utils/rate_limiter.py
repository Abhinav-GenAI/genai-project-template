import time
import threading
from typing import List

class RateLimiter:
    """
    Thread-safe rate limiter using a sliding window algorithm.
    
    Ensures that no more than `max_calls` are made within `period` seconds.
    """
    def __init__(self, max_calls: int, period: float):
        """
        Initialize the rate limiter.

        Args:
            max_calls (int): Maximum number of calls allowed.
            period (float): Time period in seconds.
        """
        self.max_calls = max_calls
        self.period = period
        self.calls: List[float] = []
        self.lock = threading.Lock()

    def acquire(self):
        """
        Acquire a slot in the rate limiter. Blocks if limit is reached.
        """
        with self.lock:
            now = time.time()
            # Remove calls older than the period
            self.calls = [t for t in self.calls if now - t < self.period]
            
            if len(self.calls) >= self.max_calls:
                # Calculate sleep time based on the oldest call
                sleep_time = self.calls[0] + self.period - now
                if sleep_time > 0:
                    time.sleep(sleep_time)
                # After sleeping, we need to re-evaluate 'now' and cleanup
                now = time.time()
                self.calls = [t for t in self.calls if now - t < self.period]
            
            self.calls.append(now)

    def __enter__(self):
        """Context manager entry."""
        self.acquire()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        pass

