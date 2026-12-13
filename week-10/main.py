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

def main():
    data = fetch_pokemon("pikachoo")
    if data:
        print(data.keys())
        print(data["name"], data["id"])

if __name__ == "__main__":
    main()