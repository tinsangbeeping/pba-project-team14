"""Run with PyMuPDF in the poster folder after exporting the full PDF."""
import fitz
doc=fitz.open("Team14_Poster.pdf")
src=doc[0]
width,height=src.rect.width/3,src.rect.height/2
assert len(doc)==1 and abs(width-210*72/25.4)<0.1 and abs(height-297*72/25.4)<0.1
out=fitz.open()
for i in range(6):
    x,y=(i%3)*width,(i//3)*height
    rect=fitz.Rect(x,y,x+width,y+height)
    pg=out.new_page(width=210*72/25.4,height=297*72/25.4)
    pg.show_pdf_page(pg.rect,doc,0,clip=rect)
    for w in src.get_text("words",clip=rect):
        assert (rect+(18,18,-18,-18)).contains(fitz.Rect(w[:4])),w
out.save("Team14_A4.pdf",garbage=4,deflate=True)
