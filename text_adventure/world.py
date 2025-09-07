"""World model for the text adventure game."""

from .map import Map
from .entity import get_player_instance


class World:
    def __init__(self, current_area="Starting Area"):
        self._current_area = current_area
        self.player = get_player_instance()
    
    def get_current_area(self):
        return self._current_area
    
    def set_current_area(self, area):
        self._current_area = area
    
    def get_map(self):
        if not hasattr(self, '_map'):
            self._map = Map()
        return self._map


_world_instance = None


def get_world_instance():
    global _world_instance
    if _world_instance is None:
        _world_instance = World()
    return _world_instance