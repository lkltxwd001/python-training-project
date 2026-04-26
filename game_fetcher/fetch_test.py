from unittest import result

import requests
from dotenv import load_dotenv
import os

load_dotenv()

def fetch_games(page=1, page_size=5):
    API_KEY = os.getenv("API_KEY")

    if not API_KEY:
        raise ValueError("Not found API_KEY, please check .env file")

    url = "https://api.rawg.io/api/games"

    params = {
        "key" : API_KEY,
        "page" : 1,
        "page_size" : 5
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status() # 状态码不是200时抛出异常
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Ask Failed: {e}")
        return None

if __name__ == "__main__":
    result = fetch_games(page=1, page_size=5)
    if result:
        print(f"Status Code: 200")
        print(f"{result.get('count', 0)} Games")
        print("First 5 Games: ")
        for game in result.get('results', []):
            print(f"  - {game['name']}")
    else:
        print("Request Failed")