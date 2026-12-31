"""Keep a copy of the current island game in island/old: python3 tools/keep_copy.py step5-something
The copy gets a save slot of its own, so opening it can never touch the game you are playing. Without a name: gives every old copy its own slot."""
import sys, pathlib
OLD = pathlib.Path(__file__).resolve().parent.parent / 'island' / 'old'
SLOT = b"'the-island-1'"
def own(data, name):
    n = data.count(SLOT)
    if n != 1: sys.exit('%s: expected the save name once, found it %d times' % (name, n))
    return data.replace(SLOT, b"'the-island-old-" + name.encode() + b"'")
if len(sys.argv) > 1:
    name = sys.argv[1]; out = OLD / (name + '.html')
    if out.exists(): sys.exit('%s is already there, choose another name' % out.name)
    out.write_bytes(own((OLD.parent / 'index.html').read_bytes(), name)); print('kept', out.name)
else:
    for p in sorted(OLD.glob('[!.]*.html')):
        d = p.read_bytes()
        if SLOT in d: p.write_bytes(own(d, p.stem)); print('own slot:', p.name)
        else: print('already :', p.name)
