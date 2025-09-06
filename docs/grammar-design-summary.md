# Text Adventure Grammar Design - Research Summary

## Executive Summary

Based on comprehensive research using 4 web-researcher subagents, this document provides architectural recommendations for designing a grammar system for your text adventure game.

## Core Requirements Analysis

Your stated requirements:
- Accept user input (simple English sentences)
- Parse sentences into grammatical components (direct object, predicate, indirect object, preposition)
- Use predicate/verb to retrieve correct grammar handler

## Recommended Architecture

### 1. Parsing Layer
```python
class GameCommandParser:
    def __init__(self):
        self.nlp = spacy.load('en_core_web_sm')  # Lightweight but powerful
        self.synonyms = {
            'take': ['grab', 'pick', 'collect', 'get'],
            'examine': ['look', 'inspect', 'check', 'view'],
            'go': ['move', 'walk', 'travel', 'head']
        }
    
    def parse(self, command):
        doc = self.nlp(command.lower())
        
        return {
            'predicate': self._extract_verb(doc),
            'direct_object': self._extract_direct_object(doc),
            'indirect_object': self._extract_indirect_object(doc),
            'prepositions': self._extract_prepositions(doc),
            'confidence': self._calculate_confidence(doc)
        }
```

### 2. Grammar Handler Dispatch
```python
class GrammarHandlerRegistry:
    def __init__(self):
        self.handlers = {}
    
    def register_handler(self, predicate, handler):
        """Register a handler for a specific verb/predicate"""
        self.handlers[predicate] = handler
    
    def get_handler(self, parsed_command):
        """Retrieve handler based on predicate"""
        predicate = parsed_command['predicate']
        return self.handlers.get(predicate, self.default_handler)
    
    def default_handler(self, parsed_command, game_state):
        return "I don't understand that command."

# Usage
registry = GrammarHandlerRegistry()
registry.register_handler('take', TakeHandler())
registry.register_handler('examine', ExamineHandler())
```

### 3. Handler Implementation Pattern
```python
class BaseHandler:
    def validate(self, parsed_command, game_state):
        """Check if command is valid in current context"""
        raise NotImplementedError
    
    def execute(self, parsed_command, game_state):
        """Execute the command"""
        raise NotImplementedError

class TakeHandler(BaseHandler):
    def validate(self, parsed_command, game_state):
        direct_object = parsed_command['direct_object']
        current_room = game_state.current_location
        return direct_object in current_room.available_items
    
    def execute(self, parsed_command, game_state):
        if not self.validate(parsed_command, game_state):
            return "You can't take that."
        
        item = parsed_command['direct_object']
        game_state.add_to_inventory(item)
        game_state.current_location.remove_item(item)
        return f"You take the {item}."
```

## Technology Stack Recommendation

### Primary Choice: spaCy + Custom Architecture
**Reasons:**
- Excellent grammatical component extraction
- Fast processing suitable for real-time games
- Mature library with good documentation
- Handles complex sentence structures

### Alternative for Rapid Prototyping: adventurelib
**Reasons:**
- Game-specific design
- Minimal setup required
- Built-in command patterns
- Perfect for learning and iteration

## Implementation Strategy

### Phase 1: Basic Grammar Structure
```python
# File: text_adventure/grammar/parser.py
class CommandParser:
    """Core parsing functionality"""
    pass

# File: text_adventure/grammar/handlers.py
class HandlerRegistry:
    """Command handler registration and dispatch"""
    pass

# File: text_adventure/grammar/base_handler.py
class BaseHandler:
    """Base class for all command handlers"""
    pass
```

### Phase 2: Core Handlers
```python
# File: text_adventure/handlers/movement.py
class MovementHandler(BaseHandler):
    """Handle 'go', 'move', 'travel' commands"""
    pass

# File: text_adventure/handlers/interaction.py
class InteractionHandler(BaseHandler):
    """Handle 'take', 'use', 'examine' commands"""
    pass
```

### Phase 3: Advanced Features
- Context-aware disambiguation
- Multi-word object recognition
- Complex sentence patterns
- Error handling and suggestions

## Sample File Structure
```
text_adventure/
├── grammar/
│   ├── __init__.py
│   ├── parser.py          # Core parsing logic
│   ├── handlers.py        # Handler registry
│   └── base_handler.py    # Base handler class
├── handlers/
│   ├── __init__.py
│   ├── movement.py        # Movement commands
│   ├── interaction.py     # Object interaction
│   └── communication.py   # Dialogue/communication
├── game_state.py          # Game state management
└── main.py               # Game loop integration
```

## Grammar Component Mapping

### Input Processing Flow
```
"take the golden sword from the chest"
    ↓ (spaCy parsing)
{
    'predicate': 'take',
    'direct_object': 'sword',
    'indirect_object': 'chest', 
    'prepositions': ['from'],
    'modifiers': ['golden']
}
    ↓ (handler dispatch)
TakeHandler.execute(parsed_command, game_state)
    ↓ (validation & execution)
"You take the golden sword from the chest."
```

## Key Design Principles

1. **Separation of Concerns**
   - Parser focuses only on linguistic analysis
   - Handlers manage game logic
   - Game state remains isolated

2. **Extensibility**
   - Easy addition of new commands
   - Pluggable handler system
   - Configurable synonym mappings

3. **Context Awareness**
   - Handlers validate against current game state
   - Support for pronoun resolution
   - Location-based command interpretation

4. **Error Handling**
   - Graceful degradation for unrecognized commands
   - Helpful suggestions for similar commands
   - Contextual error messages

## Next Steps

1. **Setup Development Environment**
   ```bash
   pip install spacy
   python -m spacy download en_core_web_sm
   ```

2. **Create Basic Structure**
   - Implement core parser class
   - Create handler registry
   - Build first handler (movement or interaction)

3. **Test and Iterate**
   - Start with simple commands
   - Add complexity gradually
   - Test with various input patterns

4. **Integration**
   - Connect to existing game loop
   - Integrate with game state management
   - Add error handling and user feedback

This architecture provides a solid foundation that can scale from simple two-word commands to complex natural language understanding while maintaining clean, maintainable code.