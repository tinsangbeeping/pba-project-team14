"""Match exploratory community directory evidence. Run from repository root."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t

base = Path('final_project')
out = base/'output'
p = pd.read_csv(base/'data/service_profiles.csv')
assert p.source.is_unique and p.district.nunique()==12
p['door_key'] = p.district+'|'+p.door
p.loc[p.door_key.duplicated(False),'profile_service'] = 'review'
a = pd.read_csv(out/'ALL_city.csv',usecols=['x','y','door_key','screened','district','building_type','management_org'])
a = a[a.screened].copy()
a['profile_service'] = a.door_key.map(p.drop_duplicates('door_key').set_index('door_key').profile_service)
p['sales'] = p.door_key.map(a.door_key.value_counts()).fillna(0)
print(p.groupby('profile_service').agg(profiles=('source','size'),matched=('sales',lambda s: (s>0).sum()),sales=('sales','sum')))
print(a.groupby('profile_service').door_key.nunique())
b = a[a.profile_service.isin(['shared','self'])]
tab = b.groupby(['building_type','management_org','profile_service']).agg(
    doors=('door_key','nunique'),sales=('door_key','size')).reset_index()
print(tab)
tab.to_csv(out/'service_check.csv',index=False)


# Pooled log-price regression with building-specific evening slopes and door-clustered CR1.
d = pd.read_csv(out/'garbage_sales.csv.gz')
assert len(a)==len(d) and (a.district.values==d.district.values).all()
d[['x','y']]=a[['x','y']].values
d = d[d.common_sample].copy()
assert d.door_group.notna().all() and d.price_per_ping_10k_ntd.gt(0).all()
X = pd.get_dummies(d[['building_type','management_org','district','sale_quarter']],drop_first=True,dtype=float)
X['constant']=1.
X['log_area']=np.log(d.floor_area_ping)
X[['age_years','relative_floor']]=d[['age_years','relative_floor']]
for c in ['mrt_distance_m','dropoff_m']:
    X[c]=-d[c]/100
groups = sorted(d.building_type.unique())
for g in groups:
    X[g]=-d.evening_distance_m*d.building_type.eq(g)/100
rows=[]
bands=[]
for scale,cut in [(0,None),(500,None),(250,None),(250,25),(250,40)]:
    design = X.copy()
    if cut:
        design = design.drop(columns=groups)
        for g in groups:
            member=d.building_type.eq(g)
            design[g]= (member & d.evening_distance_m.le(cut)).astype(float)
            design[g+'_far']=(member & d.evening_distance_m.gt(75)).astype(float)
    outcome = np.log(d.price_per_ping_10k_ntd)
    absorbed=0
    if scale:
        cell = [d.district, d.x//scale, d.y//scale]
        design = design.drop(columns=['constant']+[c for c in design if c.startswith('district_')])
        absorbed=design.groupby(cell).ngroups
        design -= design.groupby(cell).transform('mean')
        outcome -= outcome.groupby(cell).transform('mean')
    x=design.to_numpy(float)
    y=outcome.to_numpy()
    n,k=x.shape
    beta,_,rank,_=np.linalg.lstsq(x,y,rcond=None)
    assert rank==k
    scores=pd.DataFrame(x*(y-x@beta)[:,None]).groupby(d.door_group.values).sum().values
    G=len(scores)
    bread=np.linalg.inv(x.T@x)
    V=bread@(scores.T@scores)@bread*(G/(G-1))*((n-1)/(n-k-absorbed))
    
    for g in groups+['mrt_distance_m','dropoff_m','walkup_minus_highrise']:
        c=np.zeros(k)
        if g=='walkup_minus_highrise':
            c[design.columns.get_loc(groups[-1])]=1
            c[design.columns.get_loc(groups[0])]=-1
        else:
            c[design.columns.get_loc(g)]=1
        estimate=c@beta
        margin=t.ppf(.975,G-1)*np.sqrt(c@V@c)
        if cut:
            if g in groups:
                member=d.building_type.eq(g)
                near=member & d.evening_distance_m.le(cut)
                ref=member & d.evening_distance_m.between(cut+1,75)
                shared=(near.groupby(cell).any() & ref.groupby(cell).any()).sum()
                bands.append([g,cut,near.sum(),ref.sum(),shared,*np.expm1([estimate,estimate-margin,estimate+margin])*100])
            continue
        rows.append([scale,g,n,G,*np.expm1([estimate,estimate-margin,estimate+margin])*100])
r=pd.DataFrame(rows,columns=['grid_m','contrast_100m_closer','sales','door_groups','pct','lower95','upper95'])
print(r.to_string(index=False))
r.round(4).to_csv(out/'evening_model.csv',index=False)

pd.DataFrame(bands,columns=['building_type','cut_m','near_sales','reference_sales','cells_with_both','pct','lower95','upper95']).round(4).to_csv(out/'near_stop.csv',index=False)
