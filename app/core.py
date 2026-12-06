def get_meteorite_count(meteorites: list) -> int:
    """Get the length of the meteorite data."""
    return len(meteorites)

def get_largest_meteorites(meteorites: list) -> list:
    """Get the largest meteorite(s) from the data."""
    largest_meteorites = []
    max_mass = 0

    for meteorite in meteorites:
        mass = meteorite.get("mass")
        
        if not mass:
            continue

        mass = float(mass)

        if mass > max_mass:
            largest_meteorites = [meteorite]
            max_mass = mass
        elif mass == max_mass:
            largest_meteorites.append(meteorite)

    return largest_meteorites

def get_most_frequent_years(meteorites: list) -> list:
    """Get the most frequent year(s) for meteorite falls."""
    year_counts = {}
    
    for meteorite in meteorites:
        year = meteorite.get("year")
        if isinstance(year, str) and year:
            year = year[:4]
            year_counts[year] = year_counts.get(year, 0) + 1

    max_count = max(year_counts.values())

    return [year for year, count in year_counts.items() if count == max_count]