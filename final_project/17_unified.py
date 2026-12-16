"""Run from repository root. Requires numpy, pandas, scipy. Optional local ALL_city for grid check."""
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
ends=[X.shape[1]]
X['log_ping']=np.log(d.floor_area_ping)
X['age']=d.age_years
X['relative_floor']=d.relative_floor
X=pd.concat([X,pd.get_dummies(d[['district','sale_quarter']],drop_first=True)],axis=1)
ends.append(X.shape[1])
for label,field in [('mrt','mrt_distance_m'),('evening','evening_distance_m'),('dropoff','dropoff_m')]:
    X[label]=-d[field]/100
assert set(d.management_org)=={'有','無'}
X['management']=d.management_org.eq('有')
ends.append(X.shape[1])
X['top']=d.top_floor
X['roof']=d.rooftop_note
X['other']=d.other_extension_note
X['balcony']=d.balcony_extension_note
ends.append(X.shape[1])
for variable in ['evening','top','roof']:
    for kind in ['mid','high']:
        X[variable+'_'+kind]=X[variable]*X[kind]
X['roof_log_size']=X.roof*np.log(d.floor_area_ping/30)
ends.append(X.shape[1])
X=X.astype(float)
assert np.isfinite(X.values).all()
models={'M'+str(j):list(X.columns[:end]) for j,end in enumerate(ends,1)}
for name,features in {'transport':['mrt'],'waste':['evening','dropoff'],'management':['management'],
                      'rooftop':['roof'],'extensions':['roof','other','balcony']}.items():
    models['omit_'+name]=[col for col in X if not any(col==v or col.startswith(v+'_') for v in features)]

def aggregate(z,g=groups):
    if z.ndim==1:return np.bincount(g,weights=z)
    return np.column_stack([np.bincount(g,weights=c) for c in z.T])

# Randomly partition unique doors. All models use exactly the same test rows.
rng=np.random.default_rng(14)
splits=[(rng.permutation(G)%5)[groups] for _ in range(5)]
# One row per address in first-appearance order, one digit per repetition.
(out/'door_folds.txt').write_text(''.join(''.join(str(int(s[i])+1) for s in splits)+'\n' for i in np.flatnonzero(~d.door_group.duplicated())),encoding='ascii')
pred={}; scores=[]; residuals=[]; folds=[]
for label,cols in models.items():
    x=X[cols].values
    p=x.shape[1]
    b,_,rank,_=np.linalg.lstsq(x,y,rcond=None)
    assert rank==p
    e=y-x@b
    adj=1-(e@e)/(n-p)/y.var(ddof=1)
    oof=np.zeros((len(splits),n))
    for r,fold in enumerate(splits):
        for j in range(5):
            test=fold==j
            train=~test
            xt=x[train]
            beta=np.linalg.solve(xt.T@xt,xt.T@y[train])
            smear=np.exp(y[train]-xt@beta).mean()
            oof[r,test]=np.exp(x[test]@beta)*smear
            folds.append([label,r+1,j+1,test.sum(),np.sqrt(np.mean((price[test]-oof[r,test])**2))])
    assert np.isfinite(oof).all() and oof.min()>0
    error=price-oof
    pred[label]=(error**2).mean(axis=0)
    scores.append([label,n,G,p,adj,np.sqrt(pred[label].mean()),np.abs(error).mean(),error.mean()])
    if label in ['M1','M5']:
        bins=pd.qcut(oof.mean(axis=0),10,labels=False)
        for tag,v in [('type',d.building_type),('district',d.district),('predicted_decile',bins+1)]:
            for value in sorted(set(v)):
                take=v==value
                err=error[:,take]
                residuals.append([label,tag,value,take.sum(),price[take].mean(),err.mean(),np.abs(err).mean(),np.sqrt((err**2).mean())])
def save(rows,fields,name):
    result=pd.DataFrame(rows,columns=fields.split())
    result.to_csv(out/(name+'.csv'),index=False,encoding='utf-8-sig',float_format='%.9g')
    return result
print(save(scores,'model sales doors parameters adj_R2_log cv_RMSE cv_MAE mean_error','unified_models').round(5).to_string(index=False),flush=True)
save(folds,'model repeat fold sales RMSE','unified_folds')
save(residuals,'model grouping level sales mean_actual mean_error MAE RMSE','unified_residuals')

# Cluster robust inference. Back-transform the specified log-price contrasts.
effects=[]; tests=[]; influences=[]
def inference(label,design,outcome,absorbed=0):
    x=design.to_numpy()
    beta,_,k,_=np.linalg.lstsq(x,outcome,rcond=None)
    assert k==x.shape[1]
    score=aggregate(x*(outcome-x@beta)[:,None])
    influence=score@np.linalg.inv(x.T@x)*np.sqrt(G/(G-1)*(n-1)/(n-k-absorbed))
    V=influence.T@influence
    def contrast(name,weights):
        c=np.array([weights.get(col,0) for col in design])
        assert set(weights)<=set(design)
        point=c@beta
        se=np.sqrt(c@V@c)
        delta=t.ppf(.975,G-1)*se
        effects.append([label,name,*np.expm1([point,point-delta,point+delta])*100,2*t.sf(abs(point/se),G-1)])
        influences.append(influence@c)
    def test(name,cols):
        idx=design.columns.get_indexer(cols)
        assert idx.min()>=0
        stat=beta[idx]@np.linalg.solve(V[np.ix_(idx,idx)],beta[idx])/len(idx)
        tests.append([label,name,len(idx),stat,f.sf(stat,len(idx),G-1)])
    if label in ['M2','M3','M4','M5']:
        i=int(label[1])-1
        test('added_block',list(X.columns[ends[i-1]:ends[i]]))
    if label in ['M1','M2','M3','M4']:
        for kind in ['mid','high']:contrast(kind+'_vs_walkup',{kind:1})
    for col in ['mrt','management','dropoff','other','balcony']:
        if col in design:contrast(col,{col:1})
    if label in ['M3','M4']:contrast('evening',{'evening':1})
    if label=='M4':
        for key in ['top','roof']:contrast(key,{key:1})
    if label in ['M5','grid250','flexible']:
        for var in ['evening','roof','top']:
            test(var+'_by_type',[var+'_mid',var+'_high'])
            for kind in ['walkup','mid','high']:
                weights={var:1}
                if kind!='walkup':weights[var+'_'+kind]=1
                contrast(var+'_'+kind,weights)
        contrast('roof_ratio_20_vs_40',{'roof_log_size':np.log(.5)})
        for size in [20,40]:contrast('walkup_roof_'+str(size),{'roof':1,'roof_log_size':np.log(size/30)})
for name in ['M1','M2','M3','M4','M5']:inference(name,X[models[name]],y)
# Check the common size slope against flexible type-specific relationships.
flex=X.copy()
size=np.log(d.floor_area_ping/30)
for kind,member in [('walkup',1-X.mid-X.high),('mid',X.mid),('high',X.high)]:
    if kind!='walkup':
        flex['size_'+kind]=member*size
        flex['age_'+kind]=member*d.age_years
        flex['roof_size_'+kind]=member*size*X.roof
    flex['size2_'+kind]=member*size**2
    flex['age2_'+kind]=member*(d.age_years/10)**2
    flex['top_size_'+kind]=member*size*X.top
inference('flexible',flex,y)
if (out/'ALL_city.csv').exists():
    a=pd.read_csv(out/'ALL_city.csv',usecols=['screened','district','x','y','price_per_ping_10k_ntd'])
    a=a[a.screened].reset_index(drop=True).loc[all_sales.common_sample].reset_index(drop=True)
    assert a.district.equals(d.district) and np.allclose(a.price_per_ping_10k_ntd.round(3),price)
    cells=a.groupby(['district',a.x//250,a.y//250]).ngroup()
    Z=X.drop(columns=['intercept']+[c for c in X if c.startswith('district_')])
    Z=Z-Z.groupby(cells).transform('mean')
    outcome_grid=y-pd.Series(y).groupby(cells).transform('mean').values
    inference('grid250',Z,outcome_grid,cells.nunique())
print(save(tests,'model test df F p','unified_tests').round(5).to_string(index=False),flush=True)
# Door-level pairs bootstrap for fixed out-of-fold losses. Use the same multinomial
# weights for a linearized cluster bootstrap of regression contrasts.
names=list(pred)
loss=aggregate(np.column_stack(list(pred.values())))
count=np.bincount(groups)
I=np.column_stack(influences)
B=2000
rmse=[]; coef=[]
rng=np.random.default_rng(1401)
for _ in range(B//50):
    w=rng.multinomial(G,np.full(G,1/G),size=50).astype(float)
    rmse.append(np.sqrt((w@loss)/(w@count)[:,None]))
    coef.append((w-1)@I)
rmse=np.vstack(rmse)
coef=np.vstack(coef)
diff=[]
for j,name in enumerate(names[1:],1):
    i=j-1 if j<5 else j
    k=j if j<5 else 4
    delta=rmse[:,i]-rmse[:,k]
    diff.append([names[i],names[k],scores[i][5]-scores[k][5],*np.quantile(delta,[.025,.975])])
for i,k in [(0,4),(1,4),(2,4)]:
    delta=rmse[:,i]-rmse[:,k]
    diff.append([names[i],names[k],scores[i][5]-scores[k][5],*np.quantile(delta,[.025,.975])])
print(save(diff,'from_model to_model RMSE_reduction low95 high95','unified_gains').round(5).to_string(index=False))
for j,row in enumerate(effects):
    row.extend(100*np.expm1(np.log1p(row[2]/100)+np.quantile(coef[:,j],[.025,.975])))
print(save(effects,'model contrast pct low95 high95 p boot_low95 boot_high95','unified_effects').round(4).to_string(index=False))

# Regional check: let MRT distance slopes vary by district in M5 and locally.
region=[]
for label,design,response,absorb in [('M5',X,y,0)]+([('grid250',Z,outcome_grid,cells.nunique())] if 'cells' in globals() else []):
    slopes=pd.get_dummies(d.district,dtype=float).mul(X.mrt,axis=0)
    if absorb:
        slopes-=slopes.groupby(cells).transform('mean')
    x=np.column_stack([design.drop(columns='mrt'),slopes])
    b,_,k,_=np.linalg.lstsq(x,response,rcond=None)
    assert k==x.shape[1]
    score=aggregate(x*(response-x@b)[:,None])
    H=score@np.linalg.inv(x.T@x)*np.sqrt(G/(G-1)*(n-1)/(n-k-absorb))
    V=H.T@H
    m=len(slopes.columns)
    C=np.diff(np.eye(m),axis=0)
    stat=np.diff(b[-m:])@np.linalg.solve(C@V[-m:,-m:]@C.T,np.diff(b[-m:]))/(m-1)
    joint=f.sf(stat,m-1,G-1)
    for name,v,se in zip(slopes.columns,b[-m:],np.sqrt(np.diag(V)[-m:])):
        margin=t.ppf(.975,G-1)*se
        region.append([label,name,d.district.eq(name).sum(),*np.expm1([v,v-margin,v+margin])*100,joint])
save(region,'model district sales pct_100m_closer low95 high95 joint_p','unified_mrt_district')
