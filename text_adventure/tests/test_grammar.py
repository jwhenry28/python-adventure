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


def test_parse_command_structure_different_verb():
    from text_adventure.grammar.parser import parse_command_structure
    
    result = parse_command_structure("use torch")
    assert result['prsa'] == 'use'
    assert result['prso'] == 'torch'
    assert result['prsi'] is None


def test_parse_command_structure_with_indirect_object():
    from text_adventure.grammar.parser import parse_command_structure
    
    result = parse_command_structure("give sword to merchant")
    assert result['prsa'] == 'give'
    assert result['prso'] == 'sword'
    assert result['prsi'] == 'merchant'


def test_parse_command_structure_synonym_mapping():
    from text_adventure.grammar.parser import parse_command_structure
    
    result = parse_command_structure("walk north")
    assert result['prsa'] == 'go'
    assert result['prso'] == 'north'
    assert result['prsi'] is None


def test_execute_command_calls_handler():
    from text_adventure.grammar.handler_registry import execute_command
    
    parsed_command = {'prsa': 'go', 'prso': 'north', 'prsi': None}
    game_state = {}
    
    result = execute_command(parsed_command, game_state)
    assert result is not None


def test_execute_command_unknown_handler():
    from text_adventure.grammar.handler_registry import execute_command
    
    parsed_command = {'prsa': 'unknown', 'prso': 'something', 'prsi': None}
    game_state = {}
    
    result = execute_command(parsed_command, game_state)
    assert "don't understand" in result


def test_go_handler_import():
    from text_adventure.grammar.handlers.go_handler import handle_go
    
    result = handle_go('north', None, {})
    assert result is not None


def test_talk_handler_import():
    from text_adventure.grammar.handlers.talk_handler import handle_talk
    
    result = handle_talk('troll', None, {})
    assert result is not None


def test_use_handler_import():
    from text_adventure.grammar.handlers.use_handler import handle_use
    
    result = handle_use('torch', None, {})
    assert result is not None


def test_execute_command_calls_talk_handler():
    from text_adventure.grammar.handler_registry import execute_command
    
    parsed_command = {'prsa': 'talk', 'prso': 'troll', 'prsi': None}
    game_state = {}
    
    result = execute_command(parsed_command, game_state)
    assert "talk handler not implemented" in result


def test_execute_command_calls_use_handler():
    from text_adventure.grammar.handler_registry import execute_command
    
    parsed_command = {'prsa': 'use', 'prso': 'torch', 'prsi': None}
    game_state = {}
    
    result = execute_command(parsed_command, game_state)
    assert "use handler not implemented" in result