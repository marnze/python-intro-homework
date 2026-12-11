import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

headers = {"Authorization": f"Bearer {API_KEY}"}
try:
    response = requests.get("https://thisurldoesnotexist.example.com", headers=headers)
    if response.status_code != 200:
        print(f"Error: Server returned status code {response.status_code} instead of 200")
    else:
        data = response.json()
except requests.exceptions.RequestException as e:
    print("Error: Could not reach the server. Check your connection and try again.")