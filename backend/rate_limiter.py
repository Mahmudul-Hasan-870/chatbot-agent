"""
Rate Limiting System
Prevents abuse and ensures fair usage
"""

from datetime import datetime, timedelta
from typing import Dict
import time

class RateLimiter:
    """Simple in-memory rate limiter"""
    
    def __init__(self, max_requests: int = 60, window_seconds: int = 60):
        """
        Initialize rate limiter
        
        Args:
            max_requests: Maximum requests allowed
            window_seconds: Time window in seconds
        """
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests: Dict[str, list] = {}
    
    def is_allowed(self, client_id: str) -> bool:
        """
        Check if request is allowed
        
        Args:
            client_id: Client identifier (IP, user ID, etc.)
            
        Returns:
            bool: True if request is allowed
        """
        now = time.time()
        
        # Initialize client if not exists
        if client_id not in self.requests:
            self.requests[client_id] = []
        
        # Remove old requests outside window
        self.requests[client_id] = [
            req_time for req_time in self.requests[client_id]
            if now - req_time < self.window_seconds
        ]
        
        # Check if under limit
        if len(self.requests[client_id]) < self.max_requests:
            self.requests[client_id].append(now)
            return True
        
        return False
    
    def get_retry_after(self, client_id: str) -> int:
        """
        Get seconds until next request allowed
        
        Args:
            client_id: Client identifier
            
        Returns:
            int: Seconds to wait
        """
        if client_id not in self.requests or not self.requests[client_id]:
            return 0
        
        oldest_request = min(self.requests[client_id])
        wait_time = self.window_seconds - (time.time() - oldest_request)
        
        return max(0, int(wait_time))

# Import rate limit settings from config
try:
    from config import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW
except ImportError:
    RATE_LIMIT_REQUESTS = 60
    RATE_LIMIT_WINDOW = 60

# Global rate limiter instance
rate_limiter = RateLimiter(max_requests=RATE_LIMIT_REQUESTS, window_seconds=RATE_LIMIT_WINDOW)

