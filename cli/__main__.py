from pathlib import Path
import logging
import datetime
import typer
from importlib import import_module
from cli import __app_name__, cli

# Ensure logs directory exists in the repository root and use a timestamped filename
logs_dir = Path(__file__).resolve().parents[1] / 'logs'
logs_dir.mkdir(parents=True, exist_ok=True)
timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
log_file = logs_dir / f"cli_{timestamp}.log"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    filename=str(log_file),
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    cli.app(prog_name=__app_name__)

if __name__ == "__main__":
    main()