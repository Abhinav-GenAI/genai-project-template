import logging
import time
import functools
from typing import Callable, Type

logger = logging.getLogger(__name__)

class LLMError(Exception):
    """Base exception for LLM related errors."""
    pass

class RateLimitError(LLMError):
    """Raised when rate limit is exceeded."""
    pass

class APIError(LLMError):
    """Raised when API returns an error."""
    pass

class ContextLengthExceededError(LLMError):
    """Raised when the prompt exceeds the model's context length."""
    pass

def handle_error(e: Exception):
    """Log and handle errors."""
    logger.error(f"An error occurred: {str(e)}")
    if isinstance(e, RateLimitError):
        logger.warning("Rate limit hit. Backing off...")
    elif isinstance(e, APIError):
        logger.error("API Error encountered.")
    elif isinstance(e, ContextLengthExceededError):
        logger.error("Context length exceeded. Try shortening the prompt.")
    else:
        logger.exception("Unexpected error.")

def retry(
    exceptions: Type[Exception] = (RateLimitError, APIError),
    tries: int = 3,
    delay: float = 1,
    backoff: float = 2
):
    """
    Decorator for retrying functions with exponential backoff.
    
    Args:
        exceptions: Tuple of exceptions to catch and retry on.
        tries: Maximum number of attempts.
        delay: Initial delay between retries in seconds.
        backoff: Multiplier applied to delay between attempts.
    """
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            mtries, mdelay = tries, delay
            while mtries > 1:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    logger.warning(f"{str(e)}, Retrying in {mdelay} seconds...")
                    time.sleep(mdelay)
                    mtries -= 1
                    mdelay *= backoff
            return func(*args, **kwargs)
        return wrapper
    return decorator

