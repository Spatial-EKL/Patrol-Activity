"""Tambah/perbarui data/tracks.json dari zip shapefile tracking patroli.
Pemakaian:  python update_tracks.py Tracking_Y3.zip Tracking_Y4.zip
Butuh: pip install pyshp shapely numpy pyproj
Kolom yang dikenali: timestamp/TimeStamp (waktu), Unit_Kerja atau layer (nama unit)."""
import sys, os, re, json, glob, zipfile, tempfile, datetime as dt
import numpy as np, shapefile
from shapely.geometry import LineString
from pyproj import Geod
MULAI = dt.date(2025, 1, 1)          # data sebelum tanggal ini dibuang
TOL = 0.0003                         # penyederhanaan garis (~30 m)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'tracks.json')
geod = Geod(ellps='WGS84')
tracks = json.load(open(OUT)) if os.path.exists(OUT) else []
ada = {(t['t'], t['u'], t['km']) for t in tracks}
tambah = 0
for z in sys.argv[1:]:
    tmp = tempfile.mkdtemp(); zipfile.ZipFile(z).extractall(tmp)
    for shp in glob.glob(os.path.join(tmp, '**', '*.shp'), recursive=True):
        r = shapefile.Reader(shp); f = {x[0].lower(): i for i, x in enumerate(r.fields[1:])}
        for i in range(len(r)):
            try: s = r.shape(i)
            except Exception: continue
            if not s.points: continue
            rec = r.record(i); ts = str(rec[f['timestamp']]).strip()
            m = re.match(r'(\d{4})[-/](\d\d)[-/](\d\d)', ts)
            if not m: continue
            d = dt.date(*map(int, m.groups()))
            if d < MULAI: continue
            nm = str(rec[f['unit_kerja']]) if 'unit_kerja' in f else str(rec[f['layer']]) if 'layer' in f else ''
            u = 'U3' if ('III' in nm) else 'U1'
            p = np.array(s.points)[:, :2]; km = round(geod.line_length(p[:, 0], p[:, 1]) / 1000, 2)
            if (ts, u, km) in ada: continue
            c = LineString(p).simplify(TOL).coords
            tracks.append({'t': ts, 'd': str(d), 'u': u, 'km': km, 'c': [[round(x, 5), round(y, 5)] for x, y in c]})
            ada.add((ts, u, km)); tambah += 1
tracks.sort(key=lambda t: t['t'])
json.dump(tracks, open(OUT, 'w'), separators=(',', ':'))
print(f'{tambah} jalur baru ditambahkan, total {len(tracks)} jalur -> {OUT}')
