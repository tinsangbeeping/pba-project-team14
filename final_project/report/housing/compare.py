"""Run with Python 3.11 and the project's numpy, scipy and pandas."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import f,t

here=Path(__file__).resolve().parent
out=here.parent.parent/'output'
d=pd.read_csv(out/'garbage_sales.csv.gz').query('common_sample').reset_index(drop=True)
g,keys=pd.factorize(d.door_group)
n,G=len(d),len(keys)
assert (n,G)==(55975,27455) and g.min()==0
price=d.price_per_ping_10k_ntd.to_numpy()
y=np.log(price)
fold=np.array([list(s) for s in (out/'door_folds.txt').read_text().splitlines()],int)[g]
assert fold.shape==(n,5) and set(fold.flatten())==set(range(1,6))
X=pd.DataFrame(dict(intercept=np.ones(n),mid=d.building_type.eq('Mid-rise with elevator'),
 high=d.building_type.eq('High-rise (11+ floors)'),size=np.log(d.floor_area_ping/30),
 age=d.age_years,relative=d.relative_floor,mrt=-d.mrt_distance_m/100,top=d.top_floor))
X=pd.concat([X,pd.get_dummies(d[['district','sale_quarter']],drop_first=True)],axis=1)
for k in ['mid','high']: X['top_'+k]=X.top*X[k]
models={'Conventional':list(X)}
X['evening']=-d.evening_distance_m/100
X['fixed']=-d.dropoff_m/100
X['org']=d.management_org.eq('有')
for k in ['mid','high']: X['evening_'+k]=X.evening*X[k]
models['Services']=list(X)
X['roof']=d.rooftop_note
X['balcony']=d.balcony_extension_note
X['other']=d.other_extension_note
for k in ['mid','high','size']: X['roof_'+k]=X.roof*X[k]
models['M5']=list(X)
for k in ['evening','fixed']: X['org_'+k]=X.org*X[k]
models['M6']=list(X)
X=X.astype(float)
assert np.isfinite(X).all().all()
def save(name,rows,cols):
    a=pd.DataFrame(rows,columns=cols.split())
    print(a.to_string(index=False))
    a.to_csv(here/(name+'.csv'),index=False)
scores=[]; losses=[]; tests=[]; contrasts=[]
for name,cols in models.items():
    x=X[cols].to_numpy()
    b,_,p,_=np.linalg.lstsq(x,y,rcond=None)
    assert p==len(cols)
    e=y-x@b
    u=np.zeros((G,p))
    np.add.at(u,g,x*e[:,None])
    h=u@np.linalg.inv(x.T@x)
    V=h.T@h*G/(G-1)*(n-1)/(n-p)
    def test(label,terms):
        ix=[cols.index(c) for c in terms]
        stat=b[ix]@np.linalg.solve(V[np.ix_(ix,ix)],b[ix])/len(ix)
        tests.append([name,label,len(ix),G-1,stat,f.sf(stat,len(ix),G-1)])
    def contrast(label,terms):
        c=np.array([float(k in terms) for k in cols])
        z=c@b; se=np.sqrt(c@V@c); margin=t.ppf(.975,G-1)*se
        contrasts.append([label,z,se,*100*np.expm1([z,z-margin,z+margin]),2*t.sf(abs(z/se),G-1)])
    if name=='M5':
        for label,first,last in [('all_overlooked',43,54),('services',43,48),('extensions',48,54)]:
            test(label,cols[first:last])
    if name=='M6':
        test('management_interactions',['org_evening','org_fixed'])
        for k in ['evening','fixed']:
            contrast('interaction_'+k,['org_'+k])
            for kind in (['walkup','mid','high'] if k=='evening' else ['all']):
                for org in [0,1]:
                    terms=[k]+([k+'_'+kind] if kind in ['mid','high'] else [])+(['org_'+k] if org else [])
                    contrast(f'{k}_{kind}_org{org}',terms)
    err=np.zeros_like(fold,dtype=float)
    for r in range(5):
        for j in range(1,6):
            te=fold[:,r]==j
            a=x[~te]; y0=y[~te]
            beta=np.linalg.solve(a.T@a,a.T@y0)
            err[te,r]=price[te]-np.exp(x[te]@beta)*np.exp(y0-a@beta).mean()
    losses.append(np.bincount(g,weights=(err**2).mean(axis=1)))
    scores.append([name,p,1-e@e/(n-p)/y.var(ddof=1),np.sqrt((err**2).mean()),np.abs(err).mean()])
assert [s[1] for s in scores]==[43,48,54,56] and abs(scores[2][3]-17.5318452)<1e-6
save('models',scores,'model parameters adjusted_R2_log RMSE MAE')
save('tests',tests,'model terms df1 df2 F p')
save('contrasts',contrasts,'contrast log_coefficient clustered_SE percent low95 high95 p')
# Paired address resampling of fixed validation losses, with sale weights.
rng=np.random.default_rng(1401)
rs=[]
for _ in range(40):
    w=rng.multinomial(G,np.full(G,1/G),size=50).astype(float)
    rs.append(np.sqrt((w@np.array(losses).T)/(w@np.bincount(g))[:,None]))
rs=np.vstack(rs)
save('gains',[[scores[i][0],scores[j][0],scores[i][3]-scores[j][3],*np.quantile(rs[:,i]-rs[:,j],[.025,.975])]
              for i,j in [(0,1),(1,2),(0,2),(2,3)]],'baseline extended RMSE_reduction low95 high95')
save('coverage',[[k,int(o),len(a),a.door_group.nunique()] for (k,o),a in d.groupby(['building_type',X.org])],'building_type org sales addresses')
