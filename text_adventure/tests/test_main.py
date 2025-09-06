"""Tests for the main entry point."""

import subprocess
import sys
from unittest.mock import patch


def test_main_py_exists():
    """Test that main.py can be imported."""
    try:
        import main
        assert hasattr(main, 'main')
    except ImportError:
        assert False, "main.py should exist and be importable"


def test_main_calls_game_loop():
    """Test that main() calls game_loop."""
    import main
    
    with patch('main.game_loop') as mock_game_loop:
        main.main()
        mock_game_loop.assert_called_once()