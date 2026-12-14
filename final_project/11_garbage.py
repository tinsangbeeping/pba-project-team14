"""Build the working sample and public district diagnostics after 10_city.py."""
from pathlib import Path
import pandas as pd
from scipy.spatial import cKDTree

out = Path('final_project/output')
fields = """row_id district sale_quarter building_type management_org elevator
price_per_ping_10k_ntd floor_area_ping age_years relative_floor rooms bathrooms
top_floor fourth_floor ground_floor parking_area_m2 special_note presale_or_split_note
match_status waste_distance_m waste_points_300m evening_stops_300m
nearest_arrival_min nearest_arrival_max dropoff_m dropoff_sites_1000m
mrt_distance_m committee_address_hits nearby_plan_width_m rooftop_note other_extension_note balcony_extension_note""".split()
data = pd.read_csv(out/'ALL_city.csv', usecols=fields+['screened','door_key','x','y'])
assert data.screened.dtype == bool and data.row_id.is_unique
d = data.loc[data.screened].copy()
d['door_group'] = (pd.factorize(d.door_key, sort=True)[0]+1)
d['door_group'] = d.door_group.mask(d.door_group.eq(0)).astype('Int64')
located = d.match_status.eq('unique_door')
for key in ['waste_distance_m','evening_stops_300m','dropoff_m','mrt_distance_m']:
    assert d[key].notna().equals(located) and d[key].dropna().ge(0).all()
schedule = pd.read_csv(out/'waste_schedule.csv')
evening = schedule[schedule.arrival_min.ge(1080)].drop_duplicates('stop_id')
d.loc[located,'evening_distance_m'] = cKDTree(evening[['x','y']].values).query(
    d.loc[located,['x','y']].values)[0]
assert (d.loc[located,'evening_distance_m'].le(300) == d.loc[located,'evening_stops_300m'].gt(0)).all()
fields.append('evening_distance_m')
d['evening_available'] = d.evening_stops_300m.astype('Int64').gt(0)
d['dropoff_within_1km'] = d.dropoff_m.astype('Float64').le(1000)
d['common_sample'] = d[['age_years','relative_floor','mrt_distance_m',
    'price_per_ping_10k_ntd','floor_area_ping','management_org','sale_quarter',
    'building_type','district','waste_distance_m','dropoff_m','evening_available']].notna().all(axis=1)
summary = d.groupby('district').agg(
    screened=('row_id','size'),located=('waste_distance_m','count'),
    common_sample=('common_sample','sum'),median_truck_m=('waste_distance_m','median'),
    median_evening_m=('evening_distance_m','median'),median_dropoff_m=('dropoff_m','median'),median_mrt_m=('mrt_distance_m','median'),
    evening_300m_n=('evening_available','sum'),dropoff_1km_n=('dropoff_within_1km','sum'))
assert len(summary)==12 and summary.located.sum()==located.sum()
summary.round(2).to_csv(out/'garbage_by_district.csv',encoding='utf-8-sig')
# Share only analysis variables. Keep original IDs, addresses and exact geometry local.
share = d[fields+['door_group','evening_available','dropoff_within_1km','common_sample']].drop(
    columns=['row_id','nearest_arrival_min','nearest_arrival_max','nearby_plan_width_m'])
for col in ['waste_distance_m','evening_distance_m','dropoff_m','mrt_distance_m']:
    share[col] = share[col].round().astype('Int64')
share = share.round(3)
for col in share.select_dtypes(include=["bool","boolean"]):
    share[col] = share[col].astype("string").str.upper()
share.to_csv(out/'garbage_sales.csv.gz',index=False,encoding='utf-8-sig',
             compression={'method':'gzip','mtime':1,'compresslevel':6})
check = pd.read_csv(out/'garbage_sales.csv.gz')
assert len(check)==len(d) and check.common_sample.sum()==d.common_sample.sum()
print(check[['waste_distance_m','evening_distance_m','dropoff_m']].median())
print(check.evening_available.value_counts())
