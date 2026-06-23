"""
Cache manager for caching frequently accessed data.

Uses TTL (Time To Live) cache to store data with automatic expiration.
Designed to be replaceable with Redis in the future.
"""

import logging
from typing import Optional, Any
from cachetools import TTLCache

logger = logging.getLogger(__name__)


class CacheManager:
    """Manages TTL-based caching for application data.

    Supports:
    - Get with TTL expiration
    - Set with key and value
    - Delete specific keys
    - Clear all cache
    - Cache hits/misses tracking
    """

    def __init__(self, max_size: int = 1000, ttl: int = 300):
        """Initialize cache manager.

        Args:
            max_size: Maximum number of items in cache
            ttl: Time to live in seconds (default: 300 seconds = 5 minutes)
        """
        self.cache: TTLCache = TTLCache(maxsize=max_size, ttl=ttl)
        self.hits = 0
        self.misses = 0
        logger.info(f"CacheManager initialized: max_size={max_size}, ttl={ttl}s")

    def get(self, key: str) -> Optional[Any]:
        """Get value from cache.

        Args:
            key: Cache key

        Returns:
            Cached value or None if not found or expired
        """
        value = self.cache.get(key)
        if value is not None:
            self.hits += 1
            logger.debug(f"Cache HIT for key: {key}")
        else:
            self.misses += 1
            logger.debug(f"Cache MISS for key: {key}")
        return value

    def set(self, key: str, value: Any) -> None:
        """Set value in cache.

        Args:
            key: Cache key
            value: Value to cache
        """
        self.cache[key] = value
        logger.debug(f"Cache SET for key: {key}")

    def delete(self, key: str) -> None:
        """Delete key from cache.

        Args:
            key: Cache key
        """
        if key in self.cache:
            del self.cache[key]
            logger.debug(f"Cache DELETE for key: {key}")

    def clear(self) -> None:
        """Clear all cache entries."""
        self.cache.clear()
        logger.info("Cache cleared")

    def get_stats(self) -> dict:
        """Get cache statistics.

        Returns:
            Dictionary with cache stats
        """
        total_requests = self.hits + self.misses
        hit_rate = (self.hits / total_requests * 100) if total_requests > 0 else 0

        return {
            "hits": self.hits,
            "misses": self.misses,
            "total_requests": total_requests,
            "hit_rate": f"{hit_rate:.2f}%",
            "cache_size": len(self.cache),
        }
