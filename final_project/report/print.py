"""Build the landscape showcase directly from showcase.qmd using Pandoc and WeasyPrint."""
from pathlib import Path
import subprocess
from weasyprint import HTML
folder=Path(__file__).resolve().parent
html=subprocess.check_output(['pandoc','-f','markdown','-t','html5','showcase.qmd'],cwd=folder).decode()
css=(folder/'showcase.css').read_text(encoding='utf8')
doc=HTML(string='<meta charset="utf-8"><title>Beyond location · Team 14</title><style>'+css+'</style><body>'+html+'</body>',base_url=folder.as_uri()+'/').render()
assert len(doc.pages)==5
doc.write_pdf(folder/'showcase.pdf')
