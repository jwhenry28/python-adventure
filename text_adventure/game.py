"""Main game loop."""

from text_adventure.io import game_input, game_output
from text_adventure.grammar import parse_command


def game_loop(input_source=None, output_dest=None):
    while True:
        user_input = game_input("> ", source=input_source)
        
        if user_input.lower() == "quit":
            break
        
        handler = parse_command(user_input)
        if handler:
            handler()
        else:
            game_output("(response not implemented)", destination=output_dest)