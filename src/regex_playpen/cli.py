#!/usr/bin/env python3
import argparse, json, re, pathlib
from .explain import explain

DEF_TEXT = 'lorem ipsum 123 ABC xyz\nfoo@bar.com 555-123-4567'

def run(pattern, text, flags_str):
    flags = 0
    if flags_str:
        for f in flags_str.split(','):
            f = f.strip().lower()
            if f == 'i': flags |= re.IGNORECASE
            if f == 'm': flags |= re.MULTILINE
            if f == 's': flags |= re.DOTALL
    rx = re.compile(pattern, flags)
    out = []
    for m in rx.finditer(text):
        out.append({'span': m.span(), 'match': m.group(0), 'groups': list(m.groups())})
    return out

def main(argv=None):
    p = argparse.ArgumentParser(description='Regex Playpen CLI')
    p.add_argument('pattern', help='regex pattern or :preset')
    p.add_argument('-t','--text', help='input text or @file', default=DEF_TEXT)
    p.add_argument('-f','--flags', help='flags like i,m,s', default='')
    p.add_argument('-j','--json', action='store_true', help='print json')
    args = p.parse_args(argv)
    text = args.text
    if text.startswith('@'):
        path = pathlib.Path(text[1:])
        text = path.read_text(encoding='utf-8')
    from .presets import load_preset
    pattern = load_preset(args.pattern[1:]) if args.pattern.startswith(':') else args.pattern
    res = run(pattern, text, args.flags)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        for i, r in enumerate(res):
            print(f"[{i}] {r['match']} {r['span']} {tuple(r['groups'])}")

if __name__ == '__main__':
    main()
