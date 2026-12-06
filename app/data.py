import json
from urllib.request import urlopen

from pathlib import Path


def load_data_from_url(url: str, timeout: int = 30) -> list:
    """Load JSON data from a given URL with a specified timeout."""
    with urlopen(url, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"Error fetching data: HTTP {response.status}")

        data = json.loads(response.read().decode("utf-8"))

    return data

def load_data_from_file(file_path: Path) -> list:
    """Load JSON data from a local file."""
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    return data