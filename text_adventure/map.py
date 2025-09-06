"""Map system for the text adventure game."""

import json


class Map:
    def __init__(self):
        self._areas = {}
    
    def get_areas(self):
        return list(self._areas.keys())
    
    def add_area(self, name, area_data):
        self._areas[name] = area_data
    
    def get_area(self, name):
        return self._areas.get(name)
    
    def loadFromJSON(self, file_path):
        with open(file_path, 'r') as f:
            data = json.load(f)
            self._areas = data
    
    def saveToJSON(self, file_path):
        with open(file_path, 'w') as f:
            json.dump(self._areas, f, indent=2)
    
    def validate(self):
        # Check that all connections point to existing areas
        for area_name, area_data in self._areas.items():
            if 'connections' in area_data:
                for direction, target_area in area_data['connections'].items():
                    if target_area not in self._areas:
                        return False
        return True
    
    def can_move(self, from_area, direction):
        area_data = self._areas.get(from_area)
        if area_data is None:
            return False
        
        connections = area_data.get('connections', {})
        return direction in connections
    
    def get_destination(self, from_area, direction):
        area_data = self._areas.get(from_area)
        if area_data is None:
            return None
        
        connections = area_data.get('connections', {})
        return connections.get(direction)