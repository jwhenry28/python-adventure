"""Tests for the IO wrapper functions."""

import sys
from io import StringIO
import pytest

# Test that game_input is defined
def test_game_input_exists():
    from text_adventure.game_io import game_input
    assert callable(game_input)


# Test that game_output is defined
def test_game_output_exists():
    from text_adventure.game_io import game_output
    assert callable(game_output)


# Test game_input with default stdin
def test_game_input_default():
    from text_adventure.game_io import game_input
    from unittest.mock import patch
    
    with patch('builtins.input', return_value='test input'):
        result = game_input("Enter: ")
        assert result == 'test input'


# Test game_input with string source
def test_game_input_with_string_source():
    from text_adventure.game_io import game_input
    
    result = game_input("Enter: ", source="test string")
    assert result == "test string"


# Test game_input with file-like object
def test_game_input_with_file_source():
    from text_adventure.game_io import game_input
    
    mock_file = StringIO("line from file\nanother line")
    result = game_input("Enter: ", source=mock_file)
    assert result == "line from file"


# Test game_output with default stdout
def test_game_output_default(capsys):
    from text_adventure.game_io import game_output
    
    game_output("test output")
    captured = capsys.readouterr()
    assert "test output" in captured.out
    assert "Starting Area" in captured.out


# Test game_output with alternative destination
def test_game_output_with_destination():
    from text_adventure.game_io import game_output
    
    mock_file = StringIO()
    game_output("test output", destination=mock_file)
    output = mock_file.getvalue()
    assert "test output" in output
    assert "Starting Area" in output


# Test game_output with custom end parameter
def test_game_output_with_custom_end():
    from text_adventure.game_io import game_output
    
    mock_file = StringIO()
    game_output("test", destination=mock_file, end="")
    game_output("output", destination=mock_file, end="")
    output = mock_file.getvalue()
    assert "test" in output
    assert "output" in output
    assert "Starting Area" in output


def test_game_output_with_world():
    from text_adventure.game_io import game_output
    from text_adventure.world import World
    
    world = World("Forest")
    mock_file = StringIO()
    game_output("You look around.", destination=mock_file, world=world)
    output = mock_file.getvalue()
    assert "You look around." in output
    assert "Forest" in output


def test_game_output_automatically_includes_world():
    from text_adventure.game_io import game_output
    from text_adventure.world import get_world_instance
    
    world = get_world_instance()
    world.set_current_area("Cave")
    
    mock_file = StringIO()
    game_output("It's dark here.", destination=mock_file)
    output = mock_file.getvalue()
    assert "It's dark here." in output
    assert "Cave" in output