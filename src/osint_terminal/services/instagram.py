from __future__ import annotations

from osint_terminal.models import QueryBundle


def instagram_dorks(username: str) -> QueryBundle:
    """Generate public-source dorks for mapping a username footprint.

    This focuses on openly indexed data and does not bypass authentication,
    access controls, or platform restrictions.
    """
    username = username.lstrip("@").strip()

    queries = [
        f'site:instagram.com "{username}"',
        f'site:instagram.com "@{username}"',
        f'site:instagram.com "{username}" "commented"',
        f'site:instagram.com/p "{username}"',
        f'site:instagram.com/reel "{username}"',
        f'site:reddit.com "{username}" "instagram"',
        f'site:youtube.com "{username}" "instagram"',
        f'site:x.com "{username}" "instagram"',
        f'site:linkedin.com "{username}" "instagram"',
        f'"{username}" "instagram" "email" OR "contact"',
    ]

    return QueryBundle(topic=f"Instagram footprint: @{username}", queries=queries)
