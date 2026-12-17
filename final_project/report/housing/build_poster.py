"""Build the Team 14 poster and two 8-page A4 print layouts.

Run: python build_poster.py
Dependencies: weasyprint, pymupdf
The editable HTML is the single design source; estimates are report snapshots.
"""
from pathlib import Path
from io import BytesIO
import fitz
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent
MM = 72 / 25.4
W, H = 841 * MM, 594 * MM
PW, PH = 210 * MM, 297 * MM

def build_a1():
    source = (ROOT / "Team14_Poster_A1.html").read_text(encoding="utf-8")
    # Render the design at its logical dimensions, then scale vector output to A1.
    source = source.replace("@page{size:841mm 594mm;margin:0}", "@page{size:1682px 1188px;margin:0}").replace("width:841mm;height:594mm", "width:1682px;height:1188px").replace("zoom:1.8897637795", "zoom:1")
    rendered = HTML(string=source, base_url=str(ROOT)).write_pdf()
    with fitz.open(stream=rendered, filetype="pdf") as src:
        assert len(src) == 1, "HTML must render as one poster"
        out = fitz.open()
        page = out.new_page(width=W, height=H)
        page.show_pdf_page(page.rect, src, 0)
        out.set_metadata({"title": "The Value of Space and Accessibility in Taipei’s Housing Market", "author": "Team 14"})
        out.save(ROOT / "Team14_Poster_A1.pdf", garbage=4, deflate=True)
        out.close()

def tile(borderless):
    filename = "Team14_A4_8_Borderless.pdf" if borderless else "Team14_A4_8_Trim.pdf"
    margin = 0 if borderless else 5 * MM
    scale = min(4*(PW-2*margin)/W, 2*(PH-2*margin)/H)
    cw, ch = W*scale/4, H*scale/2
    x0, y0 = (PW-cw)/2, (PH-ch)/2
    dest = fitz.Rect(x0,y0,x0+cw,y0+ch)
    with fitz.open(ROOT / "Team14_Poster_A1.pdf") as src:
        out = fitz.open()
        for r in range(2):
            for c in range(4):
                p = out.new_page(width=PW,height=PH)
                clip = fitz.Rect(c*W/4,r*H/2,(c+1)*W/4,(r+1)*H/2)
                p.show_pdf_page(dest,src,0,clip=clip)
                if not borderless:
                    for x,y,sx,sy in [(dest.x0,dest.y0,-1,-1),(dest.x1,dest.y0,1,-1),(dest.x0,dest.y1,-1,1),(dest.x1,dest.y1,1,1)]:
                        p.draw_line((x+sx*1.5*MM,y),(x+sx*3.6*MM,y),color=(.35,.35,.35),width=.4)
                        p.draw_line((x,y+sy*1.5*MM),(x,y+sy*3.6*MM),color=(.35,.35,.35),width=.4)
                    for label,fs,y in [(f"TEAM 14  |  TILE {r*4+c+1}/8  |  ROW {r+1}, COLUMN {c+1}",7.5,4.7*MM),("PRINT AT 100%  |  TRIM TO CROP MARKS  |  ASSEMBLE 4 x 2",7,PH-3*MM)]:
                        width = fitz.get_text_length(label,fontname="helv",fontsize=fs)
                        p.insert_text(((PW-width)/2,y),label,fontname="helv",fontsize=fs,color=(.25,.32,.36))
        out.set_metadata({"title": "Team 14 research poster — 8 A4 tiles", "author": "Team 14"})
        out.save(ROOT / filename,garbage=4,deflate=True)
        out.close()

if __name__ == "__main__":
    build_a1()
    tile(True)
    tile(False)
    print("Created A1 poster and two 8-page A4 layouts (row-major, 4 x 2).")
