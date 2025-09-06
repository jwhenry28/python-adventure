"""Grammar system for text adventure game."""

import sys


def handle_exit():
    sys.exit(0)


def parse_command(user_input):
    """Parse user input and return appropriate verb handler."""
    command = user_input.strip().lower()
    if command == "exit":
        return handle_exit
    return None