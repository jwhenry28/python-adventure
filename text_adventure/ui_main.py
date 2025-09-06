"""Main entry point for the enhanced UI version of the text adventure game."""

import sys
import argparse
from text_adventure.ui.enhanced_game import enhanced_game_loop


def main():
    """Main entry point with UI support."""
    parser = argparse.ArgumentParser(description='Text Adventure Game')
    parser.add_argument('--no-ui', action='store_true', 
                        help='Run in traditional text mode instead of UI mode')
    
    args = parser.parse_args()
    
    try:
        enhanced_game_loop(use_ui=not args.no_ui)
    except KeyboardInterrupt:
        print("\nGame interrupted.")
        sys.exit(0)
    except Exception as e:
        print(f"Game error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()