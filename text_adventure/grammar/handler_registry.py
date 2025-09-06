from .handlers.go_handler import handle_go
from .handlers.talk_handler import handle_talk
from .handlers.use_handler import handle_use


handlers = {
    'go': handle_go,
    'talk': handle_talk,
    'use': handle_use
}


def execute_command(parsed_command, game_state):
    handler = handlers.get(parsed_command['prsa'])
    if handler:
        return handler(
            parsed_command['prso'], 
            parsed_command['prsi'], 
            game_state
        )
    return "I don't understand that command."