from pathlib import Path

def load_preset(name: str) -> str:
    p = Path(__file__).parent.parent / 'presets' / f"{name}.rx"
    return p.read_text(encoding='utf-8').strip()
