"""Enhanced I/O system that integrates with the terminal UI."""

from typing import Optional, Any
from .terminal_ui import TerminalUI


class EnhancedGameIO:
    """Enhanced I/O system for the terminal UI."""
    
    def __init__(self):
        self.ui: Optional[TerminalUI] = None
        self.fallback_mode = True
        self.current_world = None
        
    def initialize_ui(self):
        """Initialize the terminal UI."""
        try:
            self.ui = TerminalUI()
            self.ui.initialize()
            self.fallback_mode = False
            return True
        except Exception as e:
            print(f"Failed to initialize terminal UI: {e}")
            print("Falling back to basic text mode")
            return False
    
    def set_world_reference(self, world):
        """Set reference to the world instance."""
        self.current_world = world
        
    def cleanup(self):
        """Clean up resources."""
        if self.ui:
            self.ui.cleanup()
    
    def output(self, text: str, destination=None, end="\n", world=None):
        """Enhanced output function."""
        if world is None:
            world = self.current_world
            if world is None:
                from text_adventure.world import get_world_instance
                world = get_world_instance()
        
        # Update UI with current world state
        if not self.fallback_mode and self.ui:
            area_name = world.get_current_area() if world else "Unknown Area"
            self.ui.update_game_state(area_name=area_name, score=0)
        
        # Format output with area information
        if world:
            formatted_text = f"[{world.get_current_area()}] {text}"
        else:
            formatted_text = text
        
        # Use UI or fallback to print
        if self.fallback_mode or not self.ui:
            if destination is None:
                print(formatted_text, end=end)
            else:
                destination.write(formatted_text + end)
                destination.flush()
        else:
            # UI will handle the output through the command callback
            pass
    
    def input(self, prompt="", source=None):
        """Enhanced input function."""
        if source is not None:
            # Handle file/string input sources
            if isinstance(source, str):
                return source
            else:
                line = source.readline()
                if line.endswith('\n'):
                    line = line[:-1]
                return line
        
        if self.fallback_mode or not self.ui:
            return input(prompt)
        else:
            # This should not be called directly in UI mode
            # Input is handled through the UI event loop
            raise RuntimeError("Direct input() not available in UI mode. Use UI event loop.")
    
    def run_ui_loop(self, command_processor):
        """Run the UI loop with a command processor."""
        if self.fallback_mode or not self.ui:
            raise RuntimeError("UI not available")
        
        # Set up command callback
        def command_callback(command: str) -> str:
            # Process command and return response
            return command_processor(command)
        
        self.ui.set_command_callback(command_callback)
        
        # Run the UI loop
        try:
            self.ui.run()
        finally:
            self.cleanup()
    
    def add_interaction(self, user_input: str, response: str):
        """Add interaction to UI history."""
        if not self.fallback_mode and self.ui:
            self.ui.add_interaction(user_input, response)


# Global instance
_enhanced_io = None


def get_enhanced_io() -> EnhancedGameIO:
    """Get the global enhanced I/O instance."""
    global _enhanced_io
    if _enhanced_io is None:
        _enhanced_io = EnhancedGameIO()
    return _enhanced_io


def game_output_ui(text, destination=None, end="\n", world=None):
    """UI-aware game output function."""
    io = get_enhanced_io()
    io.output(text, destination, end, world)


def game_input_ui(prompt="", source=None):
    """UI-aware game input function."""
    io = get_enhanced_io()
    return io.input(prompt, source)