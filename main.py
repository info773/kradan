import pyfiglet
from rich.console import Console

console = Console()


def banner():
    version = "v.0.1.0"
    logo = pyfiglet.figlet_format("KRADAN", font="doom") 

    console.print(logo, style="bold cyan")

    console.print(
        "[bold cyan]KR[/]ypto "
        "[bold cyan]AD[/]ress "
        "[bold cyan]AN[/]alyzer"
    )

    console.print(version, style="dim")
    console.print()


print(pyfiglet.FigletFont.getFonts())
banner()