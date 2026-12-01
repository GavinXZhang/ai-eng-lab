import argparse
import json

import requests

API_URL = "https://api.github.com/users/{username}"


def fetch_user(username: str) -> dict:
    response = requests.get(API_URL.format(username=username), timeout=10)
    response.raise_for_status()
    return response.json()


def summarize(data: dict) -> dict:
    return {
        "login": data["login"],
        "name": data.get("name"),
        "public_repos": data.get("public_repos"),
        "followers": data["followers"],
    }


def save_json(data: dict, path: str) -> None:
    with open(path, "w") as file:
        json.dump(data, file, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Save a Github user's profile as JSON")
    parser.add_argument("username")
    parser.add_argument("--out", default="user.json")
    args = parser.parse_args()

    try:
        data = fetch_user(args.username)
    except requests.HTTPError as error:
        print(f"Couldn't get {args.username}: {error}")
        raise SystemExit(1)

    summary = summarize(data)

    save_json(summary, args.out)
    print(f"Saved {summary['login']} to {args.out}")


if __name__ == "__main__":
    main()
