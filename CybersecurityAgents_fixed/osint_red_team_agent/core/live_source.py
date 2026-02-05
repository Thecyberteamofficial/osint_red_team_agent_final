# core/live_source.py
import time
import requests
from urllib.parse import urlparse
import robotsparser

class LiveSource:
    def __init__(self, base_url, rate_limit_seconds=3):
        self.base_url = base_url
        self.rate_limit_seconds = rate_limit_seconds
        self._last_request = 0
        self._robots = self._load_robots()

    def _load_robots(self):
        rp = robotsparser.RobotFileParser()
        robots_url = f"{self.base_url}/robots.txt"
        try:
            rp.set_url(robots_url)
            rp.read()
        except Exception:
            pass
        return rp

    def allowed(self, path="/"):
        return self._robots.can_fetch("*", f"{self.base_url}{path}")

    def fetch(self, path="", params=None, headers=None):
        if not self.allowed(path):
            raise PermissionError("robots.txt disallows access")

        now = time.time()
        elapsed = now - self._last_request
        if elapsed < self.rate_limit_seconds:
            time.sleep(self.rate_limit_seconds - elapsed)

        response = requests.get(
            f"{self.base_url}{path}",
            params=params,
            headers=headers or {"User-Agent": "OSINT-RedTeam-Agent/1.0"}
        )

        self._last_request = time.time()
        response.raise_for_status()
        return response
