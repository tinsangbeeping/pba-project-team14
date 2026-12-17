"""Render the editable Quarto source with Pandoc and WeasyPrint."""
from pathlib import Path
import subprocess, os
from weasyprint import HTML
os.chdir(Path(__file__).resolve().parent)
html=subprocess.check_output(['pandoc','-f','markdown','-t','html5','Team14_Merged.qmd']).decode()
HTML(string='<!doctype html><meta charset="utf-8"><title>The Value of Space and Accessibility in Taipei’s Housing Market</title><style>'+Path('paper.css').read_text(encoding='utf-8')+'</style>'+html,base_url=Path.cwd().as_uri()+'/').write_pdf('Team14_Merged.pdf')
