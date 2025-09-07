"""Main game loop with enhanced UI support."""

from .ui.enhanced_game import enhanced_game_loop
from .game_io import game_input, game_output
from .grammar import parse_command
from .grammar.parser import parse_command_structure
from .grammar.handler_registry import execute_command


def game_loop(input_source=None, output_dest=None, use_ui=True):
    """Game loop that supports both enhanced UI and traditional text modes.
    
    Args:
        input_source: Optional input source for testing or file input
        output_dest: Optional output destination for testing or file output  
        use_ui: Whether to use the enhanced terminal UI (default: True)
    """
    if use_ui:
        return enhanced_game_loop(use_ui=use_ui, input_source=input_source, output_dest=output_dest)
    else:
        # Fallback to original implementation for backward compatibility
        return _legacy_game_loop(input_source=input_source, output_dest=output_dest)


def _legacy_game_loop(input_source=None, output_dest=None):
    """Original game loop implementation for backward compatibility."""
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