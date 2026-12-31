"""The calendar in numbers: warmth, crop days, tides, water power and wood supply."""
import math
SEASONS = ['Spring', 'Summer', 'Autumn', 'Winter']
def warmth(day, height=0):                                        # day 0 = spring 1; mean air temperature in C
    return 14 - 11*math.cos(2*math.pi*(day+13.5)/112) - 6.5*height/1000
# name: (grows above C, warmth points to ripen, salt it stands dS/m or None, water a day L, takes N P K, family, dies below C, fails above C)
CROPS = {'Radish': (4.4, 70, 1.2, 1, (3, 2, 4), 'cabbage', 4, 23), 'Peas': (4.4, 110, 3.4, 1, (-8, 4, 4), 'bean', 3, 21), 'Cabbage': (4.4, 135, 1.8, 2, (12, 4, 9), 'cabbage', 3, 23), 'Barley': (4.4, 155, 8.0, 1, (8, 4, 4), 'grain', 1, 23), 'Wheat': (4.4, 185, 6.0, 1, (10, 5, 5), 'grain', 1, 23.5), 'Carrot': (3.3, 140, 1.0, 1, (5, 3, 9), 'carrot', 3, 23.5), 'Onion': (1.7, 195, 1.2, 1, (6, 4, 6), 'onion', 2, 24),
  'Potato': (7.2, 125, 1.7, 2, (8, 4, 13), 'tomato', 6, 24), 'Pumpkin': (7.2, 170, None, 3, (8, 4, 11), 'pumpkin', 10, 40), 'Tomato': (10, 140, 2.5, 3, (9, 4, 12), 'tomato', 11, 40), 'Soybean': (10, 140, 5.0, 2, (-10, 7, 6), 'bean', 10, 40), 'Rice': (10, 170, 3.0, 5, (9, 4, 5), 'grain', 11, 40), 'Sweet potato': (15.6, 80, 1.5, 1, (4, 3, 12), 'sweet potato', 13, 40)}
def grow(crop, start, height=0):
    base, need, _, _, _, _, cold, hot = CROPS[crop]; s = 0; d = start; got = 0
    while got < need:
        t = warmth(d, height); d += 1; s += 1
        if t < cold or t > hot or s > 70: return None               # too cold, too hot, or it never gets going
        got += max(0, t-base)
    return s
def window(crop, height=0):
    ok = [d for d in range(112) if grow(crop, d, height)]; return ok
def runs(w):
    out = []
    for d in w:
        if out and out[-1][1] == d-1: out[-1][1] = d
        else: out.append([d, d])
    if len(out) > 1 and out[0][0] == 0 and out[-1][1] == 111: out[0][0] = out.pop()[0]          # winter runs on into spring
    return out
name = lambda d: '%s %d' % (SEASONS[d//28 % 4], d % 28 + 1)
TIDE = 14*24/27                                                   # hours from one high tide to the next: 12 h 27 min, so the pattern repeats every 14 days
def level(day, hour):                                             # sea height against its average, m. New moon on day 1, full moon on day 15
    a = .90 + .40*math.cos(4*math.pi*(day-1)/28); return -a*math.cos(2*math.pi*((day-1)*24 + hour - 12)/TIDE)
def open_hours(day, below=-.45, lo=6, hi=24):
    out, on = [], None
    for k in range(int((hi-lo)*12)+1):
        h = lo + k/12; dry = level(day, h) < below
        if dry and on is None: on = h
        if (not dry or k == (hi-lo)*12) and on is not None: out.append((on, h)); on = None
    return out
if __name__ == '__main__':
    for s in range(4): print(SEASONS[s], [round(warmth(s*28+d), 1) for d in (0, 9, 18, 27)], '300 m', [round(warmth(s*28+d, 300), 1) for d in (0, 27)])
    for c in CROPS:
        w = window(c); w3 = window(c, 300); print('%-12s' % c, 'sow', (' + '.join(name(a)+' to '+name(b) for a, b in runs(w))) if w else None, 'days', {name(d): grow(c, d) for d in (0, 14, 28, 42, 56, 70)}, '| 300m', ' + '.join(name(a)+' to '+name(b) for a, b in runs(w3)))
    f = lambda h: '%d:%02d' % (int(h), int(h % 1*60))
    for d in (1, 2, 3, 4, 6, 8, 10, 12, 15, 18, 22, 28): print(d, [(f(a), f(b)) for a, b in open_hours(d)])
