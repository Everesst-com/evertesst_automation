import logging
import asyncio
import datetime
import inspect

from pathlib import Path
from cli.cli_data import CliData
from cli.actions import load_config, Create_company, Create_employee, create_structural_agreement, create_occasional_agreement, create_managing_director_agreement
from rich.prompt import Prompt
from rich.console import Console
from rich.theme import Theme

# Ensure logs directory exists in the repository root and use a timestamped filename
logs_dir = Path(__file__).resolve().parents[1] / 'logs'
logs_dir.mkdir(parents=True, exist_ok=True)
timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
log_file = logs_dir / f"cli_{timestamp}.log"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    filename=str(log_file),
    level=logging.DEBUG
)
logger = logging.getLogger(__name__)


async def main_menu():
    data = CliData()
    custom_theme = Theme ( 
        {"info": "bold cyan", "warning": "magenta", "danger": "bold red"}
    )
    console = Console(width=100, theme=custom_theme)
    data.set_console(console)
    await data.Init_client()
    class Menu:
        def __init__(self, title, options):
            self.title = title
            self.options = options

        async def run(self, is_root=False):
            while True:
                console.print(f"\n{self.title}:", justify="center")
                console.print("0. " + ("Exit" if is_root else "Back"))
                options_list = self.options() if callable(self.options) else self.options
                for opt in options_list:
                    console.print(f"{opt['key']}. {opt['text']}")
                choice = Prompt.ask("Enter your choice",default="0")
                if choice == '0':
                    if is_root:
                        console.print("Exiting.", style="info")
                    return

                for opt in options_list:
                    if choice == opt['key']:
                        handler = opt.get('handler')
                        if isinstance(handler, Menu):
                            await handler.run(is_root=False)
                        elif callable(handler):
                            try:
                                result = handler()
                            except TypeError:
                                # handler may be an async function expecting args, call directly
                                result = handler
                            if inspect.isawaitable(result):
                                await result
                        break
                else:
                    console.print("Invalid choice. Please try again.", style="warning")

    # Helper wrappers that gather input at call-time and return awaitables
    def load_config_prompt():
        env = Prompt.ask("Enter environment", choices=["test","test2","test3","test4"], default="test")
        data.env = env
        return load_config(data,env)

    def create_company_prompt():
        name = Prompt.ask("Enter company name or leave blank to generate a random name", default=None)
        return Create_company(data, name)

    def create_employee_prompt():
        employee_prefix = Prompt.ask("Enter employee prefix", default="EMP")
        if not employee_prefix:
            console.print("Employee prefix is required.", style="danger")
            return None
        return Create_employee(data, prefix=employee_prefix)
    
    def create_structural_agreement_prompt():
        prefix = Prompt.ask("Enter agreement prefix", default="AGR")
        if not prefix:
            console.print("Agreement prefix is required.", style="danger")
            return None
        
        start_date = Prompt.ask(f"Enter agreement start date (YYYY-MM-DD) or leave blank for default", default=data.global_start_date)
        finalization_group = Prompt.ask(f"Enter finalization group (e.g., 'standard', 'test_group') or leave blank", default=data.finalization_group)
        joint_committee = Prompt.ask("Enter joint committee (e.g., '100', '336') or leave blank", default="200")
        nature_of_work = Prompt.ask(f"Enter nature of work (e.g., 'WHITE_COLLAR', 'BLUE_COLLAR') or leave blank", default=data.nature_of_work)
        
        return create_structural_agreement(data, 
            prefix=prefix,
            start_date=start_date, 
            finalization_group=finalization_group, 
            joint_committee=joint_committee,
            nature_of_work=nature_of_work)

    def create_occasional_agreement_prompt():
        prefix = Prompt.ask("Enter agreement prefix (e.g., 'FLX')", default="FLX")
        if not prefix:
            print("Agreement prefix is required.")
            return None
        start_date = Prompt.ask(f"Enter agreement start date (YYYY-MM-DD) or leave blank for default", default=data.global_start_date)
        finalization_group = Prompt.ask(f"Enter finalization group (e.g., 'standard', 'test_group') or leave blank", default=data.finalization_group)
        nature_of_work = Prompt.ask(f"Enter nature of work (e.g., 'WHITE_COLLAR', 'BLUE_COLLAR') or leave blank", default=data.nature_of_work)
        end_date = Prompt.ask("Enter agreement end date (YYYY-MM-DD)")
        if not end_date:
            console.print("End date is required for occasional agreements.", style="danger")
            return None
        
        return create_occasional_agreement(data, 
            prefix=prefix,
            start_date=start_date,
            finalization_group=finalization_group,
            nature_of_work=nature_of_work,
            end_date=end_date)
    
    def create_md_prompt():
        prefix = Prompt.ask("Enter agreement prefix (e.g., 'FLX')", default="FLX")
        if not prefix:
            print("Agreement prefix is required.")
            return None
        start_date = Prompt.ask(f"Enter agreement start date (YYYY-MM-DD) or leave blank for default", default=data.global_start_date)
        finalization_group = Prompt.ask(f"Enter finalization group (e.g., 'standard', 'test_group') or leave blank", default=data.finalization_group)
        return create_managing_director_agreement(data,
            prefix=prefix,
            start_date=start_date,
            finalization_group=finalization_group)

    # Build submenus
    agreement_menu = Menu("agreement Menu", [
        {"key": "1", "text": "Create structural agreement", "handler": create_structural_agreement_prompt},
        {"key": "2", "text": "Create occasional agreement", "handler": create_occasional_agreement_prompt},
        {"key": "3", "text": "Create managing director agreement", "handler": create_md_prompt},
    ])

    # Root menu options: include Employee menu only after a company exists
    def root_options():
        opts = [
            {"key": "1", "text": "Load Configuration", "handler": load_config_prompt},
            {"key": "2", "text": "Create or load company", "handler": create_company_prompt},
            {"key": "3", "text": "Load agreement", "handler": None},
        ]
        if data.get_company():
            opts = [{"key": "1", "text": f"Create employee for company {data.get_company()['company_ess_reference']}", "handler": create_employee_prompt}]
        if data.get_person():
            #opts.append({"key": "4", "text": f"Agreement menu for {data.get_person()['name']}", "handler": agreement_menu})
            opts = [{"key": "1", "text": f"Agreement menu for {data.get_person()['person_ess_reference']}", "handler": agreement_menu}]
        return opts

    root_menu = Menu("Main Menu", root_options)

    await root_menu.run(is_root=True)

if __name__ == "__main__":
    asyncio.run(main_menu())