"""Modern target skeleton (WU2) — Item value object."""
from dataclasses import dataclass


@dataclass
class Item:
    name: str
    sell_in: int
    quality: int
