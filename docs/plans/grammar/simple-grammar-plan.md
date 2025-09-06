# Simple Grammar Structure Plan

## Three-Component System (Zork Style)

### Core Components
- **PRSA** (action/predicate) - the verb/action
- **PRSO** (direct object) - what the action is performed on
- **PRSI** (indirect object) - secondary object for complex actions

### Example Parsing
```
"give sword to merchant"
PRSA = "give"
PRSO = "sword" 
PRSI = "merchant"

"go north"
PRSA = "go"
PRSO = "north"
PRSI = None

"use torch"
PRSA = "use"
PRSO = "torch"
PRSI = None
```

## Package Structure

```
text_adventure/
├── grammar/
│   ├── __init__.py
│   ├── parser.py          # Core parsing logic
│   ├── handler_registry.py # Handler dispatch
│   └── handlers/
│       ├── __init__.py
│       ├── go_handler.py
│       ├── talk_handler.py
│       └── use_handler.py
```

## Implementation Lessons Applied

### 1. Start Simple, Add Complexity
- Basic verb-noun parsing first
- No external dependencies
- Simple string splitting and matching

### 2. Synonym Mapping
```python
synonyms = {
    'go': 'go',
    'walk': 'go',
    'move': 'go',
    'travel': 'go',
    'talk': 'talk',
    'speak': 'talk',
    'chat': 'talk',
    'converse': 'talk',
    'use': 'use',
    'activate': 'use',
    'employ': 'use',
    'wield': 'use'
}
```

### 3. Context-Aware Processing
- Handlers receive game state for validation
- Commands validated against current context

### 4. Graceful Error Handling
- Helpful error messages
- Suggestions for valid alternatives
- In-character responses

## Handler Signatures

### Go Handler
```python
def handle_go(prso, prsi, game_state):
    # Handle: "go north", "walk south", etc.
    print("(go handler not implemented)")
```

### Talk Handler  
```python
def handle_talk(prso, prsi, game_state):
    # Handle: "talk to troll", "speak with bob", etc.
    print("(talk handler not implemented)")
```

### Use Handler
```python
def handle_use(prso, prsi, game_state):
    # Handle: "use sword", "use torch on door", etc.
    print("(use handler not implemented)")
```

## Core Parser Logic

```python
def parse_command(input_text):
    words = input_text.lower().strip().split()
    
    if not words:
        return None
    
    # Extract verb (first word)
    prsa = normalize_verb(words[0])
    
    # Extract objects based on prepositions
    prso, prsi = extract_objects(words[1:])
    
    return {
        'prsa': prsa,
        'prso': prso, 
        'prsi': prsi
    }
```

## Handler Registry

```python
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
```