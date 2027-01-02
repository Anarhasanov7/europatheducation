"""Shared playwright harness for the europatheducation.eu probes."""
import sys
import os
from playwright.sync_api import sync_playwright

BASE = os.environ.get("EP_BASE", "https://europatheducation.eu")


def browser_page(viewport=None, headless=True):
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=headless)
    ctx = browser.new_context(viewport=viewport, locale="en-US")
    page = ctx.new_page()
    return p, browser, page


class NetWatch:
    """Collects console errors and failed requests during a session."""

    def __init__(self, page):
        self.console_errors = []
        self.failed_requests = []
        self.bad_responses = []
        page.on("console", self._console)
        page.on("requestfailed", self._failed)
        page.on("response", self._response)

    def _console(self, msg):
        if msg.type in ("error",):
            self.console_errors.append(msg.text[:200])

    def _failed(self, req):
        self.failed_requests.append(f"{req.url[:110]} :: {req.failure}")

    def _response(self, resp):
        if resp.status >= 400 and not resp.url.endswith("favicon.ico"):
            self.bad_responses.append(f"{resp.status} {resp.url[:110]}")
