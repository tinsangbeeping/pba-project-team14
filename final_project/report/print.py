"""Run after Quarto. Requires WeasyPrint and fonts with Traditional Chinese coverage."""
from weasyprint import HTML
name = 'showcase'
doc=HTML(filename=name+'.html').render()
print(name, len(doc.pages), [(round(p.width), round(p.height)) for p in doc.pages])
doc.write_pdf(name+'.pdf')
