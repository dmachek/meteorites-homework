import json
from urllib.request import urlopen

from app.config import DATASET_URL
from app.logger import logger
from app.core import get_meteorite_count, get_largest_meteorites, get_most_frequent_years

def load_data():
    """Load the meteorite data from the configured source."""
    with urlopen(DATASET_URL) as response:
        if response.status != 200:
            raise RuntimeError(f"Error fetching data: HTTP {response.status}")
        return json.loads(response.read().decode("utf-8"))
    

def main():
    """Main entry point for the application."""
    try:
        data = load_data()
    except Exception:
        logger.exception("Could not load meteorite data")
        return 1
    
    print(f"Q: How many entries are in the dataset?")
    entries_count = get_meteorite_count(data)
    print(f"- The dataset contains: {entries_count} entries.")

    print(f"Q: What is the largest meteorite in the dataset?")
    largest_meteorite = get_largest_meteorites(data)
    print(f"- The largest meteorite(-s): {', '.join([f'{m.get("name", "Unknown")} ({m.get("mass", "Unknown")})' for m in largest_meteorite])}")

    print(f"Q: What are the most frequent years for meteorite falls?")
    most_frequent_years = get_most_frequent_years(data)
    print(f"- The most frequent year(-s): {', '.join(most_frequent_years)}.")

    return 0


