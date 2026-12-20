import re
from collections import Counter

def analyze(payload):
    text = payload['text']
    if not isinstance(text,str): raise ValueError('text must be a string')
    untagged = []
    active = None
    languages = Counter()
    blocks = 0
    for line_number,line in enumerate(text.splitlines(),1):
        match = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$',line)
        if not match: continue
        fence,info = match.groups()
        if active:
            if fence[0] == active[0] and len(fence)>=active[1] and not info.strip(): active=None
        elif not (fence[0]=='`' and '`' in info):
            active=(fence[0],len(fence),line_number)
            if not info.strip():
                untagged.append(line_number)
            language=info.strip().split()[0] if info.strip() else 'unspecified'
            languages[language]+=1
            blocks+=1
    return {'untaggedLines': untagged, 'blocks':blocks,'unclosedLines':[active[2]] if active else [],'languages':dict(languages)}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
