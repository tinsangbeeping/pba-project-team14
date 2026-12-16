"""Split the A1 landscape PDF into four columns by two rows of portrait A4."""
import fitz
from collections import Counter
mm=72/25.4
doc=fitz.open("Team14_A1.pdf")
src=doc[0]
W,H=src.rect.width,src.rect.height
assert len(doc)==1 and abs(W/mm-841)<.2 and abs(H/mm-594)<.2
out=fitz.open()
for i in range(8):
    cx,cy=(i%4+.5)*W/4,(i//4+.5)*H/2
    # Discard only the extra 0.125 mm of white margin on each side.
    clip=fitz.Rect(cx-105*mm,cy-H/4,cx+105*mm,cy+H/4)
    pg=out.new_page(width=210*mm,height=297*mm)
    pg.show_pdf_page(pg.rect,doc,0,clip=clip)
    for word in pg.get_text("words"):
        assert (pg.rect+(18,18,-18,-18)).contains(fitz.Rect(word[:4])),word
assert Counter(w[4] for w in src.get_text("words"))==Counter(w[4] for pg in out for w in pg.get_text("words"))
out.save("Team14_8xA4.pdf",garbage=4,deflate=True)
