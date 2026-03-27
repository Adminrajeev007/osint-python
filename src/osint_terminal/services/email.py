from __future__ import annotations

import hashlib
import re

import dns.resolver

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def validate_email(email: str) -> bool:
    return bool(EMAIL_RE.match(email.strip()))


def gravatar_hash(email: str) -> str:
    normalized = email.strip().lower().encode("utf-8")
    return hashlib.md5(normalized).hexdigest()  # noqa: S324 - intentional for Gravatar compatibility


def mx_records(domain: str) -> list[str]:
    answers = dns.resolver.resolve(domain, "MX")
    return sorted(str(r.exchange).rstrip(".") for r in answers)


def email_dorks(email: str) -> list[str]:
    local, domain = email.split("@", 1)
    return [
        f'"{email}"',
        f'"{email}" filetype:pdf',
        f'"{email}" site:pastebin.com OR site:ghostbin.com',
        f'"{local}" "{domain}" "contact"',
        f'site:linkedin.com/in "{local}" "{domain}"',
    ]
