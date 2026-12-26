"""Real maps from Natural Earth coastlines (public domain, via the world-atlas package)."""
import json, math, os
import cairo
from rig import cel, flat, line, curve, P, jag, blob, shade, lite, dark, col, INK, ellipse_path
import os as _o
W, H = (2400, 1920) if _o.environ.get("HF_WIDE") else (1080, 1920)
_c = {}
def rings(res, polar=False):
    if (res, polar) in _c: return _c[res, polar]
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', f'land-{res}.json')))
    (sx, sy), (tx, ty) = d['transform']['scale'], d['transform']['translate']
    arcs = []
    for a in d['arcs']:
        x = y = 0; o = []
        for dx, dy in a: x += dx; y += dy; o.append((x * sx + tx, y * sy + ty))
        arcs.append(o)
    out = []
    def ring(ix):
        r = []
        for i in ix: seg = arcs[i] if i >= 0 else arcs[~i][::-1]; r += seg[1:] if r else seg
        # undo the jump at the date line, and close Antarctica over the pole
        o = [r[0]]; off = 0
        for (a, _), (x, y) in zip(r, r[1:]):
            if x - a > 180: off -= 360
            elif a - x > 180: off += 360
            o.append((x + off, y))
        if abs(o[-1][0] - o[0][0]) > 180 and not polar: o += [(o[-1][0], -90), (o[0][0], -90)]
        return o
    for g in d['objects']['land']['geometries']:
        for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]): out.append([ring(r) for r in poly])
    _c[res, polar] = out; return out

LAKES = [
 [(31.7,-.5),(32.5,.2),(33.8,.3),(34.2,-.2),(34,-1.2),(33.6,-2.2),(32.8,-2.5),(31.9,-2.6),(31.75,-1.6)],
 [(-87.5,41.7),(-86.6,41.9),(-86.2,42.8),(-86.5,43.7),(-86.2,44.7),(-85.3,45.4),(-85,45.8),(-86,45.95),(-87,45.7),(-87.9,44.6),(-87.7,43.8),(-87.9,43),(-87.8,42.3)],
 [(-92,46.7),(-90.8,46.9),(-89,46.9),(-88,47.4),(-87.4,46.5),(-86,46.6),(-84.8,46.5),(-84.7,47),(-85,47.8),(-86.5,48.7),(-88.3,48.8),(-89.5,48)],
 [(-84.4,45.9),(-83.4,45.2),(-83.3,44.4),(-83.8,43.7),(-82.5,43),(-81.7,43.4),(-81.5,44.7),(-80.2,44.6),(-80.5,45.5),(-82,46.1)],
 [(-83.3,41.8),(-82.5,41.5),(-81.3,41.8),(-79.2,42.6),(-79,42.85),(-80.3,42.7),(-81.8,42.5),(-83,42.1)],
 [(-79.7,43.3),(-78,43.35),(-76.3,43.6),(-76.4,44.1),(-77.8,43.95),(-79.3,43.7)]]
THAMES = [(-1.25,51.75),(-1.1,51.6),(-.97,51.46),(-.75,51.55),(-.6,51.48),(-.45,51.39),(-.3,51.42),(-.22,51.48),(-.12,51.50),(-.05,51.505),(0,51.49),(.08,51.51),(.25,51.46),(.45,51.46),(.62,51.5)]

# story -> row -> (centre lon, centre lat, degrees across, [(label, lon, lat, pinned)], route)
MAPS = {
    '207': {1: (-118.5, 44.0, 26, [('Idaho', -115.2, 45.0, 1), ('California', -119.8, 37.4, 0), ('Pacific Ocean', -127.6, 42.5, 0)], None)},
    '208': {1: (3.2, 47.4, 11, [('Paris', 2.35, 48.86, 0), ('Savigny', 4.45, 46.95, 1), ('France', 1.2, 46.6, 0)], None)},
 '195': {1: (3, 58, 26, [('Edinburgh', -3.19, 55.95, 1), ('Oslo', 10.75, 59.91, 0), ('Norway', 8.5, 61.6, 0)], None)},
 '196': {1: (2.6, 46.6, 16, [('Autun', 4.3, 46.95, 1), ('Paris', 2.35, 48.86, 0), ('France', 1.6, 44.9, 0)], None)},
 '197': {1: (-73.9, 40.7, 3.2, [('Manhattan', -73.97, 40.78, 1), ('Long Island', -72.9, 40.85, 0), ('New Jersey', -74.7, 40.4, 0)], None)},
 '198': {1: (6.5, 48.6, 16, [('Strasbourg', 7.75, 48.58, 1), ('Paris', 2.35, 48.86, 0), ('Holy Roman Empire', 10.4, 50.8, 0)], None)},
 '199': {1: (-81.4, 42.0, 7, [('Cleveland', -81.69, 41.5, 1), ('Lake Erie', -81.0, 42.35, 0), ('Ohio', -82.2, 40.4, 0)], None)},
 '200': {1: (-105.5, 39, 24, [('Fruita', -108.73, 39.16, 1), ('Denver', -104.99, 39.74, 0), ('Colorado', -105.4, 37.6, 0)], None)},
 '201': {4: (-75.3, 42.4, 8, [('Cardiff', -76.14, 42.89, 1), ('New York City', -73.9, 40.75, 0), ('New York', -74.8, 43.9, 0)], None)},
 '202': {1: (25.6, 38.2, 11, [('Pharmacusa', 27.09, 37.29, 1), ('Athens', 23.73, 37.98, 0), ('Turkey', 29.0, 39.3, 0)], None)},
 '203': {1: (11.5, 51.4, 14, [('Berlin', 13.4, 52.52, 1), ('East Germany', 12.2, 50.9, 0), ('West Germany', 8.6, 50.2, 0)], None)},
 '204': {1: (131.6, 33.6, 7, [('Nagasaki', 129.87, 32.75, 1), ('Hiroshima', 132.46, 34.39, 1), ('Japan', 131.2, 32.2, 0)], None)},
 '205': {1: (14.4, 40.75, 1.6, [('Pompeii', 14.49, 40.75, 1), ('Vesuvius', 14.43, 40.82, 0), ('Naples', 14.2, 40.88, 0)], None)},
 '206': {1: (12.8, 42.2, 9, [('Rome', 12.48, 41.9, 1), ('Italy', 13.6, 43.2, 0)], None)},
 '194': {1: (-122.42, 37.83, .85, [('Alcatraz', -122.42, 37.827, 1), ('San Francisco', -122.45, 37.72, 0), ('Angel Island', -122.43, 37.87, 0)], None)},
 '189': {1: (122, -28, 30, [('Campion', 118.4, -31.1, 1), ('Perth', 115.86, -31.95, 0), ('Western Australia', 122.5, -25.5, 0)], None)},
 '190': {1: (11.2, 44.6, 5.5, [('Modena', 10.93, 44.65, 1), ('Bologna', 11.34, 44.49, 0), ('Italy', 11.6, 43.6, 0)], None)},
 '191': {1: (39, -5.5, 14, [('Zanzibar', 39.3, -6.15, 1), ('East Africa', 35.6, -5.0, 0)], None)},
 '192': {1: (-91, 38.6, 22, [('St. Louis', -90.2, 38.63, 1), ('Chicago', -87.65, 41.85, 0), ('Missouri', -92.6, 38.0, 0)], None)},
 '193': {1: (-84.2, 37.9, 13, [('Olympia Springs', -83.7, 38.05, 1), ('Kentucky', -85.6, 37.2, 0)], None)},
 '62': {1: (-1.0, 52.0, 8, [('London', -.12, 51.5, 1), ('England', -1.4, 53.0, 0)], None)},
 '63': {1: (-74.7, 40.2, 5, [('Trenton', -74.76, 40.22, 1), ('Philadelphia', -75.4, 39.8, 0), ('New York City', -73.9, 40.95, 0)], None)},
 '64': {1: (137.5, 36.5, 20, [('Nagoya', 136.9, 35.18, 1), ('Japan', 139.8, 39.4, 0)], None)},
 '65': {1: (-73.9, 40.9, 7, [('New York City', -74.0, 40.75, 1)], None)},
 '58': {1: (-74.2, 41.6, 7, [('West Point', -73.96, 41.39, 1), ('New York City', -74.0, 40.71, 0)], None)},
 '59': {1: (-70.6, 42.2, 6, [('Boston', -71.06, 42.36, 1), ('Plymouth', -70.67, 41.96, 0)], None)},
 '61': {1: (-98, 41, 52, [('Colorado Springs', -104.8, 38.83, 1), ('Canada', -100, 57, 0)], None)},
 '06': {1: (-.1, 51.5, 2.6, [('London', -.12, 51.5, 1), ('River Thames', .1, 51.36, 0)], None)},
 '07': {1: (120.7, 13.6, 8, [('Lubang Island', 120.12, 13.77, 1), ('Manila', 121.0, 14.6, 0), ('Philippines', 121.6, 11.9, 0)], None)},
 '08': {1: (14.4, 49.8, 20, [('Prague', 14.42, 50.09, 1), ('Vienna', 16.37, 48.2, 0), ('Bohemia', 13.6, 49.0, 0)], None)},
 '10': {1: (4.2, 49.0, 11, [('Argonne Forest', 5.0, 49.25, 1), ('Paris', 2.35, 48.86, 0), ('France', 3.2, 47.0, 0)], None)},
 '11': {1: ('polar', -45, 0, [('Weddell Sea', -40, -73, 1), ('Antarctica', 40, -84, 0)], None)},
 '14': {1: (14, 18, 62, [('Mali Empire', -5, 14, 1), ('Cairo', 31.2, 30, 0), ('Mecca', 39.8, 21.4, 0)], [(-8, 12), (-3, 17), (5, 22), (16, 27), (31.2, 30), (35, 27), (39.8, 21.4)]), 6: (4, 32, 60, [], None)},
 '16': {1: (-2.6, 54.0, 11, [('Glasgow', -4.25, 55.86, 0), ('London', -.13, 51.5, 1)], [(-.13, 51.5), (-1.5, 53.4), (-2.8, 54.9), (-4.25, 55.86)])},
 '17': {1: (35.5, -3.6, 15, [('Lake Victoria', 33, -1.1, 0), ('Kashasha', 31.5, -1.2, 1), ('Tanganyika', 35, -6.2, 0)], None), 5: (32.6, -1.6, 6, [('Kashasha', 31.5, -1.2, 1), ('Nshamba', 31.55, -2.5, 0), ('Lake Victoria', 33.1, -.7, 0)], None)},
 '18': {1: (26, 55, 50, [('Moscow', 37.6, 55.75, 1), ('Amsterdam', 4.9, 52.4, 0)], None)},
 '19': {1: (14, 41, 34, [('Rome', 12.5, 41.9, 1), ('Roman Empire', 17, 47.3, 0)], None)},
 '20': {1: (113.5, 17, 24, [('Guangzhou', 113.3, 23.1, 0), ('China', 112, 27, 0), ('South China Sea', 114, 16, 1)], None)},
 '21': {1: (106.0, -5.6, 16, [('Krakatoa', 105.42, -6.1, 1), ('Sumatra', 102.4, -2.6, 0), ('Java', 109.6, -8.9, 0)], None), 4: (15, 15, 200, [('Krakatoa', 105.42, -6.1, 1), ('London', -.1, 51.5, 0), ('New York', -74, 40.7, 0)], None)},
 '22': {1: (-.1, 51.5, 2.0, [('London', -.12, 51.51, 1), ('River Thames', .1, 51.38, 0)], None)},
 '23': {1: (138.6, 36.2, 14, [('Tokyo', 139.7, 35.66, 1), ('Japan', 137.6, 38.6, 0)], None)},
 '24': {1: (-156.5, 63.4, 30, [('Nome', -165.4, 64.5, 1), ('Nenana', -149.1, 64.56, 0), ('Alaska', -154, 67.2, 0)], [(-149.1, 64.56), (-152, 65.2), (-155.5, 64.7), (-158.7, 64.3), (-160.8, 63.9), (-162, 64.5), (-165.4, 64.5)])},
 '25': {1: (5.1, 52.3, 6.4, [('Haarlem', 4.64, 52.38, 1), ('The Netherlands', 5.7, 51.75, 0)], None)},
 '26': {1: (6, 41.6, 24, [('Spain', -2.4, 40, 0), ('The Alps', 8.2, 46.5, 0), ('Rome', 12.5, 41.9, 1), ('Carthage', 10.3, 36.85, 0)], [(-1, 37.6), (-.6, 39.4), (2.2, 41.7), (3.1, 42.8), (4.7, 44.0), (6.5, 45.1), (7.7, 45.07)]), 7: (14.6, 41.6, 12, [('Cannae', 16.15, 41.3, 1), ('Rome', 12.5, 41.9, 0)], None)},
 '27': {1: (23.0, 38.2, 6.4, [('Athens', 23.73, 37.98, 1), ('Corinth', 22.6, 37.7, 0), ('Greece', 22.2, 39.5, 0)], None)},
 '28': {1: (3, 47.4, 17, [('Paris', 2.35, 48.86, 1), ('France', 2.5, 46.4, 0)], None)},
 '29': {1: (-20, 63, 76, [('Greenland', -42, 70, 0), ('Iceland', -18.5, 65, 1), ('Norway', 8, 61, 0)], [(8, 61), (-4, 62.5), (-18.5, 64.2)])},
 '30': {1: (-106, 42.5, 40, [('Wyoming', -107.5, 43, 1), ('The American West', -109, 37.5, 0)], None)},
 '31': {1: (-.1, 51.5, 1.5, [('Pudding Lane', -.085, 51.51, 1), ('River Thames', .12, 51.4, 0)], None)},
 '32': {1: (-122.42, 37.83, .85, [('Alcatraz', -122.42, 37.827, 1), ('San Francisco', -122.45, 37.72, 0)], None)},
 '33': {1: (-36, 44, 100, [('Paris', 2.35, 48.86, 1), ('Philadelphia', -75.2, 39.95, 0)], [(2.35, 48.86), (-20, 49), (-50, 45), (-75.2, 39.95)])},
 '34': {1: (80, 14, 100, [('Malindi', 40.1, -3.2, 0), ('Bengal', 90.5, 23, 0), ('Nanjing', 118.8, 32, 1)], [(40.1, -3.2), (52, 2), (72, 7), (80, 5), (88, 14), (90.5, 21.5), (93, 14), (97, 6), (103.5, 1.2), (108, 7), (115, 18), (122.5, 28), (119.5, 32)])},
 '35': {1: (-89.4, 40.2, 15, [('New Salem', -89.85, 39.98, 1), ('Chicago', -87.65, 41.85, 0), ('Illinois', -89.0, 38.6, 0)], None)},
 '36': {1: (-88.6, 43.4, 14, [('Milwaukee', -87.9, 43.04, 1), ('Wisconsin', -90.0, 44.8, 0)], None)},
 '37': {1: (-84, 36.5, 26, [('The Hermitage', -86.61, 36.21, 1), ('Washington', -77.0, 38.9, 0), ('Tennessee', -86, 34.6, 0)], None)},
 '38': {1: (117, -5.5, 24, [('Mount Tambora', 118, -8.25, 1), ('Indonesia', 114, -1.5, 0)], None)},
 '39': {1: (42, 57, 46, [('Moscow', 37.6, 55.75, 1), ('Soviet Union', 47, 63, 0)], None)},
 '40': {1: (-121.9, 37.6, 2.6, [('Sunol', -121.89, 37.59, 1), ('San Francisco', -122.45, 37.77, 0), ('California', -121.4, 38.3, 0)], None)},
 '41': {1: (-17, 38.5, 30, [('Azores', -25.7, 37.8, 0), ('Portugal', -8.4, 39.8, 0), ('Mary Celeste', -17.25, 38.33, 1)], None)},
 '42': {1: (-76.4, 35.8, 4.6, [('Roanoke Island', -75.67, 35.89, 1), ('North Carolina', -77.4, 35.3, 0)], None), 7: (-75.8, 35.55, 2.2, [('Roanoke', -75.67, 35.89, 0), ('Croatoan', -75.6, 35.25, 1)], [(-75.67, 35.89), (-75.45, 35.6), (-75.6, 35.25)])},
 '43': {1: (.4, 51.3, 2.8, [('Paddock Wood', .39, 51.18, 1), ('London', -.12, 51.5, 0)], None)},
 '44': {1: (11.4, 42.9, 11, [('Pisa', 10.4, 43.72, 1), ('Rome', 12.5, 41.9, 0), ('Italy', 13.1, 43.2, 0)], None)},
 '45': {1: (-108, 40, 36, [('St. Joseph', -94.85, 39.77, 0), ('Sacramento', -120.9, 38.58, 1)], [(-94.85, 39.77), (-99, 40.7), (-104.5, 42.2), (-108.5, 42.4), (-111.9, 40.76), (-116, 39.6), (-119.77, 39.16), (-121.49, 38.58)])},
 '46': {1: (3, 47.4, 17, [('Paris', 2.35, 48.86, 1), ('France', 2.5, 46.4, 0)], None)},
 '47': {1: (50, 32.5, 34, [('Hamadan', 48.5, 34.8, 1), ('Iran', 54.5, 31.6, 0)], None), 5: (14, 41.6, 13, [('Monte Cassino', 13.81, 41.49, 1), ('Rome', 12.5, 41.95, 0), ('Italy', 15.6, 40.6, 0)], None)},
 '48': {1: (-123.1, 48.55, 2.5, [('San Juan Island', -123.08, 48.53, 1), ('Vancouver Island', -123.8, 48.85, 0), ('Washington', -122.25, 48.2, 0)], None)},
 '49': {1: (-84, 16, 24, [('Poyais', -85, 15.9, 1), ('Honduras', -86.8, 14.6, 0), ('Jamaica', -77.4, 18.6, 0)], None)},
 '50': {2: (-1.4, 50.8, 5, [('Southampton', -1.4, 50.9, 1), ('England', -1.4, 51.8, 0)], None), 6: (24.5, 38, 10, [('Britannic', 24.28, 37.7, 1), ('Athens', 23.73, 38.05, 0), ('Aegean Sea', 25.4, 39, 0)], None)},
 '51': {1: (11.5, 51.2, 17, [('Berlin', 13.4, 52.52, 1), ('Germany', 10, 50.4, 0)], None)},
 '52': {1: (-.1, 51.5, 2.0, [('Berners Street', -.136, 51.517, 1), ('River Thames', .1, 51.36, 0)], None)},
 '53': {1: (.6, 52.2, 5, [('Woolpit', .89, 52.22, 1), ('London', -.12, 51.5, 0), ('England', -.9, 52.6, 0)], None)},
 '54': {1: (-122.6, 46.6, 7, [('Seattle', -122.33, 47.6, 1), ('Portland', -122.68, 45.52, 0), ('Washington', -120.8, 46.9, 0)], [(-122.68, 45.52), (-122.75, 46.2), (-122.6, 47), (-122.33, 47.6)])},
 '55': {1: (18, 51.5, 34, [('Tilsit', 21.9, 55.08, 1), ('Paris', 2.35, 48.86, 0), ('Russia', 30.5, 55, 0)], None)},
 '56': {1: (-70.95, 42.3, 2.4, [('Boston', -71.05, 42.37, 1), ('Massachusetts', -71.5, 42.1, 0)], None)},
 '57': {1: (11.6, 55.4, 9, [('Rostock', 12.1, 54.09, 1), ('Denmark', 9.2, 56.1, 0), ('Germany', 10.2, 53.3, 0)], None)},
}
Z0 = .62     # the map starts zoomed out by this factor and flies in
YEAR = 0
_top = {}
def topo(name, obj):
    if name in _top: return _top[name]
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', name))); (sx, sy), (tx, ty) = d['transform']['scale'], d['transform']['translate']; arcs = []
    for a in d['arcs']:
        x = y = 0; o = []
        for dx, dy in a: x += dx; y += dy; o.append((x * sx + tx, y * sy + ty))
        arcs.append(o)
    use, polys = {}, []
    for g in d['objects'][obj]['geometries']:
        P_ = g.get('arcs') or []; P_ = P_ if g['type'] == 'MultiPolygon' else [P_]; seen = set(); rs = []
        for poly in P_:
            for r in poly: seen |= {i if i >= 0 else ~i for i in r}
            if poly:
                q = []
                for i in poly[0]: seg = arcs[i] if i >= 0 else arcs[~i][::-1]; q += seg[1:] if q else seg
                rs.append(q)
        for i in seen: use[i] = use.get(i, 0) + 1
        polys.append((g.get('properties', {}).get('name'), rs))
    _top[name] = ([arcs[i] for i, n in use.items() if n > 1], polys); return _top[name]
def inside(p, r):
    x, y = p; k = False
    for (a, b), (c_, d) in zip(r, r[1:] + r[:1]):
        if (b > y) != (d > y) and x < (c_ - a) * (y - b) / (d - b) + a: k = not k
    return k
class GeoMap:
    def __init__(self, sp):
        cx, cy, deg, labs, self.route = sp; BIGL.update(q[0].upper() for q in labs if q[3] == 2); self.labels = [(*q[:3], q[3] == 1) for q in labs]; self.sp = (cx, cy, deg, self.labels, self.route)
        self.K = 1 / Z0
        self.pw, self.ph = int(W * self.K), int(H * self.K)
        if cx == 'polar':
            R = 13.2
            self.xy = lambda lo, la: (W / 2 + (90 + la) * R * math.sin(math.radians(lo)), H * .53 - (90 + la) * R * math.cos(math.radians(lo)))
        else:
            k = (1300 if W > 1080 else W) / deg; my = lambda la: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(max(-80, min(83.5, la))) / 2)))
            m0 = my(cy); self.xy = lambda lo, la: (W / 2 + (lo - cx) * k, H * .5 - (my(la) - m0) * k)
        self.polar = cx == 'polar'; self.deg = deg if deg else 60
        self.surf = self.draw()
    def borders(self, c, land, x0, x1, y0, y1):
        """Country and state lines, with the place the story is about picked out."""
        pin = next(((q[1], q[2]) for q in self.labels if q[3]), None); c.save(); land(c); c.clip(); hit = None; sets = []
        if self.deg <= 60: sets.append(('us-states.json', 'states', 3.2))
        sets.append(('countries.json', 'countries', 4.6))
        for name, obj, w in sets:
            mesh, polys = topo(name, obj)
            if pin and hit is None and self.deg <= 45: hit = next((q for n, rs in polys for q in [rs] if any(inside(pin, r) for r in rs)), None)
        if hit:
            for r in hit:
                for i, q in enumerate(r): (c.line_to if i else c.move_to)(*self.xy(*q))
                c.close_path()
            c.set_source_rgba(*col('#f0a848'), .55); c.fill()
        for name, obj, w in sets:
            for a in topo(name, obj)[0]:
                q = [self.xy(*z) for z in a]
                if max(z[0] for z in q) < x0 or min(z[0] for z in q) > x1 or max(z[1] for z in q) < y0 or min(z[1] for z in q) > y1 or max(z[0] for z in q) - min(z[0] for z in q) > 4 * W: continue
                for i, z in enumerate(q): (c.line_to if i else c.move_to)(*z)
            c.set_source_rgba(*col('#8a5a3c'), .8); c.set_line_width(w); c.set_dash([16, 9]); c.stroke(); c.set_dash([])
        c.restore()
    def draw(self):
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.pw, self.ph); c = cairo.Context(S)
        c.set_source_rgb(*col('#6fb6cc')); c.paint()
        c.translate(self.pw / 2 - W / 2, self.ph / 2 - H / 2)
        x0, x1, y0, y1 = W / 2 - self.pw / 2, W / 2 + self.pw / 2, H / 2 - self.ph / 2, H / 2 + self.ph / 2
        res = '10m' if self.deg <= 20 and not self.polar else '50m'
        paths = []
        for poly in rings(res, self.polar):
            if self.polar and max(q[1] for q in poly[0]) > -45: continue
            for sh in ((0,) if self.polar else (0, -360, 360)):
                pts = [[self.xy(q[0] + sh, q[1]) for q in r if not (self.polar and q[1] < -89.5)] for r in poly]
                xs = [p[0] for p in pts[0]]; ys = [p[1] for p in pts[0]]
                if max(xs) < x0 or min(xs) > x1 or max(ys) < y0 or min(ys) > y1: continue
                if max(xs) - min(xs) < 2.5 and max(ys) - min(ys) < 2.5: continue
                paths.append(pts)
        def land(ctx):
            for pts in paths:
                for r in pts:
                    if len(r) < 3: continue
                    ctx.move_to(*r[0]); lx, ly = r[0]
                    for q in r[1:]:
                        if abs(q[0] - lx) + abs(q[1] - ly) > 1.6: ctx.line_to(*q); lx, ly = q
                    ctx.close_path()
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for w, k in ((74, '#7dc0d4'), (44, '#8fcbdc'), (20, '#a8d9e4')): land(c); c.set_source_rgb(*col(k)); c.set_line_width(w); c.stroke()
        c.save(); c.translate(10, 12); land(c); c.set_source_rgba(.1, .2, .3, .35); c.fill(); c.restore()
        ld = '#f2f4f6' if self.polar else '#ecd6a4'
        land(c); c.set_source_rgb(*shade(ld)); c.fill()
        c.save(); land(c); c.clip(); c.translate(9, -9); land(c); c.set_source_rgb(*col(ld)); c.fill(); c.restore()
        import random; rnd = random.Random(4)
        c.save(); land(c); c.clip()
        for _ in range(260):
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
            line(c, [(x - 12, y), (x, y - 11), (x + 12, y)] if rnd.random() < .45 else [(x - 9, y), (x + 9, y)], lw=3, c=dark(ld, .14))
        c.restore()
        if YEAR >= 1800 and not self.polar: self.borders(c, land, x0, x1, y0, y1)
        land(c); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()
        if not self.polar:
            for lk in LAKES:
                q = [self.xy(*p) for p in lk]
                if all(x0 < x < x1 for x, _ in q) and self.deg < 60:
                    from rig import poly_path; flat(c, poly_path(q, smooth=True), '#8fcbdc', lw=4)
            if self.deg < 4 and abs(self.sp[0]) < 1:
                q = [self.xy(*p) for p in THAMES]
                for w, k in ((30, INK), (21, '#7dc0d4')):
                    c.move_to(*q[0])
                    for i in range(1, len(q) - 1): c.curve_to(*q[i], *q[i], (q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2)
                    c.line_to(*q[-1]); c.set_source_rgb(*col(k)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            if abs(self.sp[0] + 122.42) < .01:
                cel(c, blob(*self.xy(-122.423, 37.8267), 26, 17, 8, .12, 3), '#cdb184', lw=5)
        for _ in range(26):
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
            if not any_in(c, land, x, y): curve(c, (x - 22, y), (x - 12, y - 10), (x - 4, y - 10), (x, y), lw=3.5, c='#c8e8ee'); curve(c, (x, y), (x + 8, y - 10), (x + 16, y - 10), (x + 24, y), lw=3.5, c='#c8e8ee')
        S.flush(); return S
    def paint(self, ctx, t, text, tw):
        u = min(1, t / 2.6); u = 1 - (1 - u) ** 3
        z = Z0 + (1 - Z0) * u + min(.06, t * .008)
        pin = next(((lo, la) for _, lo, la, p in self.labels if p), None)
        px, py = self.xy(*pin) if pin else (W / 2, H / 2)
        # keep the pin inside the picture while zooming
        fx, fy = W / 2 + (px - W / 2) * .5, H / 2 + (py - H / 2) * .5
        m = lambda x, y: (W / 2 + (x - fx) * z + (fx - W / 2) * (1 - (1 - u) * .0) * 1, H / 2 + (y - fy) * z + (fy - H / 2))
        ctx.save(); ox, oy = m(W / 2 - self.pw / 2, H / 2 - self.ph / 2); ctx.set_source_rgb(*col('#6fb6cc')); ctx.paint(); ctx.translate(ox, oy); ctx.scale(z, z); ctx.set_source_surface(self.surf, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
        if self.route:
            q = [m(*self.xy(*p)) for p in self.route]; L = [0]
            for a, b in zip(q, q[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
            goal = L[-1] * min(1, max(0, (t - .8) / 2.6)); pts = [q[0]]
            for i in range(1, len(q)):
                if L[i] <= goal: pts.append(q[i])
                else:
                    f = (goal - L[i - 1]) / max(1, L[i] - L[i - 1]); pts.append((q[i - 1][0] + (q[i][0] - q[i - 1][0]) * f, q[i - 1][1] + (q[i][1] - q[i - 1][1]) * f)); break
            ctx.set_dash([26, 20]); line(ctx, pts, lw=17); line(ctx, pts, lw=10, c='#d8323c'); ctx.set_dash([])
            flat(ctx, ellipse_path(*pts[-1], 15, 15), '#d8323c', lw=5)
        # settle label spots once, at the final zoom, so nothing overlaps and nothing jumps
        z1 = 1.0; fin = lambda x, y: (x + (x - fx) * (z1 - 1), y + (y - fy) * (z1 - 1))
        if not hasattr(self, 'spots'):
            taken = [(60, 60, W - 60, 400), (60, 1440, W - 60, 1580)]; self.spots = {}
            hit = lambda r: any(r[0] < q[2] and r[2] > q[0] and r[1] < q[3] and r[3] > q[1] for q in taken)
            for i in sorted(range(len(self.labels)), key=lambda i: -self.labels[i][3]):
                s, lo, la, p = self.labels[i]; x, y = fin(*self.xy(lo, la)); s = s.upper(); sz = 68 if p else 50; w = tw(ctx, s, sz, 'Bangers')
                if p: taken.append((x - 62, y - 195, x + 62, y + 12))
                for dx, dy in (((0, 78), (0, 130), (-w / 2 - 80, -60), (w / 2 + 80, -60)) if p else ((0, 16) if s in BIGL else (0, -26), (0, 62), (w / 2 + 34, 16), (-w / 2 - 34, 16), (0, -90), (0, 120), (0, -160), (0, 190), (0, -240), (0, 260))):
                    xx = min(max(x + dx, w / 2 + 44), W - w / 2 - 44); r = (xx - w / 2 - 14, y + dy - sz * .86, xx + w / 2 + 14, y + dy + 14)
                    if not hit(r): break
                taken.append(r); self.spots[i] = (xx - x, dy)
        for i, (s, lo, la, p) in enumerate(self.labels):
            x, y = m(*self.xy(lo, la)); s = s.upper(); sz = 68 if p else 50; w = tw(ctx, s, sz, 'Bangers'); ox, oy = self.spots[i]
            a = min(1, max(0, (t - .2 - i * .12) / .3))
            if a <= 0: continue
            if p:
                b = abs(math.sin(min(t, 1.6) * 4)) * 60 * max(0, 1 - t / 1.6)
                for q in range(3 if self.deg > 150 else 1):
                    f = (t * (.35 if self.deg > 150 else .8) + q / 3) % 1; r = 26 + (900 if self.deg > 150 else 44) * f
                    ctx.save(); ctx.translate(x, y); ctx.scale(1, .5 if self.deg <= 150 else 1); ctx.new_sub_path(); ctx.arc(0, 0, r, 0, 7); ctx.restore(); ctx.set_source_rgba(.85, .2, .22, .75 * (1 - f)); ctx.set_line_width(9 if self.deg > 150 else 7); ctx.stroke()
                cel(ctx, P(('M', x, y - b), ('C', x - 20, y - 50 - b, x - 56, y - 74 - b, x - 56, y - 118 - b), ('C', x - 56, y - 190 - b, x + 56, y - 190 - b, x + 56, y - 118 - b), ('C', x + 56, y - 74 - b, x + 20, y - 50 - b, x, y - b), ('Z',)), '#e03c44', light=(6, -8)); flat(ctx, ellipse_path(x, y - 118 - b, 22, 22), '#fffaf0', lw=5)
            elif s not in BIGL: flat(ctx, ellipse_path(x, y, 13, 13), '#fffaf0', lw=5)
            xx = min(max(x + ox, w / 2 + 40), W - w / 2 - 40)
            if s in BIGL and not p: text(ctx, s, xx, y + oy, sz, '#7a5230', font='Bangers', stroke=0, shadow=False)
            else: text(ctx, s, xx, y + oy, sz, '#ffffff' if p else '#fff2cc', font='Bangers', stroke=11 if p else 8, shadow=False)
BIGL = {'PHILIPPINES', 'BOHEMIA', 'FRANCE', 'ANTARCTICA', 'TANGANYIKA', 'ROMAN EMPIRE', 'CHINA', 'SUMATRA', 'JAVA', 'JAPAN', 'ALASKA', 'THE NETHERLANDS', 'SPAIN', 'THE ALPS', 'GREECE', 'GREENLAND', 'NORWAY', 'THE AMERICAN WEST', 'ILLINOIS', 'WISCONSIN', 'TENNESSEE', 'INDONESIA', 'SOVIET UNION', 'CALIFORNIA', 'PORTUGAL', 'NORTH CAROLINA', 'ITALY', 'RIVER THAMES', 'LAKE VICTORIA', 'AZORES'}
def any_in(c, land, x, y):
    c.new_path(); land(c); r = any(c.in_fill(x + dx, y) for dx in (-34, 0, 34)); c.new_path(); return r
