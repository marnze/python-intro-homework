# Pokemon Lookup CLI

A tool that looks up Pokemon and displays their Pokedex number, type, and base stats.

## API

This project uses [PokeAPI](https://pokeapi.co/), a free Pokemon database that requires no API key.
Each Pokemon is fetched with a separate request to `https://pokeapi.co/api/v2/pokemon/{name}`

## Installation

1. Clone this repo
2. Install the required package:
   ```
   pip install -r requirements.txt
   ```

## How to run

```
python main.py
```

## How it works

The program asks you for a Pokemon name and shows its Pokedex number, type(s), and base stats.
You can keep looking up more Pokemon until you type `quit`.

- Names are not case-sensitive (`Pikachu`, `PIKACHU`, `pikachu` all work).
- You can also enter a Pokedex number instead of the Pokemon's name, like `25`.
- If the name is misspelled or the API can't be reached, the programs displays an error message and asks for the name again instead of crashing.
- Pressing Enter without typing a name asks you to enter one.
- After each lookup, the program saves a bar chart of that Pokemon's base stats to the `charts/` folder.

## Extention Track

Option A - Visualization

![Pikachu's base stats](charts/pikachu_stats.png)

This chart answers the question: what are a Pokémon's strongest and weakest stats? For Pikachu, 
Speed (90) is by far its highest stat, while HP (35) and Defense (40) are its lowest. 
The main takeaway is that Pikachu is built to move fast and strike first but can't take many hits. 
I chose a bar chart because each stat is a separate category with a single number, and bars of different heights make it easy to compare them at a glance.

## Video Demo

https://www.loom.com/share/74250a24b1634fff882af3650965e546
