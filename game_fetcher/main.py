# from fetch_test import fetch_games
from fetch_local import load_games_from_file

def main():
    # data = fetch_games(page=1, page_size=5)
    data = load_games_from_file("games_data.json")
    if data:
        games = data.get('results', [])
        print(f"Successfully fetched {len(games)} games")
        print("\nGame List")
        for i, game in enumerate(games, 1):
            print(f"{i}. {game['name']} (Score: {game.get('rating', 'None')})")
    else:
        print("No games found")

if __name__ == "__main__":
    main()