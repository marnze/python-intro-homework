import requests
import os
import matplotlib.pyplot as plt


BASE_URL = "https://pokeapi.co/api/v2/pokemon/"
CHART_FOLDER = "charts"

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

def plot_stats(pokemon):
    labels = list(pokemon["stats"].keys())
    values = list(pokemon["stats"].values())

    os.makedirs(CHART_FOLDER, exist_ok=True)
    path = os.path.join(CHART_FOLDER, f"{pokemon['name']}_stats.png")

    plt.figure()
    plt.bar(labels, values)
    plt.xlabel("Stat")
    plt.ylabel("Base stat value")
    plt.title(f"What are {pokemon['name'].title()}'s strongest and weakest stats?")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
    return path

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
            pokemon = process_pokemon(data)
            display_pokemon(pokemon)
            chart_path = plot_stats(pokemon)
            print(f"Chart saved to {chart_path}")

if __name__ == "__main__":
    main()
