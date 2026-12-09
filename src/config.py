import json
import os

from src.types import State

STATE_FILE = "state.json"


def display_ascii_art() -> None:
    WHITE = "\033[97m"
    RESET = "\033[0m"

    art = r"""
___________________  _________
\__    ___/  _____/ /   _____/
  |    | /   \  ___ \_____  \ 
  |    | \    \_\  \/        \
  |____|  \______  /_______  /
                 \/        \/
    """

    print(WHITE + art + RESET)


def load_state(STATE_FILE: str) -> State:
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    else:
        apiID = int(input("Enter your API ID: "))
        apiHash = input("Enter your API Hash: ")
        phone = input("Enter your phone number: ")

    return State(
        api_id=apiID,
        api_hash=apiHash,
        phone=phone,
        channels={},
        scrape_media=True,
    )


def save_state(state: State, STATE_FILE: str) -> None:
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)
