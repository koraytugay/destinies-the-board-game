#!/usr/bin/env python3
"""Destinies EN->TR translation tool. The Turkish is written into the French slot (the game has no Turkish);
French is never a source. All binary work lives here; translators only write JSON.

  python3 -I tool.py status                 # every target: batches done/total, next batch (refreshes PROGRESS.md)
  python3 -I tool.py discover               # add newly downloaded scenarios/item tables to targets.json
  python3 -I tool.py setup <target>         # start a target listed in targets.json: build batches from the game file
  python3 -I tool.py check <target> <batch> # validate one out/ batch against its input
  python3 -I tool.py apply [--dry-run] [target ...]   # write out/ into the game files' French field, verify
  python3 -I tool.py fix <target> <review.json ...> [--skip idx,idx]  # write reviewers' {idx, old, new} into out/
  python3 -I tool.py lint <target>          # whole-target warnings: same English worded differently, GLOSSARY avoid words and checked terms, dropped hedges
  python3 -I tool.py screens <target> [file]  # every text as the player sees it: [[s:key]] pieces filled in (EN + TR)
  python3 -I tool.py changes <target> [rev]   # texts changed since git rev (default HEAD): EN, old, new on its full screen

Per target (targets/<target>/):  in/batch-NNN.json   [{idx,key,en}]  input (never edit)
                                 out/batch-NNN.json  {idx: turkish}     translator output
                                 game-before-apply.<copy>.bin  game file as it was before the last apply (not in git)
Entries are addressed by idx (position in the file), not key: keys are not unique.
No copy of the original is kept: apply only replaces French fields, so it works on an already translated file;
to revert, re-download the scenario in the game.
"""
import json, os, re, shutil, subprocess, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
GAMES = {  # the user plays only the Steam version
    'steam': os.path.expanduser('~/Library/Application Support/com.luckyduckgames.destinies.steam/cas/cache/data'),
}
TARGETS = json.load(open(f'{HERE}/targets.json'))  # name: {title, hash, layout}; listed in work order
MAX_CHARS, MAX_ENTRIES = 7000, 80
FOLD = {}  # real Turkish letters render fine in-game (tested 2026-12-06); FOLD_TR=1 converts ı İ ş ğ to i I s g
if os.environ.get('FOLD_TR') == '1': FOLD = str.maketrans('ıİşŞğĞ', 'iIsSgG')
PH = re.compile(r'\[\[.*?\]\]|<[^>]*>|\{\d+\}|\[/?[a-zA-Z_]+\]')

def tdir(t): return f'{HERE}/targets/{t}'
def game_path(t, g='steam'): h = TARGETS[t]['hash']; return f'{GAMES[g]}/{h[:2]}/{h[2:4]}/{h}'
def installed(t): return [g for g in GAMES if os.path.exists(game_path(t, g))]
def started(t): return os.path.isdir(f'{tdir(t)}/in')

# ---- minimal protobuf ----
def varint(b, i):
    r = s = 0
    while True:
        x = b[i]; i += 1; r |= (x & 0x7f) << s; s += 7
        if x < 0x80: return r, i
def enc(n):
    o = bytearray()
    while True:
        x = n & 0x7f; n >>= 7
        if n: o.append(x | 0x80)
        else: o.append(x); return bytes(o)
def raw(b):
    i = 0
    while i < len(b):
        s = i; k, i = varint(b, i); f, w = k >> 3, k & 7
        if w == 2: n, i = varint(b, i); v = b[i:i+n]; i += n
        elif w == 0: v, i = varint(b, i)
        elif w == 5: v = b[i:i+4]; i += 4
        elif w == 1: v = b[i:i+8]; i += 8
        else: raise ValueError(f'wire type {w}')
        yield f, w, v, b[s:i]
def ld(f, v): return enc(f << 3 | 2) + enc(len(v)) + v

def entries(blob, layout):
    """-> list of (tag, wire, value) per entry, and rebuild(values) -> blob.
    layout 'f11': entries inside top-level field 11 (scenarios); 'top': entries at top level (menu, items)."""
    if layout == 'top':
        ents = [(f, w, v) for f, w, v, r in raw(blob)]
        def rebuild(vals):
            return b''.join(ld(f, nv) if w == 2 else r for (f, w, v, r), nv in zip(raw(blob), vals))
        return ents, rebuild
    top = list(raw(blob)); [body] = [v for f, w, v, r in top if f == 11]
    ents = [(f, w, v) for f, w, v, r in raw(body)]
    def rebuild(vals):
        nb = b''.join(ld(f, nv) if w == 2 else r for (f, w, v, r), nv in zip(raw(body), vals))
        return b''.join(ld(11, nb) if f == 11 else r for f, w, v, r in top)
    return ents, rebuild

def langs(v):
    """(key, {lang: text}) of a plain string entry, else None (conditional entries etc.)."""
    try:
        fl = list(raw(v)); key = next((x for f, w, x, r in fl if f == 1 and w == 2), None)
        out = {}
        for f, w, x, r in fl:
            if f == 2 and w == 2:
                for f4, w4, v4, r4 in raw(x):
                    if f4 != 1 or w4 != 2: continue  # flags beside the records
                    d = {a: c for a, ww, c, rr in raw(v4)}
                    out[d[1].decode()] = d[2].decode()
        return (key.decode() if key else None, out) if out else None
    except Exception:
        return None

def set_fr(v, text):
    out = b''
    for f, w, x, r in raw(v):
        if f == 2 and w == 2:
            recs = b''
            for f4, w4, v4, r4 in raw(x):
                fl = list(raw(v4)) if (f4, w4) == (1, 2) else []
                if any(a == 1 and c == b'fr' for a, ww, c, rr in fl):
                    r4 = ld(1, b''.join(ld(2, text.encode()) if a == 2 else rr for a, ww, c, rr in fl))
                recs += r4
            r = ld(2, recs)
        out += r
    return out

def worth_translating(fr):
    return bool(re.search(r'[A-Za-zÀ-ÿ]', PH.sub('', fr)))

# The scenario logic's "language is French" condition. We play in French mode, so French-only screens (errata
# popups) would appear, empty or not. Pointing it at a language nobody has makes the game behave as in English.
IF_FR, IF_NONE = b'\xc2\x01\x04\n\x02fr', b'\xc2\x01\x04\n\x02xx'

# Headings and buttons use a small-caps font that draws "i" as a dotless capital I. There, write a dotted capital
# at small-caps size instead. Only keys known to be shown in that font: in normal text this would look wrong.
SMALLCAPS = re.compile(r'^PoI\.Name|^Dialog\.Confirmation\.Text|^Button\.|\.Button\.|\.Prompt$|\.Title$')

def dotted(key, text):
    if not SMALLCAPS.search(key or ''): return text
    parts, marks = PH.split(text), PH.findall(text) + ['']  # leave tags and placeholders alone
    return ''.join(p.replace('i', '<size=80%>İ</size>') + m for p, m in zip(parts, marks))

assert dotted('PoI.Name_1', 'iz {0}') == '<size=80%>İ</size>z {0}' and dotted('x', 'iz') == 'iz'

def batch_names(t):
    return sorted(os.path.basename(p) for p in glob.glob(f'{tdir(t)}/in/batch-*.json'))

# ---- commands ----
def setup(t):
    if t not in TARGETS: sys.exit(f'unknown target {t}; see targets.json')
    if started(t): sys.exit(f'{t} already set up')
    if not installed(t): sys.exit(f'{t}: not downloaded in any game copy')
    blob = open(game_path(t, installed(t)[0]), 'rb').read()
    ents, rebuild = entries(blob, TARGETS[t]['layout'])
    assert rebuild([v for f, w, v in ents]) == blob, 'round trip not byte-identical'
    todo = []
    for i, (f, w, v) in enumerate(ents):
        L = langs(v) if w == 2 else None
        # select by the English only (the game we reproduce); 'fr' must exist only because that is the field we overwrite
        if L and 'fr' in L[1] and worth_translating(L[1].get('en', '')):
            todo.append({'idx': i, 'key': L[0], 'en': L[1].get('en', ''), 'fr': L[1]['fr']})
    if any(re.search('[ıİşŞğĞ]', e['fr']) for e in todo):
        sys.exit(f'{t}: game file already contains Turkish, not an untouched original')
    # translators see only the English. French is never a source: it is only the field we overwrite.
    for e in todo: del e['fr']
    os.makedirs(f'{tdir(t)}/in'); os.makedirs(f'{tdir(t)}/out')
    # batch by key (natural number order), so a scene's texts reach the translator together, not in file order
    nat = lambda k: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', k or '')]
    todo.sort(key=lambda e: (nat(e['key']), e['idx']))
    batches, cur, size = [], [], 0
    for e in todo:
        n = len(e['en'])
        if cur and (size + n > MAX_CHARS or len(cur) >= MAX_ENTRIES):
            batches.append(cur); cur, size = [], 0
        cur.append(e); size += n
    if cur: batches.append(cur)
    for n, b in enumerate(batches, 1):
        json.dump(b, open(f'{tdir(t)}/in/batch-{n:03}.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{t}: {len(todo)} entries, {sum(len(e["en"]) for e in todo)} English chars, {len(batches)} batches')

def check(t, name, quiet=False):
    inp = json.load(open(f'{tdir(t)}/in/{name}'))
    p = f'{tdir(t)}/out/{name}'
    if not os.path.exists(p): return ['missing']
    out = json.load(open(p)); errs = []
    for e in inp:
        s = out.get(str(e['idx']))
        if s is None: errs.append(f"idx {e['idx']} ({e['key']}): not translated"); continue
        got = sorted(PH.findall(s))
        if got != sorted(PH.findall(e['en'])) and s != '[[empty]]':  # [[empty]] = the game's blank text (French-only screens)
            errs.append(f"idx {e['idx']} ({e['key']}): placeholders {sorted(PH.findall(e['en']))} -> {got}")
        if '"' in re.sub(r'"\{\d+\}"', '', s):  # spoken lines use « … » (GLOSSARY.md → Style)
            errs.append(f"idx {e['idx']} ({e['key']}): straight quotes \"…\"; use « … »")
        src = e['en']
        if re.search(r'\n[ \t]', s) and not re.search(r'\n[ \t]', src):
            errs.append(f"idx {e['idx']} ({e['key']}): line starts with a space (the source has none)")
    extra = set(out) - {str(e['idx']) for e in inp}
    if extra: errs.append(f'unexpected idx: {sorted(extra)[:10]}')
    if not quiet: print('\n'.join(errs) or f'{t}/{name}: OK ({len(inp)} entries)')
    return errs

def fix(t, args):
    """Write review findings into out/. A finding is written only if its `old` is exactly the current text and
    `new` keeps the placeholders; the others are listed, and the exit status is 1."""
    skip = set()
    if '--skip' in args:
        n = args.index('--skip'); skip = {int(x) for x in args[n+1].split(',')}; del args[n:n+2]
    todo, bad = {}, []
    for f in args:
        for x in json.load(open(f)):
            i = int(x['idx'])
            if i in skip: continue
            if i in todo and todo[i]['new'] != x['new']: bad.append(f'#{i}: two different fixes, merge them by hand')
            todo[i] = x
    done = 0
    for name in batch_names(t):
        p = f'{tdir(t)}/out/{name}'
        if not os.path.exists(p): continue
        s = open(p).read(); before = s
        for k, cur in json.loads(s).items():
            x = todo.pop(int(k), None)
            if x is None or cur == x['new']: continue
            if cur != x['old']: bad.append(f'#{k}: `old` is not the current text'); continue
            if sorted(PH.findall(cur)) != sorted(PH.findall(x['new'])): bad.append(f'#{k}: placeholders differ'); continue
            m = re.search(rf'"{k}"\s*:\s*("(?:[^"\\]|\\.)*")', s)  # replace only this value, keep the file's formatting
            s = s[:m.start(1)] + json.dumps(x['new'], ensure_ascii=False) + s[m.end(1):]; done += 1
        if s != before:
            open(p, 'w').write(s); check(t, name)
    bad += [f'#{i}: no such idx in {t}' for i in todo]
    print('\n'.join(bad + [f'{t}: {done} fixes written, {len(bad)} not']))
    if bad: sys.exit(1)

def status():
    lines, nxt = [], None
    for t, cfg in TARGETS.items():
        if not started(t): lines.append(f'- **{t}** ({cfg["title"]}): not started'); continue
        names = batch_names(t); done = [n for n in names if not check(t, n, quiet=True)]
        lines.append(f'- **{t}** ({cfg["title"]}): {len(done)}/{len(names)} batches done')
        left = [n for n in names if n not in done]
        if left and nxt is None: nxt = f'{t} {left[0]}'
    lines.append(f'- **Next batch:** {nxt or "none: every started target is fully translated (apply, or setup the next target)"}')
    block = '\n'.join(lines); print(block)
    p = f'{HERE}/PROGRESS.md'
    txt = open(p).read()
    open(p, 'w').write(re.sub(r'<!--status-->.*?<!--/status-->', f'<!--status-->\n{block}\n<!--/status-->', txt, flags=re.S))

def build(t, orig):
    """The game file `orig` (untouched or already translated) with out/ written into its French fields."""
    layout = TARGETS[t]['layout']
    ents, rebuild = entries(orig, layout)
    tr = {}
    for n in batch_names(t):
        if not check(t, n, quiet=True): tr.update({int(k): v for k, v in json.load(open(f'{tdir(t)}/out/{n}')).items()})
    tr = {i: dotted((langs(ents[i][2]) or [None])[0], s.translate(FOLD)) for i, s in tr.items()}
    vals = [set_fr(v, tr[i]) if i in tr else v for i, (f, w, v) in enumerate(ents)]
    new = rebuild(vals)
    # verify: same entry tags, untouched entries identical, only fr changed in touched ones
    ne, _ = entries(new, layout)
    assert [(f, w) for f, w, v in ne] == [(f, w) for f, w, v in ents], 'entry tags changed'
    for i, ((f, w, a), (_, _, b)) in enumerate(zip(ents, ne)):
        if i not in tr: assert a == b, f'untouched entry {i} changed'; continue
        La, Lb = langs(a)[1], langs(b)[1]
        assert {k: x for k, x in La.items() if k != 'fr'} == {k: x for k, x in Lb.items() if k != 'fr'}, f'entry {i}: other language changed'
        assert Lb['fr'] == tr[i]
    if layout == 'f11':
        assert [r for f, w, v, r in raw(orig) if f != 11] == [r for f, w, v, r in raw(new) if f != 11], 'non-text sections changed'
        n = sum(r.count(IF_FR) for f, w, v, r in raw(new) if f != 11)
        if n:  # same length, so no protobuf sizes change
            new = b''.join(r if f == 11 else r.replace(IF_FR, IF_NONE) for f, w, v, r in raw(new))
            print(f'{t}: {n} French-only logic conditions switched off')
    print(f'{t}: {len(tr)} entries translated, verified')
    return new

def load(t):
    """[(idx, key, en, tr)] for a started target, in input order; tr is None where not translated yet."""
    rows = []
    for n in batch_names(t):
        p = f'{tdir(t)}/out/{n}'; out = json.load(open(p)) if os.path.exists(p) else {}
        rows += [(e['idx'], e['key'] or '', e['en'], out.get(str(e['idx']))) for e in json.load(open(f'{tdir(t)}/in/{n}'))]
    return rows

REF = re.compile(r'\[\[(c?s):([^\]]+)\]\]')

def expander(rows):
    """expand(text, lang) fills in [[s:key]] / [[cs:key]] pieces; lang 0 = English, 1 = Turkish."""
    bykey = {}
    for i, k, en, tr in rows: bykey.setdefault(k, (en, tr))
    def expand(s, lang, depth=0):
        if s is None: return '(not translated)'
        def one(m):
            kind, key = m.groups()
            if key not in bykey or depth > 5: return m.group(0)
            inner = expand(bykey[key][lang], lang, depth + 1)
            return f'⟦{inner}⟧' if kind == 's' else f'⟦if: {inner}⟧'
        return REF.sub(one, s)
    return expand

def screens(t, dest=None):
    """The game joins texts at runtime: [[s:key]] inserts another text, [[cs:key]] inserts it only under a
    condition. Print each text with those pieces filled in, so a sentence is judged as the player reads it."""
    rows = load(t); expand = expander(rows)
    lines = []
    for i, k, en, tr in sorted(rows, key=lambda r: r[1]):
        lines += [f'#{i} {k}', 'EN: ' + expand(en, 0), 'TR: ' + expand(tr, 1), '']
    txt = '\n'.join(lines)
    if dest: open(dest, 'w').write(txt); print(f'{t}: {len(rows)} texts written to {dest} (⟦…⟧ = inserted piece, ⟦if: …⟧ = conditional)')
    else: print(txt)

def changes(t, rev='HEAD'):
    """Every text whose Turkish differs from git <rev> (default: the last commit), shown as the player sees it:
    English, old Turkish, new Turkish on its full screen, and every screen that inserts it. Reread each one
    against TRANSLATOR.md before committing: a fix can add a new error."""
    rows = load(t); expand = expander(rows); old = {}
    for n in batch_names(t):
        r = subprocess.run(['git', 'show', f'{rev}:targets/{t}/out/{n}'], cwd=HERE, capture_output=True, text=True)
        if r.returncode == 0: old.update(json.loads(r.stdout))
    keys = {i: k for i, k, en, tr in rows}; n = 0
    for i, k, en, tr in rows:
        if tr is None or old.get(str(i)) == tr: continue
        n += 1
        print(f'#{i} {k}\nEN:  {expand(en, 0)}\nOLD: {old.get(str(i))}\nNEW: {expand(tr, 1)}')
        for j, k2, en2, tr2 in rows:  # screens this text is inserted into
            if k and (f'[[s:{k}]]' in (tr2 or '') or f'[[cs:{k}]]' in (tr2 or '')):
                print(f'  inside #{j} {k2}: {expand(tr2, 1)}')
        print()
    print(f'{t}: {n} changed texts since {rev}')

HEDGE_EN = re.compile(r'\b(seem(s|ed|ingly)?|perhaps|maybe|likely|apparently)\b', re.I)
HEDGE_TR = re.compile(r'gibi|belki|galiba|görün|benzi|muhtemel|herhalde|olabil|[ae]bilir|sanki|anlaşıl|belli ki|bakılırsa|pekâlâ|ihtimal|olsa gerek')
def lower_tr(s): return s.replace('İ', 'i').replace('I', 'ı').lower()

def lint(t):
    """Warnings only (nothing blocks apply): consistency problems a reader would notice."""
    rows = [r for r in load(t) if r[3] is not None]; warn = []
    # 1. the same English text translated in different ways (e.g. one finale line used in several branches)
    by_en = {}
    for i, k, en, tr in rows:
        if len(PH.sub('', en).strip()) > 25: by_en.setdefault(en.strip(), []).append((i, tr))
    for en, xs in by_en.items():
        if len({tr for i, tr in xs}) > 1:
            warn.append(f'same English, different Turkish: {", ".join("#%d" % i for i, tr in xs)}: {en[:70]}…')
    # A warning judged fine is silenced by a "#idx lint: reason" line in review/<target>-rejected.txt
    p = f'{HERE}/review/{t}-rejected.txt'
    ok = {int(i) for i in re.findall(r'^#(\d+) lint:', open(p).read(), re.M)} if os.path.exists(p) else set()
    g = open(f'{HERE}/GLOSSARY.md').read()
    # 2. words GLOSSARY.md says to avoid: lines "- `avoid` → `use`" under "## Avoid"
    sec = re.search(r'^## Avoid.*?(?=^## |\Z)', g, re.S | re.M)
    for bad, good in re.findall(r'^- `([^`]+)` → `([^`]+)`', sec.group(0) if sec else '', re.M):
        for i, k, en, tr in rows:
            if i not in ok and bad.lower() in tr.lower(): warn.append(f'#{i}: "{bad}" → use "{good}"')
    # 3. terms with one agreed word ("## Checked terms": `english` -> `stem|stem`), 4. dropped hedges
    sec = re.search(r'^## Checked terms.*?(?=^## |\Z)', g, re.S | re.M)
    terms = re.findall(r'^- `([^`]+)` → `([^`]+)`', sec.group(0) if sec else '', re.M)
    for i, k, en, tr in rows:
        if i in ok or tr == '[[empty]]': continue
        e, low = PH.sub(' ', en), lower_tr(tr)
        for word, stems in terms:
            if re.search(rf'\b{word}s?\b', e, re.I) and not any(lower_tr(x) in low for x in stems.split('|')):
                warn.append(f'#{i}: English has "{word}", Turkish lacks "{stems}"')
        if HEDGE_EN.search(e) and not HEDGE_TR.search(low):
            warn.append(f'#{i}: English hedges ("{HEDGE_EN.search(e).group(0)}"), Turkish may state it as fact')
    print('\n'.join(warn) or f'{t}: no warnings')
    return warn

def discover():
    """Add game text files not yet in targets.json (scenarios and item tables of newly downloaded boxes)."""
    known = {c['hash'] for c in TARGETS.values()}; added = []
    for p in sorted(p for d in GAMES.values() for p in glob.glob(f'{d}/*/*/*')):
        h = os.path.basename(p)
        if h in known or h in {c['hash'] for c in TARGETS.values()} or os.path.getsize(p) > 20_000_000: continue
        blob = open(p, 'rb').read()
        if blob.count(b'\n\x02fr\x12') < 20: continue
        for layout in ('f11', 'top'):
            try:
                ents, rebuild = entries(blob, layout)
                L = [x for x in (langs(v) for f, w, v in ents if w == 2) if x]
                if not L or rebuild([v for f, w, v in ents]) != blob: continue
            except Exception:
                continue
            name = next((l[1].get('en') for l in L if (l[0] or '').startswith('Scenario.Name')), None)
            if not name and any((l[0] or '').startswith('DB.Item.InGameName') for l in L):
                name = 'items ' + L[0][1].get('en', h[:8])
            if not name: break  # other text (e.g. voice-over map): skip
            slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
            while slug in TARGETS: slug += '-2'
            TARGETS[slug] = {'title': name, 'hash': h, 'layout': layout}; added.append(slug); break
    json.dump(TARGETS, open(f'{HERE}/targets.json', 'w'), ensure_ascii=False, indent=1)
    print('added:', ', '.join(added) if added else 'nothing new (download more boxes in the app first)')

def apply(args):
    dry = '--dry-run' in args
    ts = [a for a in args if a != '--dry-run'] or [t for t in TARGETS if started(t)]
    if not dry and subprocess.run(['pgrep', '-il', 'destinies'], capture_output=True).stdout.strip():
        sys.exit('Destinies is running: quit it first. Nothing written.')
    for t in ts:
        if not installed(t): print(f'{t}: not downloaded in the game, skipped'); continue
        for g in installed(t):
            old = open(game_path(t, g), 'rb').read(); new = build(t, old)
            if dry: print(t, g, 'same as game file' if old == new else 'differs from game file'); continue
            shutil.copy2(game_path(t, g), f'{tdir(t)}/game-before-apply.{g}.bin')
            open(game_path(t, g), 'wb').write(new)
            print(t, '->', g)
    if dry: return
    print('written into game')

if __name__ == '__main__':
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else 'status'), sys.argv[2:]
    if cmd == 'status': status()
    elif cmd == 'setup': setup(args[0])
    elif cmd == 'discover': discover()
    elif cmd == 'check': check(args[0], args[1])
    elif cmd == 'apply': apply(args)
    elif cmd == 'fix': fix(args[0], args[1:])
    elif cmd == 'lint': lint(args[0])
    elif cmd == 'screens': screens(args[0], args[1] if len(args) > 1 else None)
    elif cmd == 'changes': changes(args[0], args[1] if len(args) > 1 else 'HEAD')
    else: sys.exit(__doc__)
