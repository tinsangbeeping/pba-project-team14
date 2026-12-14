from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t
out=Path('final_project/output')
cols='screened building_type floor total_floors relative_floor door_key sale_quarter floor_area_ping price_per_ping_10k_ntd rooftop_note other_extension_note balcony_extension_note notes'.split()
a=pd.read_csv(out/'ALL_city.csv',usecols=cols)
w=a[a.screened & a.relative_floor.notna() & a.door_key.notna() & a.building_type.eq('Walk-up apartment') & a.total_floors.ge(5)&a.floor.ge(a.total_floors-2)].copy()
w['group']=w.groupby(['door_key','total_floors']).ngroup()
w['top']=w.floor.eq(w.total_floors)
d=w[w.groupby('group').top.transform('nunique').eq(2)].reset_index(drop=True)
assert d.rooftop_note.equals(d.notes.str.contains('頂樓加蓋',na=False))
d['expanded']=d.notes.str.contains('頂樓加蓋|頂樓(?:另有)?增建|頂樓鐵皮加蓋',na=False)
assert not d.loc[~d.top,'rooftop_note'].any()

def fit(s,extras):
    # Within-door estimates. Keep group score contributions aligned for paired contrasts.
    g=s.group
    Y=np.log(s.price_per_ping_10k_ntd)
    y=(Y-Y.groupby(g).transform('mean')).to_numpy()
    X=pd.get_dummies(s.sale_quarter,dtype=float)
    X['area']=np.log(s.floor_area_ping)
    X['floor']=s.floor
    for name in ['top']+extras:
        X[name]=s[name].astype(float)
    x=(X-X.groupby(g).transform('mean')).to_numpy()
    b,_,k,_=np.linalg.lstsq(x,y,rcond=None)
    n,G=len(s),g.nunique()
    assert k==x.shape[1]-1
    score=pd.DataFrame(x*(y-x@b)[:,None],index=s.index).groupby(g).sum().to_numpy()
    influence=score@np.linalg.pinv(x.T@x)*np.sqrt(G/(G-1)*(n-1)/(n-k-G))
    def pct(names):
        c=X.columns.isin(names).astype(float)
        return 100*np.expm1(b@c),100*np.exp(b@c)*(influence@c)
    return pct

rows=[]
for sample,s in [('main',d),('other_flags',d),('expanded_wording',d),('five_storeys',d[d.total_floors.eq(5)])]:
    controls=['other_extension_note','balcony_extension_note'] if sample=='other_flags' else []
    flag='expanded' if sample=='expanded_wording' else 'rooftop_note'
    before=fit(s,controls)
    after=fit(s,controls+[flag])
    base,u=before(['top'])
    residual,v=after(['top'])
    change=base-residual
    G=s.group.nunique()
    def record(name,value,impact):
        m=t.ppf(.975,G-1)*np.linalg.norm(impact)
        rows.append([sample,len(s),G,s.top.sum(),s[flag].sum(),name,value,value-m,value+m])
    record('baseline_pct',base,u)
    record('unflagged_top_pct',residual,v)
    record('drop_percentage_points',change,u-v)
    record('flagged_vs_unflagged_top_pct',*after([flag]))
    record('flagged_top_vs_trend_pct',*after(['top',flag]))
r=pd.DataFrame(rows,columns=['sample','sales','door_groups','top_sales','flagged','estimate','value','low95','high95'])
assert round(r.value.iloc[0],3)==6.622
r.round(4).to_csv(out/'rooftop.csv',index=False)
print(r.round(3).to_string(index=False))

# Paired cluster bootstrap. Within-group centering is invariant to resampling whole groups.
def bootstrap(s,B=5000):
    X=pd.get_dummies(s.sale_quarter,dtype=float)
    X['area']=np.log(s.floor_area_ping)
    X['floor']=s.floor
    X['top']=s.top.astype(float)
    X['roof']=s.rooftop_note.astype(float)
    X['y']=np.log(s.price_per_ping_10k_ntd)
    z=(X-X.groupby(s.group).transform('mean')).to_numpy()
    blocks=np.stack([z[ix].T@z[ix] for ix in s.groupby('group').indices.values()])
    G,p,_=blocks.shape
    rng=np.random.default_rng(14)
    estimates=[]
    for _ in range(B//100):
        weights=rng.multinomial(G,np.full(G,1/G),size=100)
        cross=(weights@blocks.reshape(G,-1)).reshape(100,p,p)
        def premium(end):
            A=cross[:,:end,:end]
            b=np.linalg.pinv(A,hermitian=True)@cross[:,:end,-1:]
            return 100*np.expm1(b[:,p-3,0])
        estimates.append(premium(p-2)-premium(p-1))
    values=np.concatenate(estimates)
    lo,hi=np.quantile(values,[.025,.975])
    return [len(values),14,100*r.value.iloc[2]/r.value.iloc[0],r.value.iloc[2],lo,hi]
res=pd.DataFrame([bootstrap(d)],columns=['draws','seed','descriptive_share_pct','drop_pp','low95_pp','high95_pp'])
res.round(4).to_csv(out/'rooftop_bootstrap.csv',index=False)
print(res)
