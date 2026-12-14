"""Run from repository root against the tracked sales CSV with numpy, pandas and scipy."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import f, t

out=Path('final_project/output')
all_sales=pd.read_csv(out/'garbage_sales.csv.gz')
d=all_sales[all_sales.common_sample].reset_index(drop=True)
n=len(d)
groups,keys=pd.factorize(d.door_group)
G=len(keys)
assert groups.min()>=0 and d.price_per_ping_10k_ntd.gt(0).all()
price=d.price_per_ping_10k_ntd.to_numpy()
y=np.log(price)
X=pd.DataFrame({'intercept':np.ones(n),'mid':d.building_type.eq('Mid-rise with elevator'),
                'high':d.building_type.eq('High-rise (11+ floors)')})
X['log_ping']=np.log(d.floor_area_ping)
X['age']=d.age_years
X['relative_floor']=d.relative_floor
X=pd.concat([X,pd.get_dummies(d[['district','sale_quarter']],drop_first=True)],axis=1)
for label,field in [('mrt','mrt_distance_m'),('evening','evening_distance_m'),('dropoff','dropoff_m')]:
    X[label]=-d[field]/100
assert set(d.management_org)=={'有','無'}
X['management']=d.management_org.eq('有')
X['top']=d.top_floor
X['roof']=d.rooftop_note
X['other']=d.other_extension_note
X['balcony']=d.balcony_extension_note
for variable in ['evening','top','roof']:
    for kind in ['mid','high']:
        X[variable+'_'+kind]=X[variable]*X[kind]
X['roof_log_size']=X.roof*np.log(d.floor_area_ping/30)
X=X.astype(float)
walk=d.building_type.eq('Walk-up apartment')
names=sorted(d.district.unique())
rows=[]
tests=[]
def fit(label,design,response,absorbed=0):
    x=design.to_numpy(float)
    b,_,k,_=np.linalg.lstsq(x,response,rcond=None)
    assert k==x.shape[1]
    scores=pd.DataFrame(x*(response-x@b)[:,None]).groupby(groups).sum().values
    H=scores@np.linalg.inv(x.T@x)
    V=H.T@H*(G/(G-1))*((n-1)/(n-k-absorbed))
    q=t.ppf(.975,G-1)
    def unit(col):
        assert col in design
        return (design.columns==col).astype(float)
    def ratio(u,v):
        # Fieller set for a ratio with numerator-denominator covariance.
        a,h=u@b,v@b
        A=h*h-q*q*(v@V@v)
        B=a*h-q*q*(u@V@v)
        C=a*a-q*q*(u@V@u)
        if A<=0 or h<=0:
            return [np.nan]*3
        radius=np.sqrt(max(0,B*B-A*C))
        return [a/h,(B-radius)/A,(B+radius)/A]
    regional=label=='district'
    if regional:
        for field in ['mrt','age','roof']:
            R=np.stack([unit(field+'_'+area) for area in names[1:]])
            z=R@b
            F=z@np.linalg.solve(R@V@R.T,z)/len(R)
            tests.append([field,F,f.sf(F,len(R),G-1)])
    for district in names if regional else ['Taipei']:
        def slope(field):
            v=unit(field)
            if regional and district!=names[0]:
                v+=unit(field+'_'+district)
            return v
        sub=d[walk & d.top_floor.eq(1) & (d.district.eq(district) if regional else True)]
        dist=slope('mrt')/100
        newer=-slope('age')
        for size in [20,30,40]:
            roof=slope('roof')+unit('roof_log_size')*np.log(size/30)
            point=roof@b
            margin=q*np.sqrt(roof@V@roof)
            near=sub[sub.floor_area_ping.between(size-2.5,size+2.5)]
            rows.append([label,district,size,len(sub),len(near),near.rooftop_note.sum(),
                *np.expm1([point,point-margin,point+margin])*100,
                100*np.expm1(100*dist@b),100*np.expm1(newer@b),
                *ratio(roof,dist),*ratio(roof,newer),
                sub.mrt_distance_m.quantile(.95)-sub.mrt_distance_m.quantile(.05),
                sub.age_years.quantile(.95)-sub.age_years.quantile(.05)])
fit('M5',X,y)
# Allow district deviations in MRT and age slopes, and in walk-up top and roof effects.
Z=X.copy()
for area in names[1:]:
    for field in ['mrt','age','roof','top']:
        z=X[field]*d.district.eq(area)
        Z[field+'_'+area]=z*walk if field in ['roof','top'] else z
fit('district',Z,y)
# Sensitivity: vary both size and linear age gradients by building class.
Z=X.copy()
size=np.log(d.floor_area_ping/30)
for kind,member in [('walkup',walk),('mid',X.mid),('high',X.high)]:
    if kind!='walkup':
        Z['size_'+kind]=member*size
        Z['age_'+kind]=member*d.age_years
        Z["mrt_"+kind]=member*X.mrt
        Z['roof_size_'+kind]=member*size*X.roof
    Z['size2_'+kind]=member*size**2
    Z['top_size_'+kind]=member*size*X.top
fit('type_slopes',Z,y)
pd.DataFrame(tests,columns=['district_interaction','F','p']).to_csv(out/'equivalent_tests.csv',index=False)
result=pd.DataFrame(rows,columns='model district ping top_walkups nearby_n nearby_flagged premium_pct premium_lo premium_hi per_100m_pct per_year_pct metres m_lo m_hi years yr_lo yr_hi distance_span90 age_span90'.split())
print(result.iloc[:3].round(3).to_string(index=False))
print(result[result.ping==30].round(2).to_string(index=False))
print(result.tail(3).round(2).to_string(index=False))
print(tests)
result.round(5).to_csv(out/'equivalents.csv',index=False,encoding='utf-8-sig')
assert len(result)==42
assert np.allclose(result.premium_pct[:3],[11.711,4.9417,0.389],atol=.001)
for value,rate,unit in [('metres','per_100m_pct',100),('years','per_year_pct',1)]:
    ok=result[value].notna()
    assert np.allclose(np.expm1(np.log1p(result.loc[ok,rate]/100)*result.loc[ok,value]/unit)*100,
                       result.loc[ok,'premium_pct'])
