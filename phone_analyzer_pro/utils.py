"""
utils.py - Utility Functions
"""

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress
from rich.table import Table
from typing import Dict, Any

console = Console()


def banner():
    """Display application banner"""
    
    console.print(
        Panel.fit(
            "[bold cyan]PHONE ANALYZER PRO[/bold cyan]\n"
            "[yellow]Professional Phone Number Analysis Tool[/yellow]",
            title="[bold]Version 2.0[/bold]",
            border_style="blue"
        )
    )


def show_loading(text: str = "Analyzing..."):
    """Show loading progress"""
    
    with Progress() as progress:
        task = progress.add_task(f"[cyan]{text}", total=100)
        
        while not progress.finished:
            progress.update(task, advance=2)


def display_result(result: Dict[str, Any]):
    """Display analysis result in table format"""
    
    table = Table(title="[bold cyan]Analysis Result[/bold cyan]")
    table.add_column("Field", style="cyan", no_wrap=False)
    table.add_column("Value", style="green")
    
    for key, value in result.items():
        if isinstance(value, list):
            value = ", ".join(str(v) for v in value)
        
        # Color code validation status
        if key == "valid":
            value = f"[green]✓ {value}[/green]" if value else "[red]✗ {value}[/red]"
        
        table.add_row(key.replace("_", " ").title(), str(value))
    
    console.print(table)


def print_success(message: str):
    """Print success message"""
    console.print(f"[green]✓ {message}[/green]")


def print_error(message: str):
    """Print error message"""
    console.print(f"[red]✗ {message}[/red]")


def print_warning(message: str):
    """Print warning message"""
    console.print(f"[yellow]⚠ {message}[/yellow]")


def print_info(message: str):
    """Print info message"""
    console.print(f"[blue]ℹ {message}[/blue]")
