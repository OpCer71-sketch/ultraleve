#!/usr/bin/env python3
"""docs/*.md -> pdf/*.pdf. Requer: pip install markdown, google-chrome, pdfunite."""
import glob, os, re, subprocess, tempfile, html
from concurrent.futures import ThreadPoolExecutor
import markdown
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS="""@page{size:A4;margin:18mm 16mm 18mm;@bottom-left{content:"Ultraleve | rev. 1 | preliminar, não liberado para voo";font:8pt sans-serif;color:#777}@bottom-right{content:counter(page) " / " counter(pages);font:8pt sans-serif;color:#777}}
body{font:10.5pt/1.5 "Noto Sans","DejaVu Sans",sans-serif;color:#1d2329}h1{font-size:23pt;line-height:1.2;color:#123c66;border-bottom:3px solid #c9772b;padding-bottom:6px;margin:0 0 14px}
h2{font-size:14.5pt;color:#123c66;margin:22px 0 8px;break-after:avoid}h3{font-size:11.5pt;margin:14px 0 4px;break-after:avoid}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:9.3pt;line-height:1.35}th{background:#123c66;color:#fff;text-align:left}th,td{border:1px solid #b9c4cf;padding:5px 7px;vertical-align:top}td:empty{height:18px}th:empty{width:62%}tr{break-inside:avoid}thead{display:table-header-group}tr:nth-child(even) td{background:#f5f8fb}
img{width:100%;border:1px solid #ccd4dc;margin:8px 0;break-inside:avoid;max-height:235mm;object-fit:contain}pre{font:6.6pt/1.4 "DejaVu Sans Mono",monospace;white-space:pre-wrap;background:#f5f8fb;padding:8px;border:1px solid #ccd4dc}code{font-size:9pt}li{margin:2px 0}.cx{display:inline-block;width:10px;height:10px;border:1.4px solid #333;margin-right:7px}li:has(.cx){list-style:none;margin-left:-16px}"""
def faz(f):
    n=os.path.basename(f)[:-3]; t=open(f,encoding="utf-8").read()
    t=re.sub(r'(?m)^((?!\s*(?:[-*] |\d+\. |\|))\S.*)\n(?=(?:- |1\. ))',r'\1\n\n',t)
    t=t.replace("- [ ] ",'- <span class="cx"></span>')
    if "<!--RESULTADO-->" in t: t=t.replace("<!--RESULTADO-->","<pre>"+html.escape(open(R+"/calculo/resultado.txt",encoding="utf-8").read())+"</pre>")
    b=markdown.markdown(t,extensions=["tables","fenced_code","sane_lists"]).replace('src="../',f'src="file://{R}/')
    with tempfile.TemporaryDirectory() as d:
        h=d+"/a.html"; open(h,"w",encoding="utf-8").write(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{n}</title><style>{CSS}</style>{b}</html>')
        subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu",f"--user-data-dir={d}/p","--allow-file-access-from-files","--no-pdf-header-footer",f"--print-to-pdf={R}/pdf/{n}.pdf","file://"+h],check=True,capture_output=True,timeout=90)
    return f"{R}/pdf/{n}.pdf"
if __name__=="__main__":
    os.makedirs(R+"/pdf",exist_ok=True)
    with ThreadPoolExecutor(2) as ex: L=list(ex.map(faz,sorted(glob.glob(R+"/docs/*.md"))))
    subprocess.run(["pdfunite",*L,R+"/pdf/ultraleve-completo.pdf"],check=True); print(len(L),"PDFs + completo")
