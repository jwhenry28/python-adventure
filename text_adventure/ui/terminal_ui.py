"""Real-time terminal interface for the text adventure game."""

import curses
import signal
import sys
from typing import Optional, Callable
from .components import Header, Content, Input


class TerminalUI:
    """Main terminal UI controller."""
    
    def __init__(self):
        self.stdscr = None
        self.header: Optional[Header] = None
        self.content: Optional[Content] = None
        self.input_field: Optional[Input] = None
        
        self.running = False
        self.command_callback: Optional[Callable[[str], str]] = None
        
        # Terminal state
        self.height = 0
        self.width = 0
        self.min_height = 10
        self.min_width = 40
        
    def initialize(self):
        """Initialize the curses interface."""
        self.stdscr = curses.initscr()
        
        # Configure curses
        curses.noecho()
        curses.cbreak()
        curses.curs_set(1)  # Show cursor
        self.stdscr.keypad(True)
        self.stdscr.nodelay(True)  # Non-blocking input
        
        # Handle resize
        signal.signal(signal.SIGWINCH, self._handle_resize)
        
        self._setup_layout()
        
    def cleanup(self):
        """Clean up curses interface."""
        if self.stdscr:
            curses.nocbreak()
            self.stdscr.keypad(False)
            curses.echo()
            curses.endwin()
    
    def _handle_resize(self, signum, frame):
        """Handle terminal resize."""
        curses.endwin()
        self.stdscr = curses.initscr()
        self.stdscr.keypad(True)
        self.stdscr.nodelay(True)
        self._setup_layout()
    
    def _setup_layout(self):
        """Set up the UI layout."""
        self.height, self.width = self.stdscr.getmaxyx()
        
        # Check minimum size
        if self.height < self.min_height or self.width < self.min_width:
            self.cleanup()
            print(f"Terminal too small. Minimum size: {self.min_width}x{self.min_height}")
            sys.exit(1)
        
        self.stdscr.clear()
        
        # Create components
        # Header: top line
        self.header = Header(self.stdscr, self.width)
        
        # Input: bottom line  
        input_y = self.height - 1
        self.input_field = Input(self.stdscr, input_y, self.width)
        
        # Content: everything between header and input
        content_height = self.height - 2  # -1 for header, -1 for input
        self.content = Content(self.stdscr, 1, 0, content_height, self.width)
        
        # Initial render
        self.render_all()
    
    def render_all(self):
        """Render all components."""
        if self.header:
            self.header.render()
        if self.content:
            self.content.render()
        if self.input_field:
            self.input_field.render()
        
        self.stdscr.refresh()
    
    def set_command_callback(self, callback: Callable[[str], str]):
        """Set the callback function for processing commands."""
        self.command_callback = callback
    
    def update_game_state(self, area_name: str = None, score: int = None):
        """Update the game state display."""
        if self.header:
            self.header.update(area_name, score)
    
    def add_interaction(self, user_input: str, response: str):
        """Add a new interaction to the history."""
        if self.content:
            self.content.add_interaction(user_input, response)
    
    def run(self):
        """Main UI loop."""
        if not self.stdscr:
            raise RuntimeError("UI not initialized. Call initialize() first.")
        
        self.running = True
        
        try:
            while self.running:
                # Handle input
                try:
                    key = self.stdscr.getch()
                    if key != -1:  # -1 means no input available
                        if self._handle_key(key):
                            continue
                
                except curses.error:
                    pass
                
                # Small delay to prevent excessive CPU usage
                curses.napms(10)
                
        except KeyboardInterrupt:
            self.stop()
    
    def stop(self):
        """Stop the UI loop."""
        self.running = False
    
    def _handle_key(self, key: int) -> bool:
        """Handle keyboard input. Returns True if key was handled."""
        if not self.input_field or not self.content:
            return False
        
        # Handle special keys
        if key == curses.KEY_UP:
            # Scroll history up
            shift_pressed = False  # TODO: Detect shift key
            scroll_amount = -5 if shift_pressed else -1
            self.content.scroll(scroll_amount)
            return True
            
        elif key == curses.KEY_DOWN:
            # Scroll history down
            shift_pressed = False  # TODO: Detect shift key  
            scroll_amount = 5 if shift_pressed else 1
            self.content.scroll(scroll_amount)
            return True
            
        elif key == curses.KEY_LEFT:
            # Move cursor left
            self.input_field.move_cursor(-1)
            return True
            
        elif key == curses.KEY_RIGHT:
            # Move cursor right
            self.input_field.move_cursor(1)
            return True
            
        elif key in [curses.KEY_ENTER, 10, 13]:
            # Process command
            command = self.input_field.get_input()
            if command.strip():
                self._process_command(command)
                self.input_field.clear_input()
            return True
            
        elif key in [curses.KEY_BACKSPACE, 127, 8]:
            # Backspace
            self.input_field.backspace()
            return True
            
        elif key == 27:  # ESC key
            self.stop()
            return True
            
        elif 32 <= key <= 126:  # Printable ASCII
            # Regular character input
            self.input_field.add_char(chr(key))
            return True
        
        return False
    
    def _process_command(self, command: str):
        """Process a user command."""
        if command.lower() == "quit":
            self.stop()
            return
        
        # Call the command callback if set
        response = ""
        if self.command_callback:
            response = self.command_callback(command)
        else:
            response = "(no command processor set)"
        
        # Add to history
        self.add_interaction(command, response)