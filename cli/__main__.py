import logging
import asyncio
import datetime
import inspect

from functools import partial
from pathlib import Path
from cli.cli_data import CliData
from cli.actions import load_config, Create_company, Create_employee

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
    await data.Init_client()
    class Menu:
        def __init__(self, title, options):
            self.title = title
            self.options = options

        async def run(self, is_root=False):
            while True:
                print(f"\n{self.title}:")
                print("0. " + ("Exit" if is_root else "Back"))
                options_list = self.options() if callable(self.options) else self.options
                for opt in options_list:
                    print(f"{opt['key']}. {opt['text']}")
                choice = input("Enter your choice: ")
                if choice == '0':
                    if is_root:
                        print("Exiting.")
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
                    print("Invalid choice. Please try again.")

    # Helper wrappers that gather input at call-time and return awaitables
    def load_config_prompt():
        env = input("Enter environment (e.g., 'test', 'test2'): ")
        data.env = env
        return load_config(env)

    def create_company_prompt():
        name = input("Enter company name or leave blank to generate a random name: ")
        return Create_company(data, name)

    def create_employee_prompt():
        employee_name = input("Enter employee name: ")
        print(f"Creating employee with name: {employee_name}")
        return Create_employee(data, employee_name)

    # Build submenus
    agreement_menu = Menu("agreement Menu", [
        {"key": "1", "text": "Create structural agreement", "handler": None},
        {"key": "2", "text": "Create occasional agreement", "handler": None},
        {"key": "3", "text": "Create managing director agreement", "handler": None},
    ])

    employee_menu = Menu("Employee Menu", [
        {"key": "1", "text": "Create employee", "handler": create_employee_prompt},
    ])

    # Root menu options: include Employee menu only after a company exists
    def root_options():
        opts = [
            {"key": "1", "text": "Load Configuration", "handler": load_config_prompt},
            {"key": "2", "text": "Create or load company", "handler": create_company_prompt},
        ]
        if data.get_company():
            opts = [{"key": "1", "text": f"Create or load employee for company {data.get_company()['company_ess_reference']}", "handler": create_employee_prompt}]
        if data.get_person():
            #opts.append({"key": "4", "text": f"Agreement menu for {data.get_person()['name']}", "handler": agreement_menu})
            opts = [{"key": "1", "text": f"Agreement menu for {data.get_person()['person_ess_reference']}", "handler": agreement_menu}]
        return opts

    root_menu = Menu("Main Menu", root_options)

    await root_menu.run(is_root=True)

if __name__ == "__main__":
    asyncio.run(main_menu())