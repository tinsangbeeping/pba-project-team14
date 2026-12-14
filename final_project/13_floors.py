"""Run from project root after 10_city.py."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t

out=Path('final_project/output')
cols='screened building_type floor total_floors relative_floor door_key sale_quarter floor_area_ping price_per_ping_10k_ntd rooftop_note other_extension_note special_note'.split()
a=pd.read_csv(out/'ALL_city.csv',usecols=cols)
a=a[a.screened & a.relative_floor.notna() & a.door_key.notna()].copy()
a['group']=a.groupby(['door_key','building_type','total_floors']).ngroup()
rows=[]
def fit(data,target,scope):
    # Retain groups containing both the target and at least one comparison floor.
    d=data.copy()
    d['hit']=d.floor.eq(target) if target!='top' else d.floor.eq(d.total_floors)
    d=d[d.groupby('group').hit.transform('nunique').eq(2)].reset_index(drop=True)
    group=d.group
    G=group.nunique()
    if G<20:return
    X=pd.get_dummies(d.sale_quarter,dtype=float)
    X['area']=np.log(d.floor_area_ping)
    X['floor']=d.floor
    X['hit']=d.hit.astype(float)
    y=np.log(d.price_per_ping_10k_ntd)
    y=(y-y.groupby(group).transform('mean')).to_numpy()
    x=(X-X.groupby(group).transform('mean')).to_numpy()
    b,_,k,_=np.linalg.lstsq(x,y,rcond=None)
    if np.linalg.matrix_rank(x[:,:-1])==k:return
    n=len(d)
    scores=pd.DataFrame(x*(y-x@b)[:,None]).groupby(group).sum().values
    bread=np.linalg.pinv(x.T@x)
    se=np.sqrt((bread@scores.T@scores@bread)[-1,-1]*G/(G-1)*(n-1)/(n-k-G))
    m=t.ppf(.975,G-1)*se
    rows.append([target,scope,n,G,d.hit.sum(),*np.expm1([b[-1],b[-1]-m,b[-1]+m])*100])
for f in [4,8,14]:
    s=a[a.floor.between(f-1,f+1)&a.total_floors.ge(f+1)]
    fit(s,f,'including_top')
    mid=s[s.total_floors.gt(f+1)]
    fit(mid,f,'no_top')
    fit(mid[~mid.special_note],f,'no_top_no_notes')
    fit(mid[mid.groupby('group').floor.transform('nunique').eq(3)],f,'no_top_all_three')
    for name,sub in mid.groupby('building_type'):fit(sub,f,'no_top '+name)
s=a[a.total_floors.ge(5)&a.floor.ge(a.total_floors-2)]
fit(s,'top','upper_three')
w=s[s.building_type.eq("Walk-up apartment")]
fit(w[~w.rooftop_note & ~w.other_extension_note],"top","walkup_no_extension_flags")
fit(w[~w.special_note],"top","walkup_no_notes")
fit(w[w.groupby("group").floor.transform("nunique").eq(3)],"top","walkup_all_three")
for name,sub in s.groupby('building_type'):fit(sub,'top',name)
r=pd.DataFrame(rows,columns=['floor','sample','sales','door_groups','target_sales','pct','low95','high95']).round(3)
print(r.to_string(index=False))
r.to_csv(out/'floor_numbers.csv',index=False)
