from pathlib import Path
import pandas as pd
d=pd.read_csv(Path(__file__).resolve().parents[2]/'output/garbage_sales.csv.gz')
a=d[d.mrt_distance_m.notna()]
c=d[d.common_sample]
print(len(d),len(a),len(c))
print(pd.crosstab(a.age_years.isna(),a.relative_floor.isna()))
print(c[['price_per_ping_10k_ntd','floor_area_ping','age_years','relative_floor','mrt_distance_m','evening_distance_m','dropoff_m']].describe().T.to_string())
assert len(c)==len(a.dropna(subset=['age_years','relative_floor']))==55975
