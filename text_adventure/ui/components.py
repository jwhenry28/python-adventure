"""UI components for the terminal interface."""

import curses
from typing import List, Optional
from dataclasses import dataclass


@dataclass
class HistoryEntry:
    """Represents an entry in the game history."""
    user_input: str
    game_response: str
    timestamp: Optional[str] = None


class Component:
    """Base class for UI components."""
    
    def __init__(self, window, y: int, x: int, height: int, width: int):
        self.window = window
        self.y = y
        self.x = x
        self.height = height
        self.width = width
        self.subwin = window.subwin(height, width, y, x)
    
    def refresh(self):
        """Refresh the component display."""
        self.subwin.refresh()
    
    def clear(self):
        """Clear the component."""
        self.subwin.clear()


class Header(Component):
    """Header component displaying area name and score."""
    
    def __init__(self, window, width: int):
        super().__init__(window, 0, 0, 1, width)
        self.area_name = "Starting Area"
        self.score = 0
    
    def update(self, area_name: str = None, score: int = None):
        """Update header information."""
        if area_name is not None:
            self.area_name = area_name
        if score is not None:
            self.score = score
        self.render()
    
    def render(self):
        """Render the header."""
        self.clear()
        
        # Left side: Area name
        self.subwin.addstr(0, 0, self.area_name, curses.A_BOLD)
        
        # Right side: Score
        score_text = f"Score: {self.score}"
        score_x = max(0, self.width - len(score_text))
        self.subwin.addstr(0, score_x, score_text, curses.A_BOLD)
        
        self.refresh()


class Input(Component):
    """Input component for user commands."""
    
    def __init__(self, window, y: int, width: int):
        super().__init__(window, y, 0, 1, width)
        self.prompt = "> "
        self.current_input = ""
        self.cursor_pos = 0
    
    def set_input(self, text: str):
        """Set the current input text."""
        self.current_input = text
        self.cursor_pos = len(text)
        self.render()
    
    def add_char(self, char: str):
        """Add a character at cursor position."""
        self.current_input = (
            self.current_input[:self.cursor_pos] + 
            char + 
            self.current_input[self.cursor_pos:]
        )
        self.cursor_pos += 1
        self.render()
    
    def backspace(self):
        """Remove character before cursor."""
        if self.cursor_pos > 0:
            self.current_input = (
                self.current_input[:self.cursor_pos-1] + 
                self.current_input[self.cursor_pos:]
            )
            self.cursor_pos -= 1
            self.render()
    
    def move_cursor(self, delta: int):
        """Move cursor by delta positions."""
        self.cursor_pos = max(0, min(len(self.current_input), self.cursor_pos + delta))
        self.render()
    
    def get_input(self) -> str:
        """Get current input text."""
        return self.current_input
    
    def clear_input(self):
        """Clear the input field."""
        self.current_input = ""
        self.cursor_pos = 0
        self.render()
    
    def render(self):
        """Render the input field."""
        self.clear()
        
        display_text = self.prompt + self.current_input
        
        # Truncate if too long
        max_display_len = self.width - 1
        if len(display_text) > max_display_len:
            # Show end of string with cursor
            start_pos = len(display_text) - max_display_len
            display_text = display_text[start_pos:]
            cursor_display_pos = self.cursor_pos + len(self.prompt) - start_pos
        else:
            cursor_display_pos = self.cursor_pos + len(self.prompt)
        
        self.subwin.addstr(0, 0, display_text)
        
        # Position cursor
        if 0 <= cursor_display_pos < self.width:
            self.subwin.move(0, cursor_display_pos)
        
        self.refresh()


class History(Component):
    """History component for displaying game interactions."""
    
    def __init__(self, window, y: int, x: int, height: int, width: int):
        super().__init__(window, y, x, height, width)
        self.entries: List[HistoryEntry] = []
        self.scroll_offset = 0
        self.max_scroll = 0
    
    def add_entry(self, user_input: str, game_response: str):
        """Add a new history entry."""
        entry = HistoryEntry(user_input, game_response)
        self.entries.append(entry)
        self._update_scroll_limits()
        # Auto-scroll to bottom for new entries
        self.scroll_to_bottom()
        self.render()
    
    def scroll(self, delta: int):
        """Scroll the history by delta lines."""
        old_offset = self.scroll_offset
        self.scroll_offset = max(0, min(self.max_scroll, self.scroll_offset + delta))
        if old_offset != self.scroll_offset:
            self.render()
    
    def scroll_to_bottom(self):
        """Scroll to the bottom of history."""
        self.scroll_offset = self.max_scroll
    
    def scroll_to_top(self):
        """Scroll to the top of history."""
        self.scroll_offset = 0
    
    def _update_scroll_limits(self):
        """Update maximum scroll offset based on content."""
        total_lines = sum(self._count_entry_lines(entry) for entry in self.entries)
        self.max_scroll = max(0, total_lines - self.height)
    
    def _count_entry_lines(self, entry: HistoryEntry) -> int:
        """Count how many display lines an entry requires."""
        # Each entry has: "> user_input" + wrapped game_response
        input_lines = (len(f"> {entry.user_input}") + self.width - 1) // self.width
        response_lines = (len(entry.game_response) + self.width - 1) // self.width
        return input_lines + response_lines
    
    def render(self):
        """Render the history."""
        self.clear()
        
        if not self.entries:
            self.refresh()
            return
        
        # Calculate which entries to display
        current_line = 0
        display_start_line = self.scroll_offset
        
        for entry in self.entries:
            entry_lines = self._count_entry_lines(entry)
            
            # Check if this entry is in the visible area
            if current_line + entry_lines > display_start_line:
                # This entry should be displayed
                entry_start = max(0, display_start_line - current_line)
                self._render_entry(entry, current_line - display_start_line, entry_start)
            
            current_line += entry_lines
            
            # Stop if we've filled the display area
            if current_line - display_start_line >= self.height:
                break
        
        self.refresh()
    
    def _render_entry(self, entry: HistoryEntry, display_y_offset: int, entry_line_offset: int):
        """Render a single history entry."""
        if display_y_offset >= self.height:
            return
        
        # Render user input
        input_text = f"> {entry.user_input}"
        input_lines = self._wrap_text(input_text)
        
        y_pos = display_y_offset
        for i, line in enumerate(input_lines):
            if i < entry_line_offset:
                continue
            if y_pos >= self.height:
                break
            
            try:
                self.subwin.addstr(y_pos, 0, line[:self.width-1], curses.A_BOLD)
            except curses.error:
                pass
            y_pos += 1
        
        # Render game response
        response_lines = self._wrap_text(entry.game_response)
        adjusted_offset = max(0, entry_line_offset - len(input_lines))
        
        for i, line in enumerate(response_lines):
            if i < adjusted_offset:
                continue
            if y_pos >= self.height:
                break
            
            try:
                self.subwin.addstr(y_pos, 0, line[:self.width-1])
            except curses.error:
                pass
            y_pos += 1
    
    def _wrap_text(self, text: str) -> List[str]:
        """Wrap text to fit component width."""
        if not text:
            return [""]
        
        lines = []
        for i in range(0, len(text), self.width):
            lines.append(text[i:i + self.width])
        return lines


class Content(Component):
    """Main content area - currently just wraps History."""
    
    def __init__(self, window, y: int, x: int, height: int, width: int):
        super().__init__(window, y, x, height, width)
        self.history = History(self.subwin, 0, 0, height, width)
    
    def add_interaction(self, user_input: str, game_response: str):
        """Add a new interaction to the content area."""
        self.history.add_entry(user_input, game_response)
    
    def scroll(self, delta: int):
        """Scroll the content."""
        self.history.scroll(delta)
    
    def render(self):
        """Render the content area."""
        self.history.render()