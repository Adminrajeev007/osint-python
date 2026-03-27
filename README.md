# OSINT Terminal

A terminal-first Python OSINT toolkit with a colored hacker-style CLI.

> ⚠️ **Use only for legal, authorized, and ethical investigations.**
> This tool is intentionally limited to public-source dorking and passive metadata checks.

## Features

- Colored terminal interface using Rich
- `phone` command for passive metadata lookup
- `email` command for validation, MX lookup, and dork generation
- `instagram` command for public-footprint dork generation and optional indexed web result fetch

## Quick start

### 1) Create virtual environment and install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
pip install -e .[dev]
```

### 2) Run help

```bash
osint-terminal --help
```

### 3) Example commands

```bash
osint-terminal phone "+919876543210" --region IN
osint-terminal email "target@example.com" --check-mx
osint-terminal instagram "target_username"
osint-terminal instagram "target_username" --fetch --limit 5
```

## Command notes

- `--fetch` uses a public search endpoint parser and can fail if blocked/rate-limited.
- For Instagram workflow, this does not bypass auth, private data, or platform restrictions.

## Project structure

- `src/osint_terminal/cli.py` - CLI entrypoint and commands
- `src/osint_terminal/ui.py` - terminal styling and banner
- `src/osint_terminal/services/` - feature modules (phone/email/instagram/dorking)
- `tests/` - minimal pytest coverage

## Next upgrades (optional)

- Add JSON export (`--json`) for automation pipelines
- Add rotating User-Agent strategy and retry/backoff
- Add pluggable modules for domain, IP, and username correlation

