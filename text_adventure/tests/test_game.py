"""Tests for the game loop."""

import pytest
from unittest.mock import patch, call
from io import StringIO


def test_game_loop_exists():
    from text_adventure.game import game_loop
    assert callable(game_loop)


def test_game_loop_responds_to_input():
    from text_adventure.game import game_loop
    
    input_source = StringIO("test command\nquit\n")
    output_dest = StringIO()
    
    game_loop(input_source=input_source, output_dest=output_dest)
    
    output = output_dest.getvalue()
    assert "(response not implemented)" in output


def test_game_loop_continues_until_quit():
    from text_adventure.game import game_loop
    
    input_source = StringIO("first\nsecond\nthird\nquit\n")
    output_dest = StringIO()
    
    game_loop(input_source=input_source, output_dest=output_dest)
    
    output = output_dest.getvalue()
    assert output.count("(response not implemented)") == 3


def test_game_loop_handles_exit_command():
    from text_adventure.game import game_loop
    
    input_source = StringIO("exit\n")
    output_dest = StringIO()
    
    with pytest.raises(SystemExit):
        game_loop(input_source=input_source, output_dest=output_dest)