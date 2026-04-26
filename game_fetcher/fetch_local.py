import json
from pathlib import Path

def load_games_from_file(file_path="games_data.json"):
    try:
        if not Path(file_path).exists():
            print(f"File not found: {file_path}")
            return None

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data
    except json.JSONDecodeError as e:
        print(f"JSON Fail: {e}")
        return None
    except Exception as e:
        print(f"Read File Fail: {e}")
        return None


if __name__ == "__main__":
    data = load_games_from_file()
    if data:
        games = data.get('results', [])
        print(f"Successfully fetched {len(games)} games")
        for i, game in enumerate(games, 5):
            print(f"{i}. {game.get['name', 'Not Found']}")