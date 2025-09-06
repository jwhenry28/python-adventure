def normalize_verb(verb):
    """Normalize verbs using synonym mapping."""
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
    return synonyms.get(verb, verb)


def parse_command_structure(input_text):
    words = input_text.lower().strip().split()
    
    if not words:
        return None
    
    # Extract verb
    prsa = normalize_verb(words[0])
    
    # Extract objects based on prepositions
    prso = None
    prsi = None
    
    if len(words) > 1:
        # Common prepositions that indicate indirect object
        prepositions = ['to', 'with', 'on', 'in', 'at', 'from']
        
        # Find preposition to split objects
        prep_index = None
        for i, word in enumerate(words[1:], 1):
            if word in prepositions:
                prep_index = i
                break
        
        if prep_index is not None:
            # Direct object comes before preposition
            if prep_index > 1:
                prso = ' '.join(words[1:prep_index])
            # Indirect object comes after preposition
            if prep_index + 1 < len(words):
                prsi = ' '.join(words[prep_index + 1:])
        else:
            # No preposition found, everything is direct object
            prso = ' '.join(words[1:])
    
    return {
        'prsa': prsa,
        'prso': prso,
        'prsi': prsi
    }