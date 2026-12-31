"""Evening and night as palette swaps: every colour turns into another colour of the same 84, so nothing leaves the palette."""
from sprite import *
import numpy as np
def lab(c):
    c = np.asarray(c, float)/255; c = np.where(c > .04045, ((c+.055)/1.055)**2.4, c/12.92); x = c @ np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089]); f = np.where(x > .008856, np.cbrt(x), 7.787*x+16/116); return np.stack([116*f[...,1]-16, 500*(f[...,0]-f[...,1]), 200*(f[...,1]-f[...,2])], -1)
def swap(mul, add, wl=1.6):
    P = RGB.astype(float); T = np.clip(P*np.array(mul)+np.array(add), 0, 255); a, b = lab(T), lab(P); d = wl*(a[:, None, 0]-b[None, :, 0])**2+(a[:, None, 1]-b[None, :, 1])**2+(a[:, None, 2]-b[None, :, 2])**2; return d.argmin(1).tolist()
DUSK = swap((.93, .76, .70), (6, 0, 4))
# Night is chosen by hand, colour by colour: cool grey-blue grass, dark plum logs, dark olive leaves, a moonlit pond.
_N = """vo0 vo0 ln0 vo0 ln1 vo0 ln2 vo0 ln3 ln0 ln4 vo0 ln5 ln1 ws0 vo0 ws1 ln1 ws2 rs0 ws3 rs1 ws4 rs2 ws5 rs2 wl0 ln1 wl1 rs0 wl2 ws1 wl3 ws2 pa0 ws3 sl4 ws4
or1 ws1 or2 ws2 or3 ws3 or4 ws4 or5 ws4 bk0 ln1 bk1 ws0 bk2 ws1 ss0 vo0 ss1 ln1 ss2 rs0 sl0 rs0 sl1 rs1 sl2 rs2 sl3 rs3 rl4 sk2 rs0 vo0 rs1 ln1 rs2 rs0 rs3 rs1 rs4 rs2
rl0 rs1 rl1 rs2 rl2 rs4 rl3 sk1 pa1 rs3 pa2 rs4 lf0 vo0 lf1 ln4 lf2 ln4 lf3 ln4 lf4 pl0 lf5 sk0 pl0 vo0 pl1 ln4 pl2 ln4 pl3 sk0 sk0 rs0 sk1 rs1 sk2 rs3
wh0 rs3 wh1 sk1 wh2 sk2 wh3 sg0 sg0 sk1 sg1 sk2 rp0 ln1 rp1 ws0 rp2 ws1 rp3 ws2 rp4 rs2 rp5 rs3 ta0 ln1 ta1 rs1 ta2 rs2
gr0 rs0 gr1 rs1 gr2 rs2 gr3 sk0 gr4 sk0 gr5 sk1 sa0 sk1 te0 te0 te1 sg0 te2 sg0""".split()
_M = {int(C[a]): int(C[b]) for a, b in zip(_N[::2], _N[1::2])}; NIGHT = [_M[i] for i in range(len(HEX))]
