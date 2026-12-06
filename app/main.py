from collections.abc import Callable
from typing import Any

from app.config import DATASET_URL, TIMEOUT, FILE_PATH
from app.core import (
    get_largest_meteorites,
    get_meteorite_count,
    get_most_frequent_years,
)
from app.data import load_data_from_url, load_data_from_file
from app.logger import logger

def format_largest_meteorites(meteorites: list) -> str:
    return ", ".join(
        f"{item.get('name', 'Unknown')} ({item.get('mass', 'Unknown')})"
        for item in meteorites
    )


def format_years(years: list[str]) -> str:
    return ", ".join(years) if years else "No year data found"


REPORT = [
    ("How many entries are in the dataset?", "The dataset contains: {answer}", get_meteorite_count, str),
    ("What is the largest meteorite in the dataset?", "The largest meteorite(-s): {answer}", get_largest_meteorites, format_largest_meteorites),
    ("What are the most frequent years for meteorite falls?", "The most frequent year(-s): {answer}", get_most_frequent_years, format_years),
]


def main() -> int:
    """Main entry point for the application."""
    try:
        # meteorites = load_data_from_url(DATASET_URL, TIMEOUT)
        meteorites = load_data_from_file(FILE_PATH)
    except Exception:
        logger.exception("Could not load meteorite data")
        return 1

    for question, response, process, formatter in REPORT:
        answer = formatter(process(meteorites))
        print(f"Q: {question}")
        print(f"- {response.format(answer=answer)}")

    return 0
