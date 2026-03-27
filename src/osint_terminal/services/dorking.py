from __future__ import annotations

from urllib.parse import quote_plus

import httpx
from bs4 import BeautifulSoup

from osint_terminal.models import DorkResult

DUCKDUCKGO_HTML = "https://html.duckduckgo.com/html/"


def make_search_url(query: str) -> str:
    return f"https://duckduckgo.com/?q={quote_plus(query)}"


def search_duckduckgo_html(query: str, max_results: int = 10, timeout: float = 12.0) -> list[DorkResult]:
    """Fetches public web search results from DuckDuckGo HTML endpoint.

    Notes:
    - Best-effort parser; output can vary with remote HTML changes.
    - Returns empty list if blocked/unavailable.
    """
    payload = {"q": query}
    headers = {
        "User-Agent": "Mozilla/5.0 (OSINT-Terminal/0.1)",
    }

    with httpx.Client(timeout=timeout, headers=headers, follow_redirects=True) as client:
        response = client.post(DUCKDUCKGO_HTML, data=payload)
        response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    entries = soup.select(".result")

    results: list[DorkResult] = []
    for entry in entries:
        anchor = entry.select_one("a.result__a")
        snippet_el = entry.select_one(".result__snippet")

        if not anchor or not anchor.get("href"):
            continue

        title = anchor.get_text(strip=True)
        url = anchor["href"].strip()
        snippet = snippet_el.get_text(" ", strip=True) if snippet_el else ""
        results.append(DorkResult(title=title, url=url, snippet=snippet))

        if len(results) >= max_results:
            break

    return results
