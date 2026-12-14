from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t
out=Path('final_project/output')
cols='district screened building_type floor total_floors relative_floor door_key sale_quarter floor_area_ping price_per_ping_10k_ntd rooftop_note other_extension_note balcony_extension_note notes'.split()
a=pd.read_csv(out/'ALL_city.csv',usecols=cols)
w=a[a.screened & a.relative_floor.notna() & a.door_key.notna() & a.building_type.eq('Walk-up apartment') & a.total_floors.ge(5)&a.floor.ge(a.total_floors-2)].copy()
w['group']=w.groupby(['door_key','total_floors']).ngroup()
w['top']=w.floor.eq(w.total_floors)
d=w[w.groupby('group').top.transform('nunique').eq(2)].reset_index(drop=True)
assert d.rooftop_note.equals(d.notes.str.contains('頂樓加蓋',na=False))
d['expanded']=d.notes.str.contains('頂樓加蓋|頂樓(?:另有)?增建|頂樓鐵皮加蓋',na=False)
assert len(d)==937 and d.group.nunique()==409 and d.rooftop_note.sum()==196
from scipy.stats import f
bands=['<20','20-<25','25-<30','30-<35','35+']
d['band']=pd.cut(d.floor_area_ping,[0,20,25,30,35,np.inf],right=False,labels=bands)
weights=d.loc[d.top,'district'].value_counts(normalize=True).sort_index()
rows=[]
def fit(s,mode):
    s=s.reset_index(drop=True)
    group=s.group
    roof=s.rooftop_note.astype(float)
    D=pd.get_dummies(s.district,dtype=float)[weights.index]
    X=pd.get_dummies(s.sale_quarter,dtype=float)
    X['log_area']=np.log(s.floor_area_ping)
    X['floor']=s.floor
    X=pd.concat([X,D.mul(s.top,axis=0).add_prefix('top_')],axis=1)
    if mode!='common_district_premium':
        dev=(D-weights).iloc[:,1:].mul(roof,axis=0)
        X=pd.concat([X,dev],axis=1)
    if mode=='other_extensions':
        X[['balcony','other']]=s[['balcony_extension_note','other_extension_note']].astype(float)
    if mode=='bands':
        B=pd.get_dummies(s.band,dtype=float)
        X=pd.concat([X,B.iloc[:,1:],B.iloc[:,1:].mul(s.top,axis=0).add_prefix('topband_')],axis=1)
        extra=B.mul(roof,axis=0).add_prefix('extension_')
    else:
        size=(s.floor_area_ping-30)/10
        X['top_size']=s.top*size
        extra=pd.DataFrame({'roof':roof,'trend':roof*size})
    frame=pd.concat([X,extra],axis=1)
    frame['y']=np.log(s.price_per_ping_10k_ntd)
    z=(frame-frame.groupby(group).transform('mean')).values
    blocks=np.stack([z[ix].T@z[ix] for ix in group.groupby(group).indices.values()])
    G=len(blocks)
    total=blocks.sum(axis=0)
    cross=np.concatenate([total[None],total-blocks])
    A=cross[:,:-1,:-1]
    inv=np.linalg.pinv(A,hermitian=True)
    m=extra.shape[1]
    assert np.allclose((inv@A)[:,-m:,-m:],np.eye(m))
    b=(inv@cross[:,:-1,-1:])[:,-m:,0]
    def summary(label,y):
        se=np.sqrt(G-1)*y[1:].std()
        margin=t.ppf(.975,G-1)*se
        rows.append([mode,label,len(s),G,y[0],y[0]-margin,y[0]+margin,2*t.sf(abs(y[0]/se),G-1)])
    if mode=='bands':
        prices=100*np.expm1(b)
        for i,name in enumerate(bands):summary(name,prices[:,i])
        summary('small_minus_large_pp',prices[:,0]-prices[:,-1])
        delta=np.diff(b,axis=1)
        cov=np.cov(delta[1:].T,ddof=0)*(G-1)
        stat=delta[0]@np.linalg.solve(cov,delta[0])/(m-1)
        rows.append([mode,'joint_F',len(s),G,stat,np.nan,np.nan,f.sf(stat,m-1,G-1)])
    else:
        summary('log_slope_per_10_ping',b[:,1])
        p20,p30,p40=[100*np.expm1(b[:,0]+v*b[:,1]) for v in [-1,0,1]]
        summary('20_minus_40_pp',p20-p40)
        if mode=='main':
            for x,p in zip([20,30,40],[p20,p30,p40]):summary(str(x)+'_ping',p)
for mode in ['main','bands','other_extensions','common_district_premium']:
    fit(d,mode)
trim=d[d.floor_area_ping.between(10,45)]
fit(trim[trim.groupby('group').top.transform('nunique').eq(2)],'10_to_45')
r=pd.DataFrame(rows,columns=['model','contrast','sales','groups','estimate','low95','high95','p'])
print(r.round(4).to_string(index=False))
r.round(6).to_csv(out/'roof_size_tests.csv',index=False)
counts=d[d.top].groupby('band',observed=True).rooftop_note.agg(['sum','size'])
counts.columns=['flagged','total']
counts['unflagged']=counts.total-counts.flagged
tab=counts.join(r.set_index('contrast')[['estimate','low95','high95']]).rename(columns={'estimate':'premium_pct'})
assert tab.notna().all().all() and tab.total.sum()==438
tab.round(3).to_csv(out/'roof_size.csv')
