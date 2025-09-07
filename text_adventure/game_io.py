"""Input/Output wrappers for the text adventure game."""

def game_input(prompt="", source=None):
    if source is None:
        return input(prompt)
    elif isinstance(source, str):
        return source
    else:
        line = source.readline()
        if line.endswith('\n'):
            line = line[:-1]
        return line


def game_output(text, destination=None, end="\n", world=None):
    if world is None:
        from .world import get_world_instance
        world = get_world_instance()
    
    location_text = f"[{world.get_current_area()}] Score: {world.player.score} | {text}"
    
    if destination is None:
        print(location_text, end=end)
    else:
        destination.write(location_text + end)
        destination.flush()