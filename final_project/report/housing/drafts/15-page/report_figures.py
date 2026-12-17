"""Regenerate the two main report figures from the archived contrasts."""
from pathlib import Path
import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

here = Path(__file__).resolve().parent
with (here.parents[3] / "output/unified_effects.csv").open(encoding="utf-8-sig") as f:
    effects = {(r["model"], r["contrast"]): [float(r[c]) for c in ("pct","low95","high95")]
               for r in csv.DictReader(f)}

def plot(name, rows, models, limits, ticks):
    fig, ax = plt.subplots(figsize=(8, 1.1 + .58*len(rows)))
    ax.set_xlim(*limits)
    ax.set_xticks(ticks)
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_yticks(range(len(rows)), [label for key,label in rows])
    ax.set_ylim(len(rows)-.55,-.55)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=7,labelsize=11)
    ax.grid(axis='x',color='#dce3e6')
    ax.axvline(0,color='#8899a0',lw=1)
    for (model,title),offset,color,marker in zip(models,[-.16,.16],['#194862','#b44b25'],['o','s']):
        for j,(key,_) in enumerate(rows):
            v,lo,hi=effects[model,key]
            ax.errorbar(v,j+offset,xerr=[[v-lo],[hi-v]],color=color,fmt=marker,
                        capsize=4,lw=2,label=title if j==0 else None)
            ax.text(hi+.016*(limits[1]-limits[0]),j+offset,f'{v:+.2f}%',va='center',color=color,fontsize=10)
    ax.legend(loc='lower center',bbox_to_anchor=(.5,1),ncol=2,frameon=False,fontsize=11)
    fig.tight_layout(pad=.35)
    fig.savefig(here / f'figures/{name}.png',dpi=240)
    plt.close(fig)

if __name__ == "__main__":
    plot("building_gaps",[("high_vs_walkup","High-rise"),("mid_vs_walkup","Mid-rise")],
         [("M1","Building type only"),("M2","After adjustment")],(-1,56),range(0,51,10))
    plot("local_services",[("mrt","MRT entrance"),("management","Management"),
         ("dropoff","Fixed drop-off site"),("evening_walkup","Evening · walk-up"),
         ("evening_mid","Evening · mid-rise"),("evening_high","Evening · high-rise")],
         [("M5","District controls"),("grid250","250 m grid controls")],(-8,4.5),range(-8,5,2))
