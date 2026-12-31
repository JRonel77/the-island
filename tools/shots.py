"""Saves pictures sent by the running game (see tools/stage.js), enlarged by whole numbers only."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import tempfile
D = ROOT+'/game/shots'; NAMES = ('field', 'stall', 'pasture', 'dusk', 'night', 'farm')
def save(name, png):
    """farm = the whole map at real size, used by the drawing page; the others are the player's view at 3x"""
    with tempfile.NamedTemporaryFile(suffix='.png') as t: t.write(png); t.flush(); im = pix.read(t.name)[..., :3]
    os.makedirs(D, exist_ok=True)
    if name == 'farm': pix.write(ROOT+'/world/farm.png', im); pix.write(ROOT+'/world/farm_x3.png', pix.up(im, 3)); return im.shape
    pix.write('%s/%s_x3.png' % (D, name), pix.up(im, 3))
    if name == 'stall':
        r, s = pix.read(ROOT+'/reference/original.png')[..., :3], pix.up(im, 2); h = min(s.shape[0], r.shape[0]-40); pix.write(D+'/beside_reference.png', np.concatenate([r[40:40+h], np.full((h, 12, 3), 255, np.uint8), s[:h]], 1))
    return im.shape
