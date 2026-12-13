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

def main():
    pokemon = fetch_many(["pikachu", "charmander", "pikachoo", "bulbasaur"])
    for p in pokemon:
        print(p)

if __name__ == "__main__":
    main()