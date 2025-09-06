"""Tests for the UI system."""

import pytest
from text_adventure.ui.components import Header, Content, Input, History, HistoryEntry
from text_adventure.ui.enhanced_io import EnhancedGameIO


class TestHistoryEntry:
    """Test HistoryEntry dataclass."""
    
    def test_history_entry_creation(self):
        entry = HistoryEntry("go north", "You walk north.")
        assert entry.user_input == "go north"
        assert entry.game_response == "You walk north."
        assert entry.timestamp is None


class TestEnhancedGameIO:
    """Test EnhancedGameIO class."""
    
    def test_enhanced_io_creation(self):
        io = EnhancedGameIO()
        assert io.fallback_mode == True
        assert io.ui is None
        
    def test_output_fallback_mode(self, capsys):
        io = EnhancedGameIO()
        io.output("test message")
        captured = capsys.readouterr()
        assert "test message" in captured.out
        
    def test_input_fallback_with_string_source(self):
        io = EnhancedGameIO()
        result = io.input(source="test input")
        assert result == "test input"


class TestComponents:
    """Test UI components (without actual curses)."""
    
    def test_history_entry_counting(self):
        # We can't test actual curses components without a terminal,
        # but we can test some logic
        pass


def test_ui_package_imports():
    """Test that UI package imports work correctly."""
    from text_adventure.ui import TerminalUI, Header, Content, Input, History
    
    # Just check that we can import the classes
    assert TerminalUI is not None
    assert Header is not None
    assert Content is not None
    assert Input is not None
    assert History is not None


def test_enhanced_game_import():
    """Test that enhanced game module imports correctly."""
    from text_adventure.ui.enhanced_game import enhanced_game_loop
    assert enhanced_game_loop is not None