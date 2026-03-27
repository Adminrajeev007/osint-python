from rich.console import Console
from rich.panel import Panel

console = Console()


def banner() -> None:
    art = r"""
   ____   _____ ___ _   _ _____
  / __ \ / ____|_ _| \ | |_   _|
 | |  | | (___  | ||  \| | | |
 | |  | |\___ \ | || . ` | | |
 | |__| |____) || || |\  |_| |_
  \____/|_____/|___|_| \_|_____|
    """
    console.print(Panel.fit(art, title="[bold green]OSINT TERMINAL[/bold green]", border_style="green"))


def info(message: str) -> None:
    console.print(f"[cyan][*][/cyan] {message}")


def success(message: str) -> None:
    console.print(f"[green][+][/green] {message}")


def warn(message: str) -> None:
    console.print(f"[yellow][!][/yellow] {message}")


def error(message: str) -> None:
    console.print(f"[red][-][/red] {message}")
