"""Entity model for the text adventure game."""

from typing import List


class Entity:
    def __init__(self, score: int = 0, inventory: List[str] = None):
        self.score = score
        self.inventory = inventory if inventory is not None else []


_player_instance = None


def get_player_instance():
    global _player_instance
    if _player_instance is None:
        _player_instance = Entity()
    return _player_instance