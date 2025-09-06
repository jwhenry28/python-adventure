"""Tests for the World model."""

import pytest


def test_world_exists():
    from text_adventure.world import World
    assert World is not None


def test_world_init_default():
    from text_adventure.world import World
    
    world = World()
    assert world.get_current_area() == "Starting Area"


def test_world_set_current_area():
    from text_adventure.world import World
    
    world = World()
    world.set_current_area("Mountain")
    assert world.get_current_area() == "Mountain"


def test_get_world_instance():
    from text_adventure.world import get_world_instance
    
    world = get_world_instance()
    assert world is not None
    assert world.get_current_area() == "Starting Area"


def test_world_instance_is_singleton():
    from text_adventure.world import get_world_instance
    
    world1 = get_world_instance()
    world2 = get_world_instance()
    assert world1 is world2


def test_world_has_map():
    from text_adventure.world import World
    
    world = World()
    assert world.get_map() is not None