#!/usr/bin/env python3
"""Demo script to showcase the new UI system."""

import sys
import os

# Add the current directory to Python path so we can import text_adventure
sys.path.insert(0, os.path.dirname(__file__))

from text_adventure.ui_main import main

if __name__ == "__main__":
    print("Text Adventure Game - Enhanced UI Demo")
    print("======================================")
    print()
    print("Features demonstrated:")
    print("• Real-time terminal interface (top-style layout)")
    print("• Top-left: Current area name")
    print("• Top-right: Player score")
    print("• Middle: Scrollable history (use ↑/↓ arrows, Shift+arrows for fast scroll)")
    print("• Bottom: Live input field")
    print("• ESC to quit, or type 'quit'")
    print()
    print("Starting the game...")
    print()
    
    # Small delay to let user read
    import time
    time.sleep(2)
    
    # Run the main game
    main()