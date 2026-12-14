"""Run after 09_all.py from the repository root."""
import hashlib, io, re, unicodedata, zipfile
from pathlib import Path
from urllib.request import urlopen
import numpy as np
import pandas as pd
import shapefile
from pyproj import Transformer
from scipy.spatial import cKDTree

base = Path('final_project')
out = base/'output'
raw = out/'raw'
public = base/'data'/'city'
public.mkdir(exist_ok=True)
resources = {
    'org.csv': 'b879cc87-7f42-4911-8093-d1f055ea9c45',
    'drop.dat': '0263f0ce-403a-45ed-a407-c69285b6cad2',
    'road.dat': 'f8fc1725-b1df-4701-9bdf-c26939904b4e',
}
manifest = []
for name, rid in resources.items():
    url = 'https://data.taipei/api/frontstage/tpeod/dataset/resource.download?rid=' + rid
    path = raw/name
    if not path.exists():
        with urlopen(url, timeout=180) as response:
            path.write_bytes(response.read())
    manifest.append([name,url,hashlib.sha256(path.read_bytes()).hexdigest()])

sales = pd.read_csv(out/'ALL_transactions.csv', dtype=str, keep_default_na=False)
assert sales.row_id.is_unique
org = pd.read_csv(raw/'org.csv', dtype=str).dropna(how='all')
def committee_key(dist, addr):
    a = re.sub(r'\s+', '', unicodedata.normalize('NFKC',addr)).replace('台北市','臺北市')
    a = a.removeprefix('臺北市').removeprefix(dist)
    # Empty lane placeholders occur in the city export.
    a = re.sub(r'(?<!\d)[巷弄]', '', a)
    if re.fullmatch(r'[^號,、~]+?\d+號(?:之\d+)?',a):
        return dist+'|'+a
keys = [committee_key(d,a) for d,a in org[['行政區','管委會設置地址']].dropna().values]
counts = pd.Series(keys).value_counts()
sales['committee_address_hits'] = sales.door_key.map(counts).fillna(0).where(sales.door_key.ne('')).astype('Int64')
drop = pd.read_csv(raw/'drop.dat',encoding='cp950')
assert drop.經度.between(121,122).all() and drop.緯度.between(24,26).all()
drop['x'],drop['y'] = Transformer.from_crs(4326,3826,always_xy=True).transform(drop.經度.values,drop.緯度.values)
drop['site_id'] = np.arange(1,len(drop)+1)
doors = pd.read_csv(out/'all_doors.csv')
xy = doors[['x','y']].to_numpy()
tree = cKDTree(drop[['x','y']].values)
doors['dropoff_m'], ix = tree.query(xy)
doors['site_id'] = ix+1
doors['dropoff_sites_1000m'] = tree.query_ball_point(xy,1000,return_length=True)
with zipfile.ZipFile(raw/'road.dat') as z:
    assert '121.0' in z.read('roadsize2.prj').decode()
    reader = shapefile.Reader(**{k:io.BytesIO(z.read('roadsize2.'+k)) for k in ['shp','shx','dbf']})
    lines = np.array([s.points for s in reader.iterShapes()])
    labels = pd.Series([r['road_width'] for r in reader.iterRecords()])
assert lines.shape == (len(labels),2,2)
width = pd.to_numeric(labels.str.extract(r'^(\d+(?:\.\d+)?)M$',expand=False))
dist, idx = cKDTree(lines.mean(axis=1)).query(xy)
doors['width_marker_distance_m'] = dist
doors['nearby_plan_width_m'] = np.where(dist<=30,width.values[idx],np.nan)
sales = sales.merge(doors[['door_key','dropoff_m','site_id','dropoff_sites_1000m','width_marker_distance_m','nearby_plan_width_m']],how='left',validate='many_to_one')
assert sales.dropoff_m.notna().equals(sales.match_status.eq('unique_door'))
sales.site_id = sales.site_id.astype('Int64')
core = sales[sales.screened.eq('True')].copy()
core['registry_hit'] = core.committee_address_hits.gt(0)
for col in ['waste_distance_m','mrt_distance_m','price_per_ping_10k_ntd']:
    core[col] = pd.to_numeric(core[col])
for group,file in [(['district'],'district'),(['district','building_type'],'district_type')]:
    table = core.groupby(group).agg(sales=('row_id','size'),located=('dropoff_m','count'),
        median_dropoff_m=('dropoff_m','median'),median_truck_m=('waste_distance_m','median'),
        median_mrt_m=('mrt_distance_m','median'),parsed=('registry_hit','count'),
        committee_hits=('registry_hit','sum'),width_within_30m=('nearby_plan_width_m','count'),
        median_price_10k_ping=('price_per_ping_10k_ntd','median'))
    assert table.sales.sum()==len(core)
    table.round(2).to_csv(public/(file+'.csv'),encoding='utf-8-sig')
print(len(org),len(counts),len(drop),len(lines),width.count(),len(sales),len(core),core.registry_hit.sum(),core.nearby_plan_width_m.count(),flush=True)
pd.DataFrame(manifest,columns=['name','url','sha256']).to_csv(public/'sources.csv',index=False)
drop.drop(columns='電話').to_csv(public/'dropoff_sites.csv',index=False,encoding='utf-8-sig')
sales.to_csv(out/'ALL_city.csv',index=False,encoding='utf-8-sig',float_format='%.3f')
