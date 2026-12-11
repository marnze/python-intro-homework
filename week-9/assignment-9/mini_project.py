import os
import requests

def print_country(country):
    print(f"{country['name']} - Capital: {country['capital']} | " 
          f"Region: {country['region']} | Population: {country['population']:,}")

def get_capital(country):
    capitals = country.get("capitals") or []
    if not capitals:
        return "N/A"
    for capital in capitals:
        if capital.get("attributes", {}).get("primary"):
            return capital.get("name", "N/A")
    return capitals[0].get("name", "N/A")

def fetch_all_countries():
    API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not API_KEY:
        print("Error: The RESTCOUNTRIES_API_KEY environment variable is not set.")
        return []

    url = "https://api.restcountries.com/countries/v5"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    params = {
        "response_fields": "names.common,capitals,region,population",
        "limit": 100
    }

    all_countries = []
    offset = 0
    more = True

    while more:
        params["offset"] = offset

        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            return []

        try:
            data = response.json()["data"]
        except (ValueError, KeyError):
            print("Error: The API response was not in the expected format.")
            return []

        for country in data.get("objects", []):
            all_countries.append({
                "name": country.get("names", {}).get("common", "Unknown"),
                "capital": get_capital(country),
                "region": country.get("region") or "N/A",
                "population": country.get("population") or 0,
            })

        more = data.get("meta", {}).get("more", False)
        offset += 100

    return all_countries        

def search_by_name(countries):
    term = input("Search: ").strip().lower()
    if not term:
        print("Please enter a search term.")
        return
    matches = [c for c in countries if term in c["name"].lower()]
    if not matches:
        print(f"No countries found matching '{term}'.")
        return
    for country in matches:
        print_country(country)

def filter_by_region(countries):
    region = input("Region: ").strip().lower()

    if not region:
        print("Please enter a region.")
        return
    
    matches = [c for c in countries if c["region"].lower() == region]

    if not matches:
        regions = sorted({c["region"] for c in countries if c["region"] != "N/A"})
        print(f"No countries found in '{region}'. Available regions: {', '.join(regions)}")
        return
    
    matches.sort(key=lambda c: c["population"], reverse=True)
    for country in matches:
        print_country(country)

def main():
    countries = fetch_all_countries()
    if not countries:
        print("Could not load country data. Exiting")
        return 1
    print(f"Loaded {len(countries)} countries.\n")

    while True:
        print("=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
        print()

if __name__ == "__main__":
    main()