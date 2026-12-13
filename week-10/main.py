import requests

BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

def fetch_pokemon(name):
    url = BASE_URL + name.lower().strip()
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Could not fetch '{name}': {e}")
        return None
    return response.json()

def process_pokemon(data):
    types = [entry["type"]["name"] for entry in data.get("types", [])]
    stats = {entry["stat"]["name"]: entry["base_stat"] for entry in data.get("stats", [])}

    return {
        "name": data.get("name", "unknown"),
        "id": data.get("id"),
        "types": types,
        "stats": stats,
    }

def fetch_many(names):
    results = []
    for name in names:
        data = fetch_pokemon(name)
        if data:
            results.append(process_pokemon(data))
    return results

def display_pokemon(pokemon):
    print()
    print(f"#{pokemon['id']} {pokemon['name'].title()}")
    print(f"Type: {', '.join(pokemon['types']).title()}")
    print("Stats:")
    for stat_name, value in pokemon["stats"].items():
        print(f"  {stat_name:<16} {value}")
    print()

def main():
    print("Pokemon Lookup - type a name, or 'quit' to exit")
    while True:
        name = input("Pokemon name: ").strip()

        if name.lower() == "quit":
            print("Goodbye")
            break
        if not name:
            print("Please enter a name")
            continue

        data = fetch_pokemon(name)
        if data:
            display_pokemon(process_pokemon(data))

if __name__ == "__main__":
    main()