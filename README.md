# Regex Playpen

A small CLI to experiment with regular expressions on sample text.

Goals:
- Quick test patterns
- Save and load snippets
- Explain matches

Quickstart
- Run: `python -m src.regex_playpen.cli "\\d+" -t "a99b" -j`
- Or with file: `python -m src.regex_playpen.cli "[\w.-]+@[\w.-]+" -t @examples/sample.txt`

Notes
- Flags: i (ignorecase), m (multiline), s (dotall)
Presets
- Use `:email` preset against `examples/sample.txt`:
  `python -m src.regex_playpen.cli :email -t @examples/sample.txt -j`
