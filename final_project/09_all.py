from pathlib import Path
# Reuse original normalization and registry matching for all archive rows.
src=Path('final_project/08_build_data.py').read_text(encoding='utf-8')
exec(src.split("write(d,'historical_raw_normalized')")[0])
h=d.copy()
h['row_id']=h.archive.str.slice(9,15)+'-'+(h.groupby('archive').cumcount()+1).astype(str)
assert h.row_id.is_unique
for kind in ['build','land','park']:
    parts=[]
    with zipfile.ZipFile('PBA_2021-2026_data.zip') as outer:
        for name in sorted(outer.namelist()):
            with zipfile.ZipFile(io.BytesIO(outer.read(name))) as z:
                f,=[i for i in z.namelist() if i.lower()=='a_lvr_land_a_'+kind+'.csv']
                a=pd.read_csv(z.open(f),dtype=str,keep_default_na=False,skiprows=[1])
                a.rename(columns={'編號':'source_id'},inplace=True)
                a['archive']=name
                parts.append(a)
    b=pd.concat(parts,ignore_index=True)
    keys=['archive','source_id']
    lookup=h[~h.duplicated(keys,False)&h.source_id.ne('')][keys+['row_id']]
    b=b.merge(lookup,on=keys,how='left',validate='many_to_one')
    print(kind,len(b),b.row_id.isna().sum(),flush=True)
    write(b,kind+'_details')
    h[kind+'_rows']=h.row_id.map(b.row_id.value_counts()).fillna(0).astype(int)
del b,parts,d
exec(src[src.index('districts='):src.index("write(g,'door_features')")].replace('h.building_type.unique()', 'h.loc[h.eligible,"building_type"].unique()'))
g['longitude'],g['latitude']=Transformer.from_crs(3826,4326,always_xy=True).transform(g.x.values,g.y.values)
g['evening_stops_300m']=cKDTree(even.drop_duplicates('stop_id')[['x','y']].values).query_ball_point(xy,300,return_length=True)
g=g.merge(w.groupby('stop_id').arrival_min.agg(['min','max']).add_prefix('nearest_arrival_'),left_on='nearest_stop_id',right_index=True,validate='many_to_one')
write(g,'all_doors')
exec(src[src.index('for flag,pattern'):src.index("for t,name in")])
t=h
exec('\n'.join(line[4:] for line in src[src.index('    j=t.merge'):src.index('    print(name,j.match_status')].splitlines()))
j['screened']=j.source_id.isin(pd.read_csv(out/'residential_screened.csv',dtype=str,usecols=['source_id']).source_id)&j.eligible
for label,test in [('top_floor',j.floor==j.total_floors),('fourth_floor',j.floor==4),('ground_floor',j.floor==1)]:
    j[label]=test.where(j.relative_floor.notna()).astype('Int64')
for col in 'managed_garbage garbage_24h management_fee_ping security_service parcel_reception covered_entrance lobby_to_street_m households_per_elevator west_facing orientation_deg afternoon_exposure afternoon_shading dead_end_alley road_facing road_alignment road_width_m main_road_distance_m'.split():j[col]=pd.NA
assert len(j)==134485 and j.evening_stops_300m.dropna().le(j.loc[j.x.notna(),'waste_points_300m']).all()
print(j.match_status.value_counts(),j.screened.sum(),j.relative_floor.count(),len(g))
write(j,'ALL_transactions')
write(j.groupby(['archive','district']).agg(rows=('row_id','size'),located=('x','count'),floor_known=('relative_floor','count'),eligible=('eligible','sum'),screened=('screened','sum')).reset_index(),'ALL_coverage')
