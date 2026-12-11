import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

headers = {"Authorization": f"Bearer {API_KEY}"}
response = requests.get("https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population", headers=headers)

result = response.json()
countries = result["data"]["objects"]

for country in countries[:10]:
    print(country["names"]["common"])