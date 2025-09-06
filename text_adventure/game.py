"""Main game loop."""

from text_adventure.io import game_input, game_output
from text_adventure.grammar import parse_command
from text_adventure.grammar.parser import parse_command_structure
from text_adventure.grammar.handler_registry import execute_command


def game_loop(input_source=None, output_dest=None):
    game_state = {}
    
    while True:
        user_input = game_input("> ", source=input_source)
        
        if user_input.lower() == "quit":
            break
        
        # Handle exit command with old interface for backward compatibility
        handler = parse_command(user_input)
        if handler:
            handler()
            continue
            
        # Use new grammar system for other commands
        parsed_command = parse_command_structure(user_input)
        if parsed_command:
            result = execute_command(parsed_command, game_state)
            if result:
                # If it's an unknown command from the handler registry, use old message for backward compatibility
                if "don't understand" in result:
                    game_output("(response not implemented)", destination=output_dest)
                else:
                    game_output(result, destination=output_dest)
        else:
            game_output("(response not implemented)", destination=output_dest)