from __future__ import annotations
from dataclasses import dataclass, field
from typing import Callable, Optional
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.layout import Layout
from rich.tree import Tree
from rich.table import Table
from terminal import session_store
from display import *

console = Console()


# Data model

@dataclass
class MenuAction:
    """A leaf option that executes a function."""
    label: str
    action: Callable[[], None]
    description: str = ""
    result_display: Optional[Callable[[dict], None]] = None

@dataclass
class MenuCategory:
    """A top-level category that expands into a list of actions."""
    label: str
    items: list[MenuAction] = field(default_factory=list)
    description: str = ""
    store_key: Optional[str] = None

    def add(self, label: str, action: Callable[[], None], description: str = "", result_display: Optional[Callable[[dict], None]] = None) -> MenuCategory:
        """Fluent builder — lets you chain .add() calls."""
        self.items.append(MenuAction(label=label, action=action, description=description, result_display=result_display))
        return self

@dataclass
class Menu:
    """Root menu containing top-level categories."""
    title: str
    categories: list[MenuCategory] = field(default_factory=list)

    def add_category(self, category: MenuCategory) -> Menu:
        self.categories.append(category)
        return self

def _get_active_company(data) -> str:
    company = data.get_company()
    return company.get("company_ess_reference", "") if company else ""

def _get_active_employee(data) -> str:
    person = data.get_person()
    return person.get("person_ess_reference", "") if person else ""

def _get_active_agreement(data) -> str:
    agreement = data.get_agreement()
    return agreement.get("agreement_ess_reference", "") if agreement else ""


# Rendering functies

def _render_side_panel(store_key: Optional[str], read_logs: Callable[[], str]) -> tuple[str, str]:
    """Geef (title, content) terug voor het rechterpaneel."""
    if store_key == "companies":
        items = session_store.get_companies()
        if not items:
            return "Companies", "[dim]Nog geen companies aangemaakt...[/dim]"
        text = ""
        for c in reversed(items[-10:]):
            text += f"[bold cyan]{c['ess_reference']}[/bold cyan]\n"
            text += f"[grey50]{c['created_at']}[/grey50]\n"
        return "Companies", text.strip()

    elif store_key == "employees":
        items = session_store.get_employees()
        if not items:
            return "Employees", "[dim]Nog geen werknemers aangemaakt...[/dim]"
        text = ""
        for e in reversed(items[-10:]):
            text += f"[bold cyan]{e['ess_reference']}[/bold cyan]\n"
            text += f"[grey50]{e['company']} — {e['created_at']}[/grey50]\n"
        return "Employees", text.strip()

    elif store_key == "agreements":
        items = session_store.get_agreements()
        if not items:
            return "Agreements", "[dim]Nog geen agreements aangemaakt...[/dim]"
        text = ""
        for a in reversed(items[-10:]):
            text += f"[bold cyan]{a['ess_reference']}[/bold cyan]\n"
            text += f"[grey50]{a['type']} — {a['company']} — {a['created_at']}[/grey50]\n"
        return "Agreements", text.strip()

    else:
        return "Historiek", read_logs()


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


def _render_category(cat: MenuCategory) -> tuple[Tree, dict[str, MenuAction]]:
    """Render the expanded tree of a single category using Rich Tree."""
    tree = Tree(f"[bold white]{cat.label}[/bold white]")
    key_map: dict[str, MenuAction] = {}

    for i, item in enumerate(cat.items, start=1):
        key = str(i)
        key_map[key] = item
        label = f"[bold green]\\[{key}][/bold green]  {item.label}"
        if item.description:
            label += f"\n     [dim]{item.description}[/dim]"
        tree.add(label)

    tree.add("[bold yellow]\\[B][/bold yellow]  Terug")
    return tree, key_map


def _render_company_overview(data) -> Optional[Panel]:
    """Bouw een overzichtspaneel van werknemers en agreements voor de actieve company."""
    company = data.get_company()
    if not company:
        return None
    company_ref = company.get("company_ess_reference", "")
    employees = [e for e in session_store.get_employees() if e.get("company") == company_ref]
    agreements = [a for a in session_store.get_agreements() if a.get("company") == company_ref]
    if not employees and not agreements:
        return None

    table = Table(show_header=True, header_style="bold", show_lines=False, box=None, padding=(0, 2))
    table.add_column("Werknemer", style="cyan", no_wrap=True)
    table.add_column("Agreement", style="white", no_wrap=True)
    table.add_column("Type", style="yellow", no_wrap=True)

    employee_refs = {e["ess_reference"] for e in employees}

    for employee in employees:
        person_ref = employee["ess_reference"]
        person_agreements = [a for a in agreements if a.get("person") == person_ref]
        if person_agreements:
            for i, agr in enumerate(person_agreements):
                table.add_row(
                    person_ref if i == 0 else "",
                    agr["ess_reference"],
                    agr["type"],
                )
        else:
            table.add_row(person_ref, "[dim]—[/dim]", "[dim]—[/dim]")

    orphans = [a for a in agreements if not a.get("person") or a.get("person") not in employee_refs]
    for agr in orphans:
        table.add_row("[dim]onbekend[/dim]", agr["ess_reference"], agr["type"])

    return Panel(table, title=f"Overzicht — {company_ref}", style="magenta")


def _draw(menu_panel: Panel, side_title: str, side_content: str, title: str, active_company: str = "", active_employee: str = "", active_agreement: str = "", env: str = "", overview_panel: Optional[Panel] = None) -> None:
    parts = []
    if active_company:
        parts.append(f"[dim]Company:[/dim] [bold cyan]{active_company}[/bold cyan]")
    if active_employee:
        parts.append(f"[dim]Werknemer:[/dim] [bold cyan]{active_employee}[/bold cyan]")
    if active_agreement:
        parts.append(f"[dim]Agreement:[/dim] [bold cyan]{active_agreement}[/bold cyan]")
    active_text = "   |   ".join(parts) if parts else "[dim]Geen actieve sessie[/dim]"

    layout = Layout()
    if overview_panel:
        layout.split_column(
            Layout(Panel(active_text, style="dim"), name="top", size=3),
            Layout(name="middle"),
            Layout(overview_panel, name="overview", size=8),
        )
        layout["middle"].split_row(
            Layout(menu_panel, name="menu"),
            Layout(Panel(side_content, title=side_title, style="blue"), name="side"),
        )
        height = 35
    else:
        layout.split_column(
            Layout(Panel(active_text, style="dim"), name="top", size=3),
            Layout(name="bottom"),
        )
        layout["bottom"].split_row(
            Layout(menu_panel, name="menu"),
            Layout(Panel(side_content, title=side_title, style="blue"), name="side"),
        )
        height = 25

    subtitle = f"version 0.6  |  [bold yellow]env: {env}[/bold yellow]" if env else "version 0.4"
    outer = Panel(layout, title=f"[bold green]{title}[/bold green]", subtitle=subtitle, height=height)
    console.print(outer)

# Runner


def run_menu(menu: Menu, read_logs: Callable[[], str], data) -> None:
    """
    Main loop. Handles two-level navigation:
      - Top level: show all categories, side panel = logs
      - Category level: show expanded tree, side panel = lijst van die categorie
    """
    while True:
        console.clear()
        menu_text, cat_map = _render_top_level(menu)
        side_title, side_content = _render_side_panel(None, read_logs)
        overview_panel = _render_company_overview(data)
        _draw(Panel(menu_text, title="Menu", style="green"), side_title, side_content, menu.title, _get_active_company(data), _get_active_employee(data), _get_active_agreement(data), data.env, overview_panel)
        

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
            cat_tree, action_map = _render_category(selected_cat)
            side_title, side_content = _render_side_panel(selected_cat.store_key, read_logs)
            _draw(Panel(cat_tree, title=f"Menu › {selected_cat.label}", style="green"), side_title, side_content, menu.title, _get_active_company(data), _get_active_employee(data), _get_active_agreement(data), data.env)

            sub_choice = console.input("\n[green]Selecteer een optie: [/green]").strip().lower()

            if sub_choice == "b":
                break

            if sub_choice not in action_map:
                console.input("[red]Ongeldige keuze.[/red] Druk op Enter...")
                continue

            action_item = action_map[sub_choice]
            console.clear()
            try:
                result = action_item.action()
                if action_item.result_display and result:
                    action_item.result_display(result)
            except Exception as e:
                console.print(f"\n[bold red]Fout bij '{action_item.label}': {e}[/bold red]")

            console.input("\n[dim]Druk op Enter om terug te gaan...[/dim]")

