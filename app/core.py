def get_meteorite_count(data: list) -> int:
    """Get the length of the meteorite data."""
    return len(data)

def get_largest_meteorites(meteorites: list) -> list:
    """Get the largest meteorite(s) from the data."""
    largest_meteorites = []
    max_mass = 0

    for meteorite in meteorites:
        mass = meteorite.get("mass")
        
        if mass is None or mass == "":
            continue

        mass = float(mass)

        if mass > max_mass:
            largest_meteorites = [meteorite]
            max_mass = mass
        elif mass == max_mass:
            largest_meteorites.append(meteorite)

    return largest_meteorites

def get_most_frequent_years(meteorites: list) -> list:
    year_count = {}
    most_frequent_years = []
    for meteorite in meteorites:
        year = meteorite.get("year")

        if year is None or year == "":
            continue

        year = year[:4]
        year_count[year] = year_count.get(year, 0) + 1

    max_count = max(year_count.values())

    for year, count in year_count.items():
        if count == max_count:
            most_frequent_years.append(year)

    return most_frequent_years