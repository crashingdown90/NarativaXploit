"""
Narativa-Xploit v2.0 - BaseCollector Class
Author: @Seven7DeadlySin

Base class untuk data collector utilities
Menyediakan HTTP session management, rate limiting, dan caching
"""

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import time
import hashlib
from typing import Optional, Dict
from .base_util import BaseUtil


class BaseCollector(BaseUtil):
    """
    Base class untuk data collectors

    Provides:
    - HTTP session with retry logic
    - Rate limiting
    - Response caching
    - User-Agent rotation
    - Proxy support
    """

    def __init__(self, config=None):
        """
        Initialize BaseCollector

        Args:
            config: Configuration object
        """
        super().__init__(config)
        self.session = self._create_session()
        self.cache = {}
        self.request_times = []

    def _create_session(self) -> requests.Session:
        """
        Create requests session with retry logic

        Returns:
            Configured requests.Session object
        """
        session = requests.Session()

        # Configure retry strategy
        retry_strategy = Retry(
            total=3,  # Total retry attempts
            backoff_factor=0.3,  # Wait 0.3s, 0.6s, 1.2s between retries
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS", "POST"]
        )

        # Mount adapter with retry strategy
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)

        # Set default timeout
        session.timeout = 30

        return session

    def fetch(self, url: str, method: str = 'GET', **kwargs) -> Optional[requests.Response]:
        """
        Fetch URL with rate limiting and caching

        Args:
            url: URL to fetch
            method: HTTP method (GET, POST, etc.)
            **kwargs: Additional arguments for requests

        Returns:
            requests.Response object or None if failed
        """
        # Check cache
        cache_key = self._get_cache_key(url, method, kwargs)
        if cache_key in self.cache:
            if self.logger:
                self.logger.debug(f"Cache hit for {url}")
            return self.cache[cache_key]

        # Apply rate limiting
        self._wait_if_rate_limited()

        # Set default headers
        headers = kwargs.get('headers', {})
        if 'User-Agent' not in headers:
            headers['User-Agent'] = self._get_user_agent()
        kwargs['headers'] = headers

        # Set default timeout
        if 'timeout' not in kwargs:
            kwargs['timeout'] = 30

        try:
            # Make request
            if self.logger:
                self.logger.debug(f"{method} {url}")

            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()

            # Cache response
            self.cache[cache_key] = response

            # Track request time for rate limiting
            self.request_times.append(time.time())

            return response

        except requests.RequestException as e:
            self.add_error(e, {'url': url, 'method': method})
            if self.logger:
                self.logger.error(f"Request failed for {url}: {e}")
            return None

    def _get_cache_key(self, url: str, method: str, kwargs: Dict) -> str:
        """
        Generate cache key from request parameters

        Args:
            url: Request URL
            method: HTTP method
            kwargs: Request kwargs

        Returns:
            Cache key string
        """
        # Create string from relevant parameters
        cache_str = f"{method}:{url}"

        # Add params if present
        if 'params' in kwargs:
            cache_str += f":{kwargs['params']}"

        # Hash the string
        return hashlib.md5(cache_str.encode()).hexdigest()

    def _wait_if_rate_limited(self):
        """
        Wait if rate limit would be exceeded
        Default: 10 requests per second
        """
        rate_limit = 10  # requests per second
        if self.config and hasattr(self.config, 'get'):
            rate_limit = self.config.get('rate_limits.default', 10)

        # Remove old request times (older than 1 second)
        current_time = time.time()
        self.request_times = [
            t for t in self.request_times
            if current_time - t < 1.0
        ]

        # Wait if we've hit the limit
        if len(self.request_times) >= rate_limit:
            sleep_time = 1.0 - (current_time - self.request_times[0])
            if sleep_time > 0:
                if self.logger:
                    self.logger.debug(f"Rate limit reached, sleeping {sleep_time:.2f}s")
                time.sleep(sleep_time)

    def _get_user_agent(self) -> str:
        """
        Get User-Agent string

        Returns:
            User-Agent string
        """
        if self.config and hasattr(self.config, 'get'):
            user_agents = self.config.get('user_agents', [])
            if user_agents:
                import random
                return random.choice(user_agents)

        # Default User-Agent
        return 'Mozilla/5.0 (compatible; Narativa-Xploit/2.0; +https://github.com/seven7deadlysin)'

    def clear_cache(self):
        """Clear response cache"""
        self.cache = {}
        if self.logger:
            self.logger.debug("Cache cleared")

    def set_proxy(self, proxy: str):
        """
        Set proxy for requests

        Args:
            proxy: Proxy URL (e.g., 'http://proxy.example.com:8080')
        """
        self.session.proxies = {
            'http': proxy,
            'https': proxy
        }
        if self.logger:
            self.logger.info(f"Proxy set to {proxy}")

    def close(self):
        """Close session and cleanup"""
        self.session.close()
        self.clear_cache()
