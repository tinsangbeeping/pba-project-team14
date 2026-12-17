import fitz
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
doc=fitz.open('Team14_Poster_A1.pdf')
p=doc[0];mm=72/25.4;W,H=p.rect.width,p.rect.height
w,h=297*mm,210*mm
for border in [False,True]:
 d=fitz.open()
 scale=1 if border else .91
 stepX=W/2;stepY=h if border else H/4
 dx=(w-stepX*scale)/2;dy=(h-stepY*scale)/2
 bleed=0 if border else 2*mm
 y0=(H-4*stepY)/2
 for i in range(8):
  r,c=divmod(i,2)
  x=c*stepX;y=y0+r*stepY
  dest=d.new_page(width=w,height=h)
  cl=fitz.Rect(x-bleed/scale,y-bleed/scale,x+stepX+bleed/scale,y+stepY+bleed/scale)&p.rect
  rect=fitz.Rect(dx+(cl.x0-x)*scale,dy+(cl.y0-y)*scale,dx+(cl.x1-x)*scale,dy+(cl.y1-y)*scale)
  dest.show_pdf_page(rect,doc,0,clip=cl,keep_proportion=False)
  if not border:
   for a,sgn in [(dx,-1),(w-dx,1)]:
    for b,v in [(dy,-1),(h-dy,1)]:
     dest.draw_line((a+sgn*2.3*mm,b),(a+sgn*6*mm,b),width=.55)
     dest.draw_line((a,b+v*2.3*mm),(a,b+v*4.6*mm),width=.55)
   dest.insert_text((dx,dy-2.55*mm),f'TEAM 14    /    {i+1} of 8     Row {r+1}   {"LEFT" if c==0 else "RIGHT"}     |     A4 landscape     |     Print at 100%     |     Trim to the corner marks',fontname='hebo',fontsize=7.4,color=(.14,.22,.26))
 d.set_toc([[1,f'Row {i//2+1} - {["Left","Right"][i%2]}',i+1] for i in range(8)])
 name='Team14_A4_8_'+('Borderless' if border else 'Trim')+'.pdf'
 d.save(name,garbage=4,deflate=True)
 d=fitz.open(name)
 assert len(d)==8
 for page in d:
  assert abs(page.rect.width-w)<.01 and abs(page.rect.height-h)<.01
 d.close()
 print(name)
