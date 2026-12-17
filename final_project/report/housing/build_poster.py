import csv
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
from weasyprint import HTML
e={(r['model'],r['contrast']):[float(r[c]) for c in ('pct','low95','high95')] for r in csv.DictReader(open('../../output/unified_effects.csv',encoding='utf-8-sig'))}
def graph(labels,models,lim,ticks):
 w=980; h=110*len(labels)+84
 f=lambda v:250+610*(v-lim[0])/(lim[1]-lim[0])
 s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h/980*249}mm" font-family="Lato" font-size="29" fill="#15364b">'
 def line(x,y,u,v,c,width):return f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{width}"/>'
 for t in ticks:
  x=f(t);s+=line(x,15,x,h-55,'#97aab3' if t==0 else '#dfE6e7',2)+f'<text x="{x}" y="{h-12}" text-anchor="middle">{t}%</text>'
 for i,(key,label) in enumerate(labels):
  y=69+110*i
  s+=f'<text x="0" y="{y+9}" font-weight="bold">{label}</text>'
  for m,a,c in zip(models,[-21,21],['#0a716e','#b64321']):
   p,l,u=e[m,key];v=y+a
   s+=line(f(l),v,f(u),v,c,6)+line(f(l),v-10,f(l),v+10,c,3)+line(f(u),v-10,f(u),v+10,c,3)
   s+=f'<circle cx="{f(p)}" cy="{v}" r="10" fill="{c}"/><text x="{f(u)+16}" y="{v+9}" fill="{c}" font-weight="bold">{p:+.2f}%</text>'
 return s+'</svg>'
a=graph([('high_vs_walkup','High-rise'),('mid_vs_walkup','Mid-rise')],['M1','M2'],(0,50),range(0,51,10))
b=graph([('evening_walkup','Walk-up'),('evening_mid','Mid-rise'),('evening_high','High-rise')],['M5','grid250'],(-8,2),range(-8,3,2))
s='''<!doctype html><meta charset="utf-8"><title>Beyond Location · Team 14</title>
<style>
@page{size:594mm 841mm;margin:0}*{box-sizing:border-box}body{margin:0;color:#123448;font:27pt/1.29 Lato;background:#fff}
header{padding:24mm 30mm 21mm;background:#103348;color:white}
small{display:block;font:bold 18pt Lato;letter-spacing:1mm;color:#8edcd3;text-transform:uppercase}
h1{font:900 73pt/1.06 Lato;letter-spacing:-.6mm;margin:11mm 0 9mm}header p{font-size:30pt;max-width:510mm;margin:0}
.strip{background:#def1ed;padding:10mm 30mm;font-size:28pt;color:#104d4e}
main{margin:19mm 30mm 0;display:flex;justify-content:space-between}article{width:249mm}
h2{font:900 36pt/1.1 Lato;margin:3mm 0 7mm}h3{font:bold 19pt Lato;color:#0a716e;letter-spacing:.7mm;margin:0;text-transform:uppercase}
p{margin:0 0 6mm}.legend{margin:6mm 0 0;font:bold 21pt Lato;color:#0a716e}.legend span{color:#b64321;margin-left:10mm}
.note{font-size:21pt;color:#405d68;margin:4mm 0 7mm}hr{border:none;border-top:1mm solid #cadae0;margin:12mm 0}
table{width:100%;border-collapse:collapse;font-size:24pt;margin:6mm 0}td,th{text-align:right;padding:4mm 2mm;border-bottom:.45mm solid #abc0c6}td:first-child,th:first-child{text-align:left}th{background:#eaf2f3;font-size:22pt}
strong{color:#096761}.box{background:#f9ede5;padding:8mm 10mm;margin-top:9mm;font-size:24pt}.box b{color:#9d3516}
footer{position:absolute;bottom:0;left:0;width:100%;background:#103348;color:white;padding:12mm 30mm;font-size:21pt}footer b{font-size:24pt;color:#8edcd3}footer p{margin:4mm 0 0}
</style>
<header><small>National Tsing Hua University　 /　 ISS4066　 /　 Team 14</small>
<h1>Can everyday services help predict<br>Taipei housing prices?</h1>
<p>Waste access, management and extension records reduce prediction error by <b>1.12%</b> after we account for conventional features. The relationship with waste access depends on which homes we compare.</p></header>
<div class="strip"><b>55,975 sales</b>　　 27,455 addresses　　 12 Taipei districts　　 2021 Q1 – 2026 Q3</div>
<main><article>
<h3>01　Building type</h3><h2>How much of the price gap remains?</h2>
<p>High-rises sell for 44.65% more per ping than walk-ups in the simplest model. The gap falls to <strong>9.65%</strong> after adjustment.</p>
<div class="legend">Building type only <span>After adjustment</span></div>'''+a+'''
<p class="note">Fitted price per ping relative to walk-ups. Lines show 95% address-clustered intervals.</p>
<p>We compare homes of similar size, age and relative floor within the same district and sale quarter. The controls enter together, so we cannot attribute the change to district alone.</p>
<hr><h3>02　Unseen addresses</h3><h2>How much do services improve predictions?</h2>
<p>Our baseline also includes MRT access and top-floor position. We add service records first, then extension disclosures.</p>
<table><tr><th>Model</th><th>Adj. R²</th><th>RMSE</th></tr><tr><td>Conventional</td><td>0.6355</td><td>17.7301</td></tr><tr><td>+ Services</td><td>0.6455</td><td>17.5578</td></tr><tr><td>+ Extensions (M5)</td><td>0.6484</td><td>17.5318</td></tr></table>
<p class="note">Adjusted R² uses log price. RMSE uses NT$10,000 per ping. We held out whole addresses in five folds, repeated five times.</p>
<p>RMSE falls by <strong>NT$1,983 per ping</strong> (95% paired interval NT$1,195–2,781). Services account for 87% of this gain in this order.</p>
<p>Removing waste access alone raises RMSE by <strong>NT$1,729 per ping</strong>. Removing management alone changes it by only −NT$5.</p></article><article><h3>03　Neighbourhood comparison</h3><h2>Does a nearby garbage stop mean a lower price?</h2>
<p>Compare homes 100 m closer to an evening stop. The result changes when we narrow the comparison from a district to a 250 m grid cell.</p>
<div class="legend">Same district <span>Same grid cell</span></div>'''+b+'''
<p class="note">Adjusted percentage differences with 95% address-clustered intervals. The local slopes differ by building class (joint p &lt; 0.001).</p>
<p>For walk-ups and mid-rises, the local estimates are close to zero. For high-rises, the estimate stays negative at <strong>−2.49%</strong>. Street traffic or other unmeasured conditions could contribute to the pattern.</p>
<hr><h3>04　Management</h3><h2>Does management change the relationship?</h2>
<p>We tested whether the price associations with evening stops and fixed disposal sites vary with management registration. The joint test was inconclusive <b>(p = 0.176)</b>.</p>
<p>A registered organization may handle maintenance without collecting waste. A better measure would record whether residents actually have a shared disposal room.</p>
<div class="box"><b>A price comparison in metres</b><br>For a 30-ping walk-up, the 4.94% rooftop disclosure gap corresponds to about 345 m of MRT proximity in M5. The calculation cannot tell us how far a buyer would walk.</div>
</article></main>
<footer><b>For a housing comparison, start with similar homes on similar streets.</b>
<p>Sources · Ministry of the Interior transaction records and Taipei City Open Data. Team 14, Beyond Location, Tables 5–12. Observational estimates describe associations. 2026 coverage is incomplete.</p></footer>'''
Path('Team14_Poster_A1.html').write_text(s,encoding='utf-8')
HTML(string=s).write_pdf('Team14_Poster_A1.pdf')
