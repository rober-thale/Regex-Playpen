import re

def explain(pattern: str) -> list[str]:
    parts = []
    i = 0
    while i < len(pattern):
        c = pattern[i]
        if c == '.': parts.append('any char'); i += 1; continue
        if c == '\\d': parts.append('digit'); i += 2; continue
        if c == '\\w': parts.append('word char'); i += 2; continue
        if c in '*+?': parts.append(f'quantifier {c}'); i += 1; continue
        if c == '[':
            j = pattern.find(']', i+1)
            parts.append('character class')
            i = j + 1 if j != -1 else i + 1
            continue
        parts.append(f'literal {c}')
        i += 1
    return parts
