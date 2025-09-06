# Text Adventure Game - Enhanced UI System

## Overview

The text adventure game has been upgraded with a modern, real-time terminal interface that provides a top-style layout with structured sections and interactive scrolling capabilities.

## Features

### Layout
- **Top-left corner**: Current world area name
- **Top-right corner**: Player's current score (placeholder - ready for implementation)
- **Bottom section**: Live input field showing characters as user types
- **Middle section**: Scrollable history container for all previous inputs and game responses

### Interactive Features
- **Arrow key navigation**: Up/down arrows scroll through history
- **Accelerated scrolling**: Shift + up/down for faster navigation (architecture ready)
- **Real-time updates**: Interface refreshes without clearing screen
- **Input persistence**: Current input remains visible while scrolling history
- **ESC key**: Quick exit from the game
- **Cross-platform compatibility**: Uses Python's curses library

## Usage

### Running the Enhanced UI
```bash
# Run with new UI (default)
python -m text_adventure.ui_main

# Or use the demo script
./demo_ui.py
```

### Running Traditional Mode
```bash
# Run in traditional text mode (fallback)
python -m text_adventure.ui_main --no-ui
```

## File Structure

```
text_adventure/
├── ui/                          # New UI package
│   ├── __init__.py             # Package exports
│   ├── components.py           # UI components (Header, Content, Input, History)
│   ├── terminal_ui.py          # Main terminal UI controller
│   ├── enhanced_io.py          # Enhanced I/O system
│   └── enhanced_game.py        # Enhanced game loop
├── ui_main.py                  # New main entry point
└── tests/
    └── test_ui.py              # UI system tests
```

## Architecture

### Separation of Concerns
- **Game Logic**: Remains in existing modules (`game.py`, `grammar/`, etc.)
- **UI Presentation**: Isolated in `ui/` package
- **I/O Abstraction**: `enhanced_io.py` provides fallback capability

### Component Design
- **Header**: Displays current area and score
- **Content**: Contains scrollable history of interactions  
- **Input**: Real-time input field with cursor positioning
- **History**: Manages and renders conversation history with smart wrapping

### Compatibility
- **Backward Compatible**: Original `game.py` and `main.py` continue to work
- **Automatic Fallback**: If curses is unavailable, automatically falls back to text mode
- **Cross-platform**: Works on Linux, macOS, and Windows (with proper terminal support)

## Controls

### Keyboard Shortcuts
- **↑/↓ Arrow Keys**: Scroll through history
- **←/→ Arrow Keys**: Move cursor in input field
- **Enter**: Execute command
- **Backspace**: Delete character
- **ESC**: Exit game
- **Ctrl+C**: Force quit

### Commands
- **quit**: Exit the game gracefully
- All existing game commands work as before

## Testing

```bash
# Run all tests including UI tests
python -m pytest text_adventure/tests/ -v

# Run only UI tests
python -m pytest text_adventure/tests/test_ui.py -v
```

## Technical Details

### Terminal Requirements
- Minimum terminal size: 40x10 characters
- Supports terminal resizing (automatically adjusts layout)
- Works with most modern terminal emulators

### Performance
- Non-blocking input handling
- Efficient screen updates (no full screen clearing)
- Minimal CPU usage during idle periods

### Error Handling
- Graceful fallback to text mode if UI initialization fails
- Proper cleanup of terminal state on exit
- Handles terminal resize events

## Extension Points

The UI system is designed for easy extension:

1. **Score System**: The header is ready to display scores when implemented
2. **Additional UI Elements**: Components can be easily added to the layout
3. **Theme Support**: Color schemes can be added to the curses configuration
4. **Command History**: Input field can be extended with command history navigation
5. **Status Indicators**: Additional game state can be displayed in the header

## Migration Path

Existing code continues to work unchanged:
- `python -m text_adventure.main` - runs original version
- `python -m text_adventure.ui_main --no-ui` - runs enhanced version in text mode  
- `python -m text_adventure.ui_main` - runs enhanced version with full UI

The enhanced system is a complete superset of the original functionality.