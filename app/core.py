from app.logger import logger


def get_meteorite_count(meteorites: list) -> int:
    """Get the length of the meteorite data."""
    return len(meteorites)

def get_largest_meteorites(meteorites: list) -> list:
    """Get the largest meteorite(s) from the data."""
    largest = []
    max_mass = None

    for meteorite in meteorites:
        try:
            mass = float(meteorite.get("mass"))
        except (TypeError, ValueError):
            continue

        if mass < 0:
            logger.warning(f"Negative mass found for meteorite: {meteorite.get('name', 'Unknown')}")
            continue
        if max_mass is None or mass > max_mass:
            largest = [meteorite]
            max_mass = mass
        elif mass == max_mass:
            largest.append(meteorite)

    return largest

def get_most_frequent_years(meteorites: list) -> list:
    """Get the most frequent year(s) for meteorite falls."""
    year_counts = {}
    
    for meteorite in meteorites:
        year = meteorite.get("year")
        if isinstance(year, str) and year:
            year = year[:4]
            year_counts[year] = year_counts.get(year, 0) + 1

    if not year_counts:
        logger.warning("No usable year data found")
        return []

    max_count = max(year_counts.values())
    return [year for year, count in year_counts.items() if count == max_count]