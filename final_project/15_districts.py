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
# Separate market sample. Exclude study doors, ground and top floors.
market=a[a.screened & a.building_type.eq('Walk-up apartment') &
         a.relative_floor.notna() & a.floor.gt(1) & a.floor.lt(a.total_floors) &
         a.door_key.notna() & ~a.door_key.isin(d.door_key)]
bench=market.groupby('district').price_per_ping_10k_ntd.agg(['median','size']).sort_values('median',ascending=False)
names=list(bench.index)
assert len(names)==12
D=pd.get_dummies(d.district,dtype=float)[names]
X=pd.get_dummies(d.sale_quarter,dtype=float)
X['area']=np.log(d.floor_area_ping)
X['floor']=d.floor
X=pd.concat([X,D.mul(d.top,axis=0).add_prefix('top_')],axis=1)
roof=d.rooftop_note.astype(float)

def model(extra,units):
    # Delete one entire cluster at a time, refitting the within estimator.
    frame=pd.concat([X,extra],axis=1)
    frame['y']=np.log(d.price_per_ping_10k_ntd)
    z=(frame-frame.groupby(d.group).transform('mean')).values
    blocks=np.stack([z[ix].T@z[ix] for ix in units.groupby(units).indices.values()])
    total=blocks.sum(axis=0)
    cross=np.concatenate([total[None],total-blocks])
    coef=np.linalg.pinv(cross[:,:-1,:-1],hermitian=True)@cross[:,:-1,-1:]
    count=extra.shape[1]
    b=coef[:,-count:,0]
    # Verify that all reported coefficients remain identified after deletion.
    projection=np.linalg.pinv(cross[:,:-1,:-1],hermitian=True)@cross[:,:-1,:-1]
    assert np.allclose(projection[:,-count:,-count:],np.eye(count))
    errors=b[1:]-b[1:].mean(axis=0)
    return b[0],errors.T@errors*(len(blocks)-1)/len(blocks),b[1:]

b,V,_=model(D.mul(roof,axis=0),d.group)
rows=[]
for i,name in enumerate(names):
    s=d[d.district.eq(name)]
    G=s.group.nunique()
    half=t.ppf(.975,G-1)*np.sqrt(V[i,i])
    rows.append([name,bench.loc[name,'median'],bench.loc[name,'size'],len(s),G,
                 s.rooftop_note.sum(),s.top.sum()-s.rooftop_note.sum(),
                 *np.expm1([b[i],b[i]-half,b[i]+half])*100])
result=pd.DataFrame(rows,columns=['district','median_10k_ping','benchmark_n','sales','groups',
    'flagged_top','unflagged_top','premium_pct','low95','high95'])
print(result.round(2).to_string(index=False))

price=d.district.map(bench['median'])
trend=pd.DataFrame({'roof':roof,'trend':roof*(price-price.mean())/10})
tests=[]
for label,units in [('door',d.group),('district',d.district)]:
    coef,cov,leave=model(trend,units)
    slope=coef[1]
    se=np.sqrt(cov[1,1])
    df=units.nunique()-1
    margin=t.ppf(.975,df)*se
    tests.append([label,*np.expm1([slope,slope-margin,slope+margin])*100,2*t.sf(abs(slope/se),df),
                  *np.expm1([leave[:,1].min(),leave[:,1].max()])*100])
    print(label,coef,tests[-1])
pd.DataFrame(tests,columns=['jackknife','ratio_change_pct_per_10','low95','high95','p_two_sided',
                            'leave_one_min','leave_one_max']).round(5).to_csv(out/'roof_trend.csv',index=False)

# Joint equality test and family-wise adjustment for the 12 individual zero tests.
from scipy.stats import f
C=np.diff(np.eye(len(names)),axis=0)
stat=(C@b)@np.linalg.solve(C@V@C.T,C@b)/len(C)
joint=f.sf(stat,len(C),d.group.nunique()-1)
p=2*t.sf(abs(b)/np.sqrt(V.diagonal()),result.groups.values-1)
order=np.argsort(p)
adjusted=np.empty_like(p)
adjusted[order]=np.minimum(1,np.maximum.accumulate(p[order]*np.arange(len(names),0,-1)))
result['p_holm']=adjusted
result.round(4).to_csv(out/'roof_district.csv',index=False,encoding='utf-8-sig')
print('joint',stat,joint,'best Holm',min(adjusted),'N',len(market))
# Translate the log interaction to a premium difference in percentage points.
def difference(beta,r0,r1):
    return 100*(np.exp(beta[...,0]+r1*beta[...,1])-np.exp(beta[...,0]+r0*beta[...,1]))
def interval(point,deleted):
    m=t.ppf(.975,len(deleted)-1)*deleted.std()*np.sqrt(len(deleted)-1)
    return [point,point-m,point+m]
labels=d.district.groupby(d.district).size().index
change=difference(coef,(50-price.mean())/10,(60-price.mean())/10)
deleted=difference(leave,(50-price.mean())/10,(60-price.mean())/10)
print('50 to 60',interval(change,deleted),labels[np.argmax(deleted)],max(deleted))
half=pd.DataFrame({'roof':roof,'higher':roof*d.district.isin(names[:6])})
hc,_,hl=model(half,d.district)
gap=interval(difference(hc,0,1),difference(hl,0,1))
print('halves',100*np.expm1([hc[0],hc.sum()]),gap)
pd.DataFrame([['50_to_60',*interval(change,deleted)],['upper_six_minus_lower_six',*gap]],
    columns=['comparison','premium_gap_pp','low95','high95']).round(4).to_csv(out/'roof_gap.csv',index=False)
