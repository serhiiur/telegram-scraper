from typing import TypedDict


class State(TypedDict):
    api_id: int
    api_hash: str
    phone: str
    channels: dict[str, int]
    scrape_media: bool
