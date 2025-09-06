"""Enhanced game loop that supports both UI and traditional modes."""

from text_adventure.grammar import parse_command
from text_adventure.grammar.parser import parse_command_structure
from text_adventure.grammar.handler_registry import execute_command
from text_adventure.world import get_world_instance
from .enhanced_io import get_enhanced_io


def enhanced_game_loop(use_ui=True, input_source=None, output_dest=None):
    """Enhanced game loop with UI support."""
    game_state = {}
    io = get_enhanced_io()
    world = get_world_instance()
    io.set_world_reference(world)
    
    # Try to initialize UI if requested
    ui_available = False
    if use_ui:
        ui_available = io.initialize_ui()
    
    if ui_available:
        # Run in UI mode
        return _run_ui_mode(game_state, io, world)
    else:
        # Run in traditional mode
        return _run_traditional_mode(game_state, input_source, output_dest, io, world)


def _run_ui_mode(game_state, io, world):
    """Run the game in UI mode."""
    
    def process_command(user_input: str) -> str:
        """Process a single command and return the response."""
        if user_input.lower() == "quit":
            io.ui.stop()
            return "Goodbye!"
        
        # Handle exit command with old interface for backward compatibility  
        handler = parse_command(user_input)
        if handler:
            # Capture output from handler
            import io as system_io
            from contextlib import redirect_stdout
            
            output_buffer = system_io.StringIO()
            try:
                with redirect_stdout(output_buffer):
                    handler()
                response = output_buffer.getvalue().strip()
                if not response:
                    response = "(command executed)"
            except Exception as e:
                response = f"Error: {str(e)}"
            
            return response
        
        # Use new grammar system for other commands
        parsed_command = parse_command_structure(user_input)
        if parsed_command:
            result = execute_command(parsed_command, game_state)
            if result:
                return result
            else:
                return "(response not implemented)"
        else:
            return "(response not implemented)"
    
    # Run the UI loop
    try:
        io.run_ui_loop(process_command)
    except KeyboardInterrupt:
        pass
    finally:
        io.cleanup()


def _run_traditional_mode(game_state, input_source, output_dest, io, world):
    """Run the game in traditional text mode."""
    
    while True:
        try:
            user_input = io.input("> ", source=input_source)
        except (EOFError, KeyboardInterrupt):
            break
        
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
                    io.output("(response not implemented)", destination=output_dest)
                else:
                    io.output(result, destination=output_dest)
        else:
            io.output("(response not implemented)", destination=output_dest)