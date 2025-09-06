import sys


def parse_command(input_text):
    if input_text.lower().strip() == "exit":
        return lambda: sys.exit()
    return None