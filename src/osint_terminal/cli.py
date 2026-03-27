from __future__ import annotations

from typing import Optional

import typer
from phonenumbers.phonenumberutil import NumberParseException
from rich.table import Table

from osint_terminal.services.dorking import make_search_url, search_duckduckgo_html
from osint_terminal.services.email import email_dorks, gravatar_hash, mx_records, validate_email
from osint_terminal.services.instagram import instagram_dorks
from osint_terminal.services.phone import lookup_phone
from osint_terminal.ui import banner, console, error, info, success, warn

app = typer.Typer(
    add_completion=False,
    help="Terminal-first OSINT toolkit (public-source only).",
    no_args_is_help=True,
)


@app.callback()
def main() -> None:
    banner()
    warn("Use this tool only for authorized, legal, and ethical investigations.")


@app.command("phone")
def phone_lookup(
    number: str = typer.Argument(..., help="Phone number with or without country code."),
    region: str = typer.Option("IN", "--region", "-r", help="Default ISO region, e.g. IN, US, GB."),
) -> None:
    """Passive phone metadata lookup."""
    try:
        result = lookup_phone(number, default_region=region)
    except NumberParseException as exc:
        error(f"Could not parse phone number: {exc}")
        raise typer.Exit(code=1) from exc

    table = Table(title="Phone Lookup", border_style="green")
    table.add_column("Field", style="cyan")
    table.add_column("Value", style="green")

    for key, value in result.items():
        table.add_row(key, str(value))

    console.print(table)
    success("Phone lookup completed.")


@app.command("email")
def email_lookup(
    target_email: str = typer.Argument(..., help="Target email address."),
    check_mx: bool = typer.Option(True, "--check-mx/--no-check-mx", help="Resolve MX records for email domain."),
    fetch: bool = typer.Option(False, "--fetch", help="Fetch public web results for generated dorks."),
    limit: int = typer.Option(5, "--limit", min=1, max=20, help="Results per dork query when --fetch is enabled."),
) -> None:
    """Email footprint helper (validation + dorks)."""
    if not validate_email(target_email):
        error("Invalid email format.")
        raise typer.Exit(code=1)

    local, domain = target_email.split("@", 1)
    table = Table(title="Email Profile", border_style="green")
    table.add_column("Field", style="cyan")
    table.add_column("Value", style="green")
    table.add_row("email", target_email)
    table.add_row("local_part", local)
    table.add_row("domain", domain)
    table.add_row("gravatar_md5", gravatar_hash(target_email))

    if check_mx:
        try:
            mx = mx_records(domain)
            table.add_row("mx_records", ", ".join(mx) if mx else "None")
        except Exception as exc:  # noqa: BLE001
            table.add_row("mx_records", f"lookup failed: {exc}")

    console.print(table)

    queries = email_dorks(target_email)
    info("Generated dork queries:")
    for query in queries:
        console.print(f"  [green]-[/green] {query}")
        console.print(f"    [dim]{make_search_url(query)}[/dim]")

    if fetch:
        info("Fetching public results for each dork query...")
        for query in queries:
            console.print(f"\n[bold cyan]Query:[/bold cyan] {query}")
            try:
                results = search_duckduckgo_html(query, max_results=limit)
                if not results:
                    warn("No results or endpoint blocked.")
                    continue
                for idx, res in enumerate(results, start=1):
                    console.print(f"  [green]{idx}.[/green] {res.title}")
                    console.print(f"     [dim]{res.url}[/dim]")
                    if res.snippet:
                        console.print(f"     {res.snippet}")
            except Exception as exc:  # noqa: BLE001
                warn(f"Fetch failed: {exc}")

    success("Email OSINT workflow completed.")


@app.command("instagram")
def instagram_lookup(
    username: str = typer.Argument(..., help="Instagram username (with or without @)."),
    fetch: bool = typer.Option(False, "--fetch", help="Fetch public web results for generated dorks."),
    limit: int = typer.Option(5, "--limit", min=1, max=20, help="Results per dork query when --fetch is enabled."),
    only_query: Optional[str] = typer.Option(None, "--only-query", help="Run fetch for one exact generated query only."),
) -> None:
    """Instagram public-footprint OSINT using dork generation."""
    bundle = instagram_dorks(username)

    info(bundle.topic)
    info("Generated dork queries:")

    for query in bundle.queries:
        console.print(f"  [green]-[/green] {query}")
        console.print(f"    [dim]{make_search_url(query)}[/dim]")

    if not fetch:
        success("Dorks generated. Use --fetch to collect public search snippets.")
        return

    chosen_queries = [q for q in bundle.queries if q == only_query] if only_query else bundle.queries
    if only_query and not chosen_queries:
        error("--only-query does not match generated queries.")
        raise typer.Exit(code=1)

    info("Fetching public results from web index...")
    for query in chosen_queries:
        console.print(f"\n[bold cyan]Query:[/bold cyan] {query}")
        try:
            results = search_duckduckgo_html(query, max_results=limit)
            if not results:
                warn("No results or endpoint blocked.")
                continue

            for idx, res in enumerate(results, start=1):
                console.print(f"  [green]{idx}.[/green] {res.title}")
                console.print(f"     [dim]{res.url}[/dim]")
                if res.snippet:
                    console.print(f"     {res.snippet}")
        except Exception as exc:  # noqa: BLE001
            warn(f"Fetch failed: {exc}")

    success("Instagram OSINT workflow completed.")


if __name__ == "__main__":
    app()
