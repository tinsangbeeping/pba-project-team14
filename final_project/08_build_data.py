"""From repository root, after 06_acquire_official_data.R. Python 3.11+, pandas, scipy, pyproj."""
import io, zipfile, re, unicodedata, csv, hashlib
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.spatial import cKDTree
from pyproj import Transformer
base=Path('final_project')
out=base/'output'
raw=out/'raw'
audit=base/'data'/'audit'
audit.mkdir(exist_ok=True)
def write(d,name,folder=out):
    d.to_csv(folder/(name+'.csv'),index=False,encoding='utf-8-sig',float_format='%.9f')
def date(s):
    n=pd.to_numeric(s.where(s.str.fullmatch('[0-9]{5,7}')),errors='coerce')
    return pd.to_datetime((n+19110000).astype('Int64').astype('string'),format='%Y%m%d',errors='coerce')
def floor(s):
    if not re.fullmatch('[一二三四五六七八九十壹貳參肆伍陸柒捌玖拾0-9]+層',s):return np.nan
    s=s[:-1].translate(str.maketrans('一二三四五六七八九壹貳參肆伍陸柒捌玖拾','123456789123456789十'))
    a,sep,b=s.partition('十')
    return int(a or 1)*10+int(b or 0) if sep else int(a)
cols='district target address land_m2 zone rural_zone rural_use roc_date counts floor_raw total_floors_raw building_type_raw main_use material completion_roc area_m2 rooms halls bathrooms partition management_org total_price_ntd unit_price_ntd_m2 parking_type parking_area_m2 parking_price_ntd notes source_id main_area_m2 aux_area_m2 balcony_area_m2 elevator transfer_id'.split()
frames=[]
with zipfile.ZipFile('PBA_2021-2026_data.zip') as outer:
    for name in sorted(outer.namelist()):
        with zipfile.ZipFile(io.BytesIO(outer.read(name))) as z:
            f,=[i for i in z.namelist() if i.lower()=='a_lvr_land_a.csv']
            t=pd.read_csv(z.open(f),dtype=str,keep_default_na=False,skiprows=[1])
            if not frames: header=t.columns
            assert header.equals(t.columns) and header[27]=='編號' and header[22]=='單價元平方公尺'
            t.columns=cols
            t['archive']=name
            t['internal_marker']='|'.join(i for i in z.namelist() if re.fullmatch(r'\d{3}S[1-4]',i))
            frames.append(t)
d=pd.concat(frames,ignore_index=True)
d['sale_date']=date(d.roc_date)
d['completion_date']=date(d.completion_roc)
d['year']=d.sale_date.dt.year.astype('Int64')
d['sale_quarter']=d.sale_date.dt.to_period('Q').astype('string')
d['age_years']=((d.sale_date-d.completion_date).dt.days/365.25).where(d.sale_date>=d.completion_date)
d['price_per_ping_10k_ntd']=pd.to_numeric(d.unit_price_ntd_m2,errors='coerce')*3.305785/10000
d['floor_area_ping']=pd.to_numeric(d.area_m2,errors='coerce')/3.305785
d['building_type']=d.building_type_raw.str.extract('^(公寓|華廈|住宅大樓)',expand=False).map(dict(zip(['公寓','華廈','住宅大樓'],['Walk-up apartment','Mid-rise with elevator','High-rise (11+ floors)'])))
d['explicit_residential']=d.main_use.eq('住家用')
d['special_note']=d.notes.ne('')
d['related_party_flag']=d.notes.str.contains('親友|親屬|關係人|二親等')
d['duplicate_id']=d.source_id.duplicated(False)&d.source_id.ne('')
for col in ['floor','total_floors']:
    d[col]=d[col+'_raw'].map(floor)
d['relative_floor']=(d.floor/d.total_floors).where(d.floor.between(1,d.total_floors))
d['eligible']=(~d.duplicate_id & d.source_id.ne('') & d.year.between(2021,2026)&d.target.isin(['房地(土地+建物)','房地(土地+建物)+車位'])&d.building_type.notna()&d.price_per_ping_10k_ntd.gt(0)&d.floor_area_ping.gt(0)).fillna(False)
write(d.groupby(['archive','internal_marker']).agg(rows=('archive','size'),first=('sale_date','min'),last=('sale_date','max'),eligible=('eligible','sum'),duplicate_rows=('duplicate_id','sum')).reset_index(),'archives',audit)
write(d[d.duplicate_id],'historical_duplicate_review')
write(d,'historical_raw_normalized')
h=d[d.eligible].copy()
assert h.source_id.is_unique
print(len(d),len(h),d.duplicate_id.sum(),h.management_org.value_counts(),h.elevator.value_counts(),h.age_years.describe(),flush=True)
write(h,'historical_transactions')
write(h.groupby(['year','district','building_type']).size().reset_index(name='n'),'historical_coverage')
del frames,d
# Address level only. Do not assign a neighbouring number or collapse distinct subnumbers.
districts='松山區 信義區 大安區 中山區 中正區 大同區 萬華區 文山區 南港區 內湖區 士林區 北投區'.split()
codes={str(63000000+10*i):s for i,s in enumerate(districts,1)}
def key(dist,address):
    a=re.sub(r'\s+','',unicodedata.normalize('NFKC',address)).replace('台北市','臺北市').removeprefix('臺北市').removeprefix(dist)
    m=re.fullmatch(r'([^號,、~]+?\d+號(?:之\d+)?)(?:(?:地下)?[一二三四五六七八九十百0-9]+樓(?:之\d+)?)?',a)
    return dist+'|'+m[1] if m else ''
s=pd.read_csv('data/processed/taipei_residential_sales.csv')
s=s[(s.year==2026)&s.building_group.isin(h.building_type.unique())&(s.FAREA>0)&(s.price_per_ping_10k_ntd>0)&s.DISTRICT.notna()].reset_index(drop=True)
p=pd.read_csv(base/'data/structural_transactions.csv')
assert len(s)==len(p)==338 and s.DISTRICT.equals(p.district) and np.allclose(s.FAREA,p.floor_area_ping) and np.allclose(s.price_per_ping_10k_ntd,p.price_per_ping_10k_ntd)
p['address']=s.LOCATION
for t in (h,p):
    t['door_key']=[key(i,j) for i,j in zip(t.district,t.address)]
keys=set(h.door_key)|set(p.door_key)
w=pd.read_csv(raw/'waste_raw.csv')
# The municipal CSV may contain a latitude stored as text with whitespace
# and one trailing comma. Normalize that formatting only; reject other
# malformed values and retain the coordinate-bound checks below.
latitude_text = w['緯度'].astype('string').str.strip()
latitude_clean = latitude_text.str.replace(r',w['door_key']=[key(i,j) for i,j in zip(w.行政區,w.地點)]
keys.update(w.door_key)
keys.discard('')
matches={}
counts={}
with open(raw/'addresses_raw.csv',encoding='utf-8-sig',newline='') as file:
    reader=csv.reader(file)
    next(reader)
    for row in reader:
        if not row:continue
        assert len(row)==11
        dist=codes[row[1]]
        counts[dist]=counts.get(dist,0)+1
        k=key(dist,''.join(row[4:9]))
        if k in keys and row[9] and row[10]:
            x,y=map(float,row[9:])
            if 285000<x<330000 and 2750000<y<2800000:
                matches.setdefault(k,set()).add((x,y))
assert len(counts)==12
g=pd.DataFrame([(k,*next(iter(v))) for k,v in matches.items() if len(v)==1],columns=['door_key','x','y'])
print(counts,len(g))
m=pd.read_csv(raw/'mrt_raw.csv',encoding='cp950')
tr=Transformer.from_crs(4326,3826,always_xy=True)
for t in (m,w):
    t['x'],t['y']=tr.transform(t.經度,t.緯度)
    assert t.經度.between(121,122).all() and t.緯度.between(24,26).all()
check=w.merge(g,on='door_key',suffixes=('_stop','_door')).drop_duplicates('door_key')
check['offset_m']=np.hypot(check.x_stop-check.x_door,check.y_stop-check.y_door)
write(check.groupby('行政區').offset_m.agg(['size','median','max']).reset_index(),'coordinate_check',audit)
write(check[check.offset_m>100].drop(columns=['車號']),'stop_offset_review')
print(check.offset_m.describe())
assert len(check)>50 and check.offset_m.median()<100
g=g[g.door_key.isin(set(h.door_key)|set(p.door_key))].copy()
for field,new in [('抵達時間','arrival_min'),('離開時間','departure_min')]:
    v=w[field]
    assert (v%100<60).all() and v.between(0,2459).all()
    w[new]=v//100*60+v%100
w['duration_min']=w.departure_min-w.arrival_min
assert w.duration_min.ge(0).all()
w['stop_id']=w.groupby(['經度','緯度']).ngroup()+1
stops=w.drop_duplicates('stop_id')[['stop_id','經度','緯度','x','y']]
write(stops,'waste_stops')
write(w.drop(columns=['車號']),'waste_schedule')
write(m,'mrt_entrances')
xy=g[['x','y']].values
for t,label,r in [(m,'mrt',500),(stops,'waste',300)]:
    tree=cKDTree(t[['x','y']].values)
    dist,ix=tree.query(xy)
    g[label+'_distance_m']=dist
    g[label+'_points_'+str(r)+'m']=tree.query_ball_point(xy,r,return_length=True)
    if label=='waste':g['nearest_stop_id']=t.stop_id.values[ix]
even=w[w.arrival_min>=1080].drop_duplicates(['stop_id','arrival_min'])
g['evening_stop_times_300m']=cKDTree(even[['x','y']].values).query_ball_point(xy,300,return_length=True)
write(g,'door_features')
for flag,pattern in {'balcony_extension_note':'陽台外推','rooftop_note':'頂樓加蓋','other_extension_note':'其他增建','presale_or_split_note':'預售屋|分件登記','auction_note':'拍賣|標售'}.items():
    h[flag]=h.notes.str.contains(pattern)
h['possible_repeat']=h.duplicated(['address','district','roc_date','total_price_ntd','area_m2','floor_raw'],False)
h['after_marker_quarter']=h.sale_quarter>h.internal_marker.map(lambda v:str(int(v[:3])+1911)+'Q'+v[-1])
for t,name in [(p,'snapshot'),(h,'historical')]:
    j=t.merge(g,on='door_key',how='left',validate='many_to_one')
    j['match_status']=np.select([j.x.notna(),j.door_key.eq(''),j.door_key.isin(matches)],['unique_door','unparsed','ambiguous'],default='not_found')
    print(name,j.match_status.value_counts())
    write(j,name+'_spatial')
    write(j.groupby(['district','match_status']).size().unstack(fill_value=0).reset_index(),name+'_matches',audit)
    if name=='historical':
        print(j[['explicit_residential','related_party_flag','possible_repeat','after_marker_quarter']].sum())
        print(j.relative_floor.count(),j.sale_quarter.value_counts().sort_index())
        write(j.groupby('sale_quarter').agg(rows=('source_id','size'),matched=('x','count'),age=('age_years','count'),residential=('explicit_residential','sum'),late=('after_marker_quarter','sum'),repeat_candidates=('possible_repeat','sum')).reset_index(),'periods',audit)
        core=j[j.explicit_residential & ~j.related_party_flag & ~j.possible_repeat & ~j.after_marker_quarter].copy()
        print('residential screen',len(core),'matched',core.x.count(),'age+floor+match',len(core.dropna(subset=['age_years','relative_floor','x'])))
        write(core,'residential_screened')
        write(j[j.after_marker_quarter|j.possible_repeat],'review_sales')
        write(j[j.match_status=='unique_door'].drop_duplicates('door_key').groupby('district').sample(2,random_state=14)[['district','address','door_key','x','y','mrt_distance_m','waste_distance_m']],'manual_check_24')
write(pd.DataFrame([(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(raw.glob('*_raw.csv'))],columns=['file','bytes','sha256']),'sources',audit)
, '', regex=True).str.strip()
normalised = latitude_text.ne(latitude_clean).sum()
if normalised:
    print(f'Normalized {normalised} waste latitude field(s) with a trailing comma.')
w['緯度'] = pd.to_numeric(latitude_clean, errors='raise').astype(float)
assert w['緯度'].notna().all(), 'Missing waste latitude; review source CSV.'
w['door_key']=[key(i,j) for i,j in zip(w.行政區,w.地點)]
keys.update(w.door_key)
keys.discard('')
matches={}
counts={}
with open(raw/'addresses_raw.csv',encoding='utf-8-sig',newline='') as file:
    reader=csv.reader(file)
    next(reader)
    for row in reader:
        if not row:continue
        assert len(row)==11
        dist=codes[row[1]]
        counts[dist]=counts.get(dist,0)+1
        k=key(dist,''.join(row[4:9]))
        if k in keys and row[9] and row[10]:
            x,y=map(float,row[9:])
            if 285000<x<330000 and 2750000<y<2800000:
                matches.setdefault(k,set()).add((x,y))
assert len(counts)==12
g=pd.DataFrame([(k,*next(iter(v))) for k,v in matches.items() if len(v)==1],columns=['door_key','x','y'])
print(counts,len(g))
m=pd.read_csv(raw/'mrt_raw.csv',encoding='cp950')
tr=Transformer.from_crs(4326,3826,always_xy=True)
for t in (m,w):
    t['x'],t['y']=tr.transform(t.經度,t.緯度)
    assert t.經度.between(121,122).all() and t.緯度.between(24,26).all()
check=w.merge(g,on='door_key',suffixes=('_stop','_door')).drop_duplicates('door_key')
check['offset_m']=np.hypot(check.x_stop-check.x_door,check.y_stop-check.y_door)
write(check.groupby('行政區').offset_m.agg(['size','median','max']).reset_index(),'coordinate_check',audit)
write(check[check.offset_m>100].drop(columns=['車號']),'stop_offset_review')
print(check.offset_m.describe())
assert len(check)>50 and check.offset_m.median()<100
g=g[g.door_key.isin(set(h.door_key)|set(p.door_key))].copy()
for field,new in [('抵達時間','arrival_min'),('離開時間','departure_min')]:
    v=w[field]
    assert (v%100<60).all() and v.between(0,2459).all()
    w[new]=v//100*60+v%100
w['duration_min']=w.departure_min-w.arrival_min
assert w.duration_min.ge(0).all()
w['stop_id']=w.groupby(['經度','緯度']).ngroup()+1
stops=w.drop_duplicates('stop_id')[['stop_id','經度','緯度','x','y']]
write(stops,'waste_stops')
write(w.drop(columns=['車號']),'waste_schedule')
write(m,'mrt_entrances')
xy=g[['x','y']].values
for t,label,r in [(m,'mrt',500),(stops,'waste',300)]:
    tree=cKDTree(t[['x','y']].values)
    dist,ix=tree.query(xy)
    g[label+'_distance_m']=dist
    g[label+'_points_'+str(r)+'m']=tree.query_ball_point(xy,r,return_length=True)
    if label=='waste':g['nearest_stop_id']=t.stop_id.values[ix]
even=w[w.arrival_min>=1080].drop_duplicates(['stop_id','arrival_min'])
g['evening_stop_times_300m']=cKDTree(even[['x','y']].values).query_ball_point(xy,300,return_length=True)
write(g,'door_features')
for flag,pattern in {'balcony_extension_note':'陽台外推','rooftop_note':'頂樓加蓋','other_extension_note':'其他增建','presale_or_split_note':'預售屋|分件登記','auction_note':'拍賣|標售'}.items():
    h[flag]=h.notes.str.contains(pattern)
h['possible_repeat']=h.duplicated(['address','district','roc_date','total_price_ntd','area_m2','floor_raw'],False)
h['after_marker_quarter']=h.sale_quarter>h.internal_marker.map(lambda v:str(int(v[:3])+1911)+'Q'+v[-1])
for t,name in [(p,'snapshot'),(h,'historical')]:
    j=t.merge(g,on='door_key',how='left',validate='many_to_one')
    j['match_status']=np.select([j.x.notna(),j.door_key.eq(''),j.door_key.isin(matches)],['unique_door','unparsed','ambiguous'],default='not_found')
    print(name,j.match_status.value_counts())
    write(j,name+'_spatial')
    write(j.groupby(['district','match_status']).size().unstack(fill_value=0).reset_index(),name+'_matches',audit)
    if name=='historical':
        print(j[['explicit_residential','related_party_flag','possible_repeat','after_marker_quarter']].sum())
        print(j.relative_floor.count(),j.sale_quarter.value_counts().sort_index())
        write(j.groupby('sale_quarter').agg(rows=('source_id','size'),matched=('x','count'),age=('age_years','count'),residential=('explicit_residential','sum'),late=('after_marker_quarter','sum'),repeat_candidates=('possible_repeat','sum')).reset_index(),'periods',audit)
        core=j[j.explicit_residential & ~j.related_party_flag & ~j.possible_repeat & ~j.after_marker_quarter].copy()
        print('residential screen',len(core),'matched',core.x.count(),'age+floor+match',len(core.dropna(subset=['age_years','relative_floor','x'])))
        write(core,'residential_screened')
        write(j[j.after_marker_quarter|j.possible_repeat],'review_sales')
        write(j[j.match_status=='unique_door'].drop_duplicates('door_key').groupby('district').sample(2,random_state=14)[['district','address','door_key','x','y','mrt_distance_m','waste_distance_m']],'manual_check_24')
write(pd.DataFrame([(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(raw.glob('*_raw.csv'))],columns=['file','bytes','sha256']),'sources',audit)
