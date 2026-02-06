"""
Credit Cards Numbers Checking Tool

Description: This program validates credit card numbers using Luhn's algorithm.
It features strict input validation and a clean, organized CLI.

Author: Muayad Adel Al-Imam
"""
import time
from collections import namedtuple

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.rule import Rule
from rich.table import Table
from rich import box

console = Console()
Details = namedtuple("Details", ["length", "prefixes"])

ISSUERS_DATA = {
    "Visa": Details(16, ("4",)),
    "American Express": Details(15, ("37", "34")),
    "Diners Club": Details(14, ("36", "38", *map(str, range(300, 306)))),
    "Discover": Details(16, ("6011", "65", *map(str, range(644, 650)))),
    "JCB": Details(16, tuple(map(str, range(3528, 3590)))),
    "MasterCard": Details(16, (*map(str, range(2221, 2721)), *map(str, range(51, 56))))
}


def show_header():
    """Displays the main program header once."""
    console.print(Rule(style="bold blue"))
    console.print(Panel(
        "This program is designed to check the validity of credit card numbers, and identify its issuers.", 
        style="bold blue", 
        title="[bold cyan]Credit Card Validator[/bold cyan]",
        subtitle="[italic bold blue]v1.2.0[/italic bold blue]"
        )
    )
    console.print(Rule(style="bold blue"))


def check_credit_card_number(number: str) -> bool:
    """
    Validates the card number using Luhn's Algorithm.
    
    Args:
        number (str): The card number string (should be digits only).
    Returns:
        bool: True if valid, False otherwise.
    """
    digits = [int(d) for d in number]
    checksum = 0
    reverse_digits = digits[::-1]
    
    for i, digit in enumerate(reverse_digits):
        if i % 2 == 1:
            doubled = digit * 2
            checksum += doubled if doubled < 10 else doubled - 9
        else:
            checksum += digit
            
    return checksum % 10 == 0


def credit_card_provider(number: str) -> str:
    """Identifies the issuer based on BIN and length."""
    for issuer, details in ISSUERS_DATA.items():
        if number.startswith(details.prefixes) and len(number) == details.length:
            return issuer
    return "Unknown"


def display_results(user_input: str, issuer: str, is_valid: bool):
    """Renders the analysis result in a structured table."""
    status_text = "[bold green]VALID ✓[/bold green]" if is_valid else "[bold red]INVALID ×[/bold red]"
    border_color = "green" if is_valid else "red"

    table = Table(show_header=True, box=box.ROUNDED, border_style=border_color)
    table.add_column("Input", justify="center", style="cyan")
    table.add_column("Issuer", justify="center", style="magenta")
    table.add_column("Status", justify="center")

    table.add_row(user_input, issuer, status_text)
    console.print(table, justify="center")

def main():
    show_header()
    
    while True:
        console.print("\n[bold yellow]NEW CHECK[/bold yellow]")
        user_input = Prompt.ask("Enter Card Number").strip().replace(" ", "")
        
        if not user_input.isnumeric() or user_input == "":
            console.print(Panel(
                f"Error: '[bold red]{user_input}[/bold red]' is not a valid sequence. Please use digits only (0-9).", 
                title="Input Error ❗", 
                style="red"
            ))
        else:
            with console.status("[bold cyan]Analyzing Data...[/bold cyan]", spinner="arc"):
                time.sleep(1.5)
            
            is_valid = check_credit_card_number(user_input)
            issuer = credit_card_provider(user_input)
            display_results(user_input, issuer, is_valid)
            
        console.print(Rule(style="bright_black"))
        action = Prompt.ask(
            "Press [bold yellow]Enter[/bold yellow] to check another or type [bold red]'QUIT'[/bold red]",
            default="RESTART"
        ).strip().upper()
        
        if action == "QUIT":
            console.print("\n[bold italic blue]Program Terminated. Goodbye![/bold italic blue]")
            break
        
        console.print()
        console.print(Rule(style="bold blue"))

if __name__ == "__main__":
    main()