"""Build eight independent portrait A4 sheets and one landscape A1 board."""
import csv
from pathlib import Path
import fitz
from weasyprint import HTML
from reportlab.graphics.barcode.qrencoder import QRCode

HERE=Path(__file__).resolve().parent
OUT=HERE.parents[1]/'output'
URL='https://github.com/tinsangbeeping/pba-project-team14/tree/team14-merged-report'
def read(path):
    with path.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
effects={(r['model'],r['contrast']):[float(r[k]) for k in ('pct','low95','high95')] for r in read(OUT/'unified_effects.csv')}
models=read(HERE/'models.csv')
gain=read(HERE/'gains.csv')[2]
drop=float(gain['RMSE_reduction'])
pct=100*drop/float(models[0]['RMSE'])
assert round(pct,2)==1.12 and round(float(read(HERE/'tests.csv')[-1]['p']),3)==.176

def chart(rows, pair, lower, upper, ticks):
    h=len(rows)*129+49
    def pos(v):return 160+460*(v-lower)/(upper-lower)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" width="100%" height="{h*183/760}mm" font-family="Lato" font-size="25" fill="#143348">'
    def line(x,y,a,b,col,w):return f'<path d="M{x} {y} L{a} {b}" stroke="{col}" stroke-width="{w}"/>'
    for tick in ticks:
        x=pos(tick)
        s+=line(x,10,x,h-43,'#849ca5' if not tick else '#d6e3e5',2)
        s+=f'<text x="{x}" y="{h-9}" text-anchor="middle">{tick}%</text>'
    for i,(key,label) in enumerate(rows):
        y=68+i*129
        s+=f'<text x="1" y="{y+7}" font-weight="bold">{label}</text>'
        for model,dy,color in zip(pair,[-25,25],['#00726b','#ba431c']):
            v,lo,hi=effects[model,key]
            z=y+dy
            s+=line(pos(lo),z,pos(hi),z,color,6)
            for a in (lo,hi):s+=line(pos(a),z-12,pos(a),z+12,color,3)
            s+=f'<circle cx="{pos(v)}" cy="{z}" r="10" fill="{color}"/><text x="{pos(hi)+15}" y="{z+8}" font-weight="bold" fill="{color}">{v:+.2f}%</text>'
    return s+'</svg>'

def qr():
    code=QRCode(6,1)
    code.addData(URL)
    code.make()
    paths=''.join(f'M{x+4} {y+4}h1v1h-1z' for y,row in enumerate(code.modules) for x,v in enumerate(row) if v)
    return f'<a href="{URL}"><svg xmlns="http://www.w3.org/2000/svg" width="48mm" height="48mm" viewBox="0 0 49 49"><rect width="49" height="49" fill="white"/><path d="{paths}"/></svg></a>'

def table(head,rows):
    return '<table><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows)+'</table>'

def panel(label,title,content,foot):
    n=len(pages)+1
    pages.append(f'<section><header><b>{n:02}</b>　{label}</header><h1>{title}</h1>{content}<footer>{foot}</footer></section>')

pages=[]
panel('NTHU　 /　 ISS4066　 /　 TEAM 14','Beyond location',f'''
<h2>Can everyday services help predict Taipei housing prices?</h2>
<p>Two homes may be equally close to the MRT. In one building you can leave rubbish in a shared room. In another you may need to meet a truck after work.</p>
<p>Do waste access, management and extension records tell us more than the usual property details?</p>
<div class="big">{pct:.2f}%</div>
<p><b>Lower prediction error</b> at unseen addresses when we add these records. The link with evening stops varies by building type.</p>''','TAIPEI CITY　 /　 2021 Q1 – 2026 Q3　 /　 55,975 SALES')
panel('BUILDING TYPE　 /　 FIGURE 1','How much of the price gap remains?', '''
<p>High-rises sell for more per ping than walk-ups. The estimated gap shrinks by <b>35 percentage points</b> when we compare similar homes.</p>
<div class="legend">Building type only　　 <span>After adjustment</span></div>'''+chart([('high_vs_walkup','High-rise'),('mid_vs_walkup','Mid-rise')],['M1','M2'],0,50,range(0,51,10))+'''
<small>Relative to walk-ups. Lines show 95% address-clustered intervals.</small>
<p>We adjust for area, age, relative floor, district and sale quarter together. The comparison cannot assign the change to any one factor.</p>''','M1 AND M2　 /　 MERGED REPORT, PAGE 8')
panel('PREDICTION　 /　 TABLE 1','What do the extra records add?',f'''
<div class="big">NT${drop*10000:,.0f}</div>
<p>Reduction in RMSE per ping. The 95% paired interval runs from NT${float(gain['low95'])*10000:,.0f} to NT${float(gain['high95'])*10000:,.0f}.</p>'''+table(['Model','Adj. R²','RMSE'],[(label,f"{float(r['adjusted_R2_log']):.4f}",f"{float(r['RMSE']):.4f}") for label,r in zip(['Conventional','+ Services','+ Extensions (M5)'],models)])+'''
<small>Adjusted R² uses log price. RMSE uses NT$10,000 per ping. Lower RMSE means more accurate predictions.</small>
<p>The baseline already includes MRT access and top-floor position. Services account for <b>87% of the gain</b> when entered first.</p>''','SAME SALES AND FOLDS　 /　 REPORT, PAGES 9–10')
panel('NEIGHBOURHOODS　 /　 FIGURE 2','What changes on nearby streets?', '''
<p>Estimated price difference for a home <b>100 m closer</b> to an evening garbage stop.</p>
<div class="legend">Same district　　 <span>Same 250 m grid cell</span></div>'''+chart([('evening_walkup','Walk-up'),('evening_mid','Mid-rise'),('evening_high','High-rise')],['M5','grid250'],-8,2,range(-8,3,2))+'''
<small>95% address-clustered intervals. The local slopes differ by building class (joint p &lt; 0.001).</small>
<p>For walk-ups and mid-rises, local estimates are close to zero. The high-rise estimate stays negative. Street traffic could help explain the pattern.</p>''','DISTRICT AND GRID MODELS　 /　 REPORT, PAGE 11')
panel('DATA　 /　 ONE ROW PER SALE','Which homes enter the study?', '''
<p>We matched Taipei transaction records to city addresses, MRT entrances and municipal waste locations across all 12 districts.</p>
<div class="steps"><b>70,168</b> screened residential sales<br><b>69,148</b> with a unique location<br><b>55,975</b> with age and floor data</div>
<p>The final sample covers <b>27,455 addresses</b>. Some buildings appear multiple times.</p>
<p>We measure straight-line distances. Current stops may differ from those operating at the time of sale. Coverage of 2026 is incomplete.</p>''','MINISTRY OF THE INTERIOR + TAIPEI OPEN DATA　 /　 PP. 4–5')
panel('METHODS　 /　 VALIDATION','How did we test the gain?', '''
<p>We fit linear regressions for <b>log price per ping</b>. Each ping is about 3.31 m².</p>
<h3>Hold out entire addresses</h3>
<p>We trained on four folds and tested on the fifth, repeating five-fold validation five times. Sales at one address always stayed together.</p>
<h3>Compare identical test sales</h3>
<p>We resampled saved address losses 2,000 times, keeping the same draws across models. This measures uncertainty for fixed predictions.</p>
<h3>Remove one group at a time</h3>
<p>Without waste access, RMSE rose by NT$1,729 per ping. Removing management alone changed it by only −NT$5.</p>''','PAIRED ADDRESS BOOTSTRAP　 /　 REPORT, PAGES 6–10')
panel('SERVICES　 /　 INTERPRETATION','Can management replace a truck stop?', '''
<p>We tested whether associations with two public services varied with registered management.</p>'''+table(['100 m closer','No org.','With org.'],[('Evening · walk-up','−5.66%','−5.21%'),('Fixed site · all','+0.40%','+0.30%')])+'''
<p>The two interactions were inconclusive <b>(joint p = 0.176)</b>. A management organization may handle maintenance without collecting waste.</p>
<aside><b>Another way to read a price gap</b><br>For a 30-ping walk-up, the 4.94% rooftop disclosure gap corresponds to about 345 m of MRT proximity in M5. We did not observe how far buyers would walk.</aside>''','M6 AND THE M5 ILLUSTRATION　 /　 REPORT, PAGES 12, 15')
panel('TAKEAWAY　 /　 TEAM 14','Compare similar homes on similar streets.', '''
<p>Services and extension records help prediction a little. A nearby stop can also identify the type of street a home sits on.</p>
<p><b>For a buyer</b>, ask when and where residents can leave rubbish. The management flag alone cannot answer that question.</p>
<p><b>For future research</b>, verify shared disposal rooms, operating hours and walking routes. Ask buyers which details they considered before moving.</p>
<div class="scan">'''+qr()+'''<div>Scan for the report, data and code<br><small>Team 14 · PBA<br>team14-merged-report</small></div></div>''','OBSERVATIONAL STUDY　 /　 AI ASSISTANCE DOCUMENTED IN REPO')

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:20pt/1.28 Lato,sans-serif;color:#143348}section{width:210mm;height:296.95mm;padding:13mm;position:relative;break-after:page}
header,footer{font:700 11.7pt Lato,sans-serif;letter-spacing:.38mm}
header{color:#006861;padding-bottom:5mm;border-bottom:1mm solid;margin-bottom:9mm}
header b{font-size:17pt}footer{position:absolute;bottom:12mm;left:13mm;right:13mm;font-size:10pt;border-top:.4mm solid;padding-top:4mm}
h1{margin:0 0 8mm;font:900 34pt/1.06 Lato,sans-serif;letter-spacing:-.35mm}
h2{font-size:24pt;margin:0 0 8mm;line-height:1.17}h3{margin:6mm 0 2mm;font-size:18pt;color:#00726b}
p{margin:0 0 6mm}small{display:block;font-size:15pt;line-height:1.28;color:#435966;margin:3mm 0 6mm}
.big{font-size:53pt;font-weight:900;letter-spacing:-.6mm;color:#00726b;line-height:1.15;margin-bottom:2mm}
.legend{font:bold 14pt Lato;color:#00726b;margin:6mm 0 2mm}.legend span{color:#ba431c}svg{display:block}
table{border-collapse:collapse;width:100%;font-size:15.7pt;margin:6mm 0}td,th{padding:4mm 1.8mm;border-bottom:.35mm solid #adc2c5;text-align:right}th{background:#deefeb;font-size:14pt}td:first-child,th:first-child{text-align:left}aside{background:#faede5;padding:6mm;font-size:17.5pt}aside b{color:#9e3718}
.steps{line-height:1.9;background:#e6f3ef;padding:5mm;margin-bottom:7mm;font-size:16pt}.steps b{font-size:21pt;color:#006861;margin-right:2mm}
section:first-child,section:last-child{background:#103348;color:white}section:first-child h1{font-size:42pt}section:first-child header,section:last-child header,section:first-child .big,section:last-child small{color:#91e4cd}
.scan{display:flex;align-items:center;gap:7mm;font-weight:700;margin-top:8mm}.scan small{margin-bottom:0}
@media screen{body{display:grid;grid-template-columns:repeat(4,210mm)}}"""
html='<!DOCTYPE html><meta charset="UTF-8"><title>Beyond location · Team 14</title><style>'+css+'</style><body>'+'\n'.join(pages)+'</body>'
(HERE/'Panels.html').write_text(html,encoding='utf8')
HTML(string=html).write_pdf(HERE/'Team14_8xA4.pdf')
tiles=fitz.open(HERE/'Team14_8xA4.pdf')
assert len(tiles)==8
board=fitz.open()
mm=72/25.4
p=board.new_page(width=841*mm,height=594*mm)
for i,page in enumerate(tiles):
    x=.5+210*(i%4)
    y=297*(i//4)
    rect=fitz.Rect(x*mm,y*mm,(x+210)*mm,(y+297)*mm)
    p.show_pdf_page(rect,tiles,i)
    assert all((page.rect+(21,21,-21,-21)).contains(fitz.Rect(w[:4])) for w in page.get_text('words'))
board.save(HERE/'Team14_Landscape_A1.pdf',garbage=4,deflate=True)
