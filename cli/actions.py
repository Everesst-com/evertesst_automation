import asyncio
import logging
from pathlib import Path
from functools import wraps


logger = logging.getLogger(__name__)

class CliData:
    def __init__(self):
        self.client = None
        self.company: dict = {}
            
    def set_client(self, client):
        self.client = client
    
    def get_client(self):
        return self.client

data = CliData()

def async_to_sync(func):
    """Decorator to convert async function to sync for pymenu_cli"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"🚀 Starting {func.__name__}...")
        try:
            result = asyncio.run(func(*args, **kwargs))
            print(f"✅ {func.__name__} completed successfully")
            return result
        except KeyboardInterrupt:
            print("\n⚠️ Operation cancelled by user")
            return None
        except Exception as e:
            print(f"❌ Error in {func.__name__}: {str(e)}")
            logger.exception(f"Error in {func.__name__}")
            return None
    return wrapper

@async_to_sync
async def Load_API_Configuration():
    import resources.sync.fetch_and_generate
    import resources.robot_client
    project_root = Path.cwd()
    spec_dir = project_root / "resources" / "services" / "specs"
    # Check if paths exist
    if not spec_dir.exists():
        print(f"❌ Spec directory not found: {spec_dir}")
        return None
    
    service_dir = project_root / "resources" / "services"
    if not service_dir.exists():
        print(f"❌ Service directory not found: {service_dir}")
        return None
    
    resources.sync.fetch_and_generate.run_fetch_and_generate(env="test", spec_dir=spec_dir, service_dir=service_dir)
    client = await resources.robot_client.init_client(env="test", use_mock=False)
    print("✅ Client initialized successfully")
    data.set_client(client=client)


def run_async(func, *args, **kwargs):
    asyncio.run(func(*args, **kwargs))

action_map = {
    "Load_API_Configuration": Load_API_Configuration,
}