from __future__ import annotations
from dataclasses import dataclass, field
from typing import Callable, Optional
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.layout import Layout

console = Console()


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class MenuAction:
    """A leaf option that executes a function."""
    label: str
    action: Callable[[], None]
    description: str = ""


@dataclass
class MenuCategory:
    """A top-level category that expands into a list of actions."""
    label: str
    items: list[MenuAction] = field(default_factory=list)
    description: str = ""

    def add(self, label: str, action: Callable[[], None], description: str = "") -> MenuCategory:
        """Fluent builder — lets you chain .add() calls."""
        self.items.append(MenuAction(label=label, action=action, description=description))
        return self


@dataclass
class Menu:
    """Root menu containing top-level categories."""
    title: str
    categories: list[MenuCategory] = field(default_factory=list)

    def add_category(self, category: MenuCategory) -> Menu:
        self.categories.append(category)
        return self


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------

def _render_top_level(menu: Menu) -> tuple[Text, dict[str, MenuCategory]]:
    """Render all categories as numbered options. Returns text + key→category map."""
    text = Text()
    key_map: dict[str, MenuCategory] = {}

    for i, cat in enumerate(menu.categories, start=1):
        key = str(i)
        key_map[key] = cat
        text.append(f"[{key}]", style="bold green")
        text.append(f"  {cat.label}")
        if cat.description:
            text.append(f"\n     {cat.description}", style="dim")
        text.append("\n\n")

    text.append("[Q]", style="bold red")
    text.append("  Afsluiten")
    return text, key_map


def _render_category(cat: MenuCategory) -> tuple[Text, dict[str, MenuAction]]:
    """Render the expanded tree of a single category. Returns text + key→action map."""
    text = Text()
    text.append(f"  {cat.label}\n", style="bold white")
    key_map: dict[str, MenuAction] = {}

    for i, item in enumerate(cat.items, start=1):
        key = str(i)
        key_map[key] = item
        text.append(f"  ├─ [{key}]", style="bold green")
        text.append(f"  {item.label}")
        if item.description:
            text.append(f"\n  │    {item.description}", style="dim")
        text.append("\n\n")

    text.append("\n  [B]", style="bold yellow")
    text.append("  Terug")
    return text, key_map


def _draw(menu_panel: Panel, log_content: str, title: str) -> None:
    layout = Layout()
    layout.split_row(
        Layout(menu_panel, name="menu"),
        Layout(Panel(log_content, title="Historiek", style="blue"), name="logs"),
    )
    outer = Panel(layout, title=f"[bold green]{title}[/bold green]", subtitle="version 0.1", height=20)
    console.print(outer)


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------

def run_menu(menu: Menu, read_logs: Callable[[], str]) -> None:
    """
    Main loop. Handles two-level navigation:
      - Top level: show all categories
      - Category level: show expanded tree, hide others
    """
    while True:
        console.clear()
        menu_text, cat_map = _render_top_level(menu)
        _draw(Panel(menu_text, title="Menu", style="green"), read_logs(), menu.title)

        choice = console.input("\n[green]Selecteer een optie: [/green]").strip().lower()

        if choice == "q":
            console.print("[dim]Tot ziens![/dim]")
            break

        if choice not in cat_map:
            console.input("[red]Ongeldige keuze.[/red] Druk op Enter...")
            continue

        # --- Category level ---
        selected_cat = cat_map[choice]

        while True:
            console.clear()
            cat_text, action_map = _render_category(selected_cat)
            _draw(Panel(cat_text, title=f"Menu › {selected_cat.label}", style="green"), read_logs(), menu.title)

            sub_choice = console.input("\n[green]Selecteer een optie: [/green]").strip().lower()

            if sub_choice == "b":
                break  # back to top level

            if sub_choice not in action_map:
                console.input("[red]Ongeldige keuze.[/red] Druk op Enter...")
                continue

            # Execute the action
            action_item = action_map[sub_choice]
            console.clear()
            try:
                action_item.action()
            except Exception as e:
                console.print(f"\n[bold red]Fout bij '{action_item.label}': {e}[/bold red]")

            console.input("\n[dim]Druk op Enter om terug te gaan...[/dim]")
