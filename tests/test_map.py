"""Tests for the Map class."""

import pytest


def test_map_initialization():
    from text_adventure.map import Map
    
    game_map = Map()
    assert game_map.get_areas() == []


def test_add_area():
    from text_adventure.map import Map
    
    game_map = Map()
    game_map.add_area("Forest", {"description": "A dense forest", "connections": {"north": "Cave"}})
    areas = game_map.get_areas()
    assert len(areas) == 1
    assert "Forest" in areas


def test_get_area_data():
    from text_adventure.map import Map
    
    game_map = Map()
    area_data = {"description": "A dense forest", "connections": {"north": "Cave"}}
    game_map.add_area("Forest", area_data)
    
    retrieved_data = game_map.get_area("Forest")
    assert retrieved_data == area_data


def test_load_from_json():
    from text_adventure.map import Map
    import tempfile
    import json
    import os
    
    # Create test JSON data
    test_data = {
        "Forest": {
            "description": "A dense forest",
            "connections": {"north": "Cave"}
        },
        "Cave": {
            "description": "A dark cave",
            "connections": {"south": "Forest"}
        }
    }
    
    # Create temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(test_data, f)
        temp_path = f.name
    
    try:
        game_map = Map()
        game_map.loadFromJSON(temp_path)
        
        areas = game_map.get_areas()
        assert len(areas) == 2
        assert "Forest" in areas
        assert "Cave" in areas
        
        forest_data = game_map.get_area("Forest")
        assert forest_data["description"] == "A dense forest"
        assert forest_data["connections"]["north"] == "Cave"
    finally:
        os.unlink(temp_path)


def test_save_to_json():
    from text_adventure.map import Map
    import tempfile
    import json
    import os
    
    game_map = Map()
    game_map.add_area("Forest", {"description": "A dense forest", "connections": {"north": "Cave"}})
    game_map.add_area("Cave", {"description": "A dark cave", "connections": {"south": "Forest"}})
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        temp_path = f.name
    
    try:
        game_map.saveToJSON(temp_path)
        
        # Verify file was created and contains correct data
        with open(temp_path, 'r') as f:
            saved_data = json.load(f)
        
        assert "Forest" in saved_data
        assert "Cave" in saved_data
        assert saved_data["Forest"]["description"] == "A dense forest"
        assert saved_data["Cave"]["connections"]["south"] == "Forest"
    finally:
        os.unlink(temp_path)


def test_validate_valid_map():
    from text_adventure.map import Map
    
    game_map = Map()
    game_map.add_area("Forest", {"description": "A dense forest", "connections": {"north": "Cave"}})
    game_map.add_area("Cave", {"description": "A dark cave", "connections": {"south": "Forest"}})
    
    assert game_map.validate() == True


def test_validate_invalid_map():
    from text_adventure.map import Map
    
    game_map = Map()
    game_map.add_area("Forest", {"description": "A dense forest", "connections": {"north": "NonexistentArea"}})
    
    assert game_map.validate() == False


def test_can_move():
    from text_adventure.map import Map
    
    game_map = Map()
    game_map.add_area("Forest", {"description": "A dense forest", "connections": {"north": "Cave"}})
    game_map.add_area("Cave", {"description": "A dark cave", "connections": {"south": "Forest"}})
    
    assert game_map.can_move("Forest", "north") == True
    assert game_map.can_move("Forest", "south") == False
    assert game_map.can_move("NonexistentArea", "north") == False


def test_get_destination():
    from text_adventure.map import Map
    
    game_map = Map()
    game_map.add_area("Forest", {"description": "A dense forest", "connections": {"north": "Cave"}})
    game_map.add_area("Cave", {"description": "A dark cave", "connections": {"south": "Forest"}})
    
    assert game_map.get_destination("Forest", "north") == "Cave"
    assert game_map.get_destination("Forest", "south") == None
    assert game_map.get_destination("NonexistentArea", "north") == None


def test_complete_mapping_system_with_sample_map():
    from text_adventure.map import Map
    from text_adventure.world import get_world_instance
    import os
    
    # Load the sample map
    sample_map_path = "maps/sample_map.json"
    assert os.path.exists(sample_map_path), "Sample map file should exist"
    
    # Test direct map loading
    game_map = Map()
    game_map.loadFromJSON(sample_map_path)
    
    # Verify map loaded correctly
    areas = game_map.get_areas()
    assert "Starting Area" in areas
    assert "Forest" in areas
    assert "Village" in areas
    
    # Test validation
    assert game_map.validate() == True
    
    # Test movement validation
    assert game_map.can_move("Starting Area", "north") == True
    assert game_map.can_move("Starting Area", "west") == False
    
    # Test destination getting
    assert game_map.get_destination("Starting Area", "north") == "Forest"
    
    # Test World integration
    world = get_world_instance()
    world_map = world.get_map()
    world_map.loadFromJSON(sample_map_path)
    
    # Test that world map works the same way
    assert world_map.can_move("Forest", "south") == True
    assert world_map.get_destination("Forest", "south") == "Starting Area"