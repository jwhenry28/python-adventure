"""Tests for the grammar system."""

import pytest


def test_parse_command_returns_exit_handler_for_exit():
    from text_adventure.grammar import parse_command
    
    handler = parse_command("exit")
    assert handler is not None
    assert callable(handler)


def test_exit_handler_terminates_program():
    from text_adventure.grammar import parse_command
    
    handler = parse_command("exit")
    
    with pytest.raises(SystemExit):
        handler()


def test_parse_command_handles_case_and_whitespace():
    from text_adventure.grammar import parse_command
    
    handler1 = parse_command("EXIT")
    handler2 = parse_command("  exit  ")
    
    assert handler1 is not None
    assert handler2 is not None
    assert callable(handler1)
    assert callable(handler2)


def test_parse_command_returns_none_for_unknown_command():
    from text_adventure.grammar import parse_command
    
    handler = parse_command("unknown")
    assert handler is None


def test_parse_command_structure_simple_verb():
    from text_adventure.grammar.parser import parse_command_structure
    
    result = parse_command_structure("go north")
    assert result['prsa'] == 'go'
    assert result['prso'] == 'north'
    assert result['prsi'] is None