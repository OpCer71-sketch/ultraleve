#!/usr/bin/env python3
"""docs/*.md -> pdf/manual-ultraleve.pdf e pdf/fichas-de-oficina.pdf.
Confere links e imagens antes de gerar. Requer: pip install markdown e google-chrome."""
import glob, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import markdown
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS="""@page{size:A4;margin:18mm 16mm 18mm;@bottom-left{content:"Ultraleve Double Eagle + VW 1835 | rev. 3 | preliminar, não liberado para voo";font:8pt sans-serif;color:#777}@bottom-right{content:counter(page) " / " counter(pages);font:8pt sans-serif;color:#777}}
body{font:10.5pt/1.5 "Noto Sans","DejaVu Sans",sans-serif;color:#1d2329}h1{font-size:23pt;line-height:1.2;color:#123c66;border-bottom:3px solid #c9772b;padding-bottom:6px;margin:0 0 14px}
h2{font-size:14.5pt;color:#123c66;margin:22px 0 8px;break-after:avoid}h3{font-size:11.5pt;margin:14px 0 4px;break-after:avoid}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:9.3pt;line-height:1.35}th{background:#123c66;color:#fff;text-align:left}th,td{border:1px solid #b9c4cf;padding:5px 7px;vertical-align:top}td:empty{height:18px}th:empty{width:62%}tr{break-inside:avoid}thead{display:table-header-group}tr:nth-child(even) td{background:#f5f8fb}
img{width:100%;border:1px solid #ccd4dc;margin:8px 0;break-inside:avoid;max-height:235mm;object-fit:contain}img[src$=".jpg"]{display:block;width:80%;margin:8px auto 2px}p:has(>img[src$=".jpg"]){text-align:center;font-size:9pt;color:#555;break-inside:avoid}pre{font:6.6pt/1.4 "DejaVu Sans Mono",monospace;white-space:pre-wrap;background:#f5f8fb;padding:8px;border:1px solid #ccd4dc}code{font-size:9pt}li{margin:2px 0}.cx{display:inline-block;width:10px;height:10px;border:1.4px solid #333;margin-right:7px}section{break-before:page}section:first-of-type{break-before:auto}.capa{text-align:center;padding-top:32mm;break-after:page}.capa h1{font-size:32pt;border:0;margin-bottom:4px}.capa img{border:0;margin:14mm 0}.capa .av{border:2px solid #b8402a;color:#8f2d1c;padding:10px 14px;text-align:left}.toc{break-after:page}.toc ol{list-style:none;padding:0}.toc li{margin:5px 0;font-size:11pt;break-inside:avoid}.toc ul{list-style:none;padding-left:14px;margin:2px 0;columns:2}.toc ul li{font-size:8pt;margin:0;line-height:1.35}a{color:#1560a8;text-decoration:none}p:has(+ul),p:has(+ol){break-after:avoid}li:has(.cx){list-style:none;margin-left:-16px}"""
def confere():
    erros,usados=[],set()
    for f in glob.glob(R+"/docs/*.md")+[R+"/README.md"]:
        for alvo in re.findall(r"\]\(([^)#]+)\)",open(f,encoding="utf-8").read()):
            if alvo.startswith("http"): continue
            c=os.path.normpath(os.path.join(os.path.dirname(f),alvo)); usados.add(c)
            if not os.path.exists(c) and "/pdf/" not in c: erros.append(f"{os.path.basename(f)}: link quebrado {alvo}")
    erros+=[f"imagem sem uso: {os.path.basename(d)}" for d in glob.glob(R+"/desenhos/*.svg")+glob.glob(R+"/imagens/*.jpg") if d not in usados]
    return erros
def corpo(f):
    t=open(f,encoding="utf-8").read()
    t=re.sub(r"(?m)^((?!\s*(?:[-*] |\d+\. |\|))\S.*)\n(?=(?:- |1\. ))",r"\1\n\n",t).replace("- [ ] ",'- <span class="cx"></span>')
    n=os.path.basename(f)[:-3]; b=markdown.markdown(t,extensions=["tables","fenced_code","sane_lists"]).replace('src="../',f'src="file://{R}/')
    b=re.sub(r'href="([\w-]+)\.md"',lambda m:'href="#'+m[1]+'"' if m[1]!="fichas-de-oficina" or n==m[1] else 'href="https://github.com/OpCer71-sketch/ultraleve/blob/main/pdf/fichas-de-oficina.pdf"',b)
    k=[0]
    def h2(m): k[0]+=1; return f'<h2 id="{n}-{k[0]}">'
    b=re.sub(r"<h2>",h2,b)
    num=n[:2]+" " if n[:2].isdigit() else ""
    return n,b.replace("<h1>",f"<h1>{num}",1)
def pdf(nome,html):
    with tempfile.TemporaryDirectory() as d:
        open(d+"/a.html","w",encoding="utf-8").write(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{nome}</title><style>{CSS}</style>{html}</html>')
        subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu",f"--user-data-dir={d}/p","--allow-file-access-from-files","--no-pdf-header-footer","--generate-pdf-document-outline",f"--print-to-pdf={R}/pdf/{nome}.pdf",f"file://{d}/a.html"],check=True,capture_output=True,timeout=90)
if __name__=="__main__":
    e=confere()
    if e: sys.exit("\n".join(e))
    os.makedirs(R+"/pdf",exist_ok=True)
    D=[corpo(f) for f in sorted(glob.glob(R+"/docs/[0-9]*.md"))]
    toc="".join(f'<li><a href="#{n}"><b>{re.sub("<.*?>","",re.search("<h1>(.*?)</h1>",b)[1])}</b></a><ul>'+"".join(f'<li><a href="#{i}">{t}</a></li>' for i,t in re.findall(r'<h2 id="(.*?)">(.*?)</h2>',b))+"</ul></li>" for n,b in D)
    capa=f'<div class="capa"><h1>Manual do Ultraleve</h1><p>Double Eagle com motor VW 1835, para uma pessoa</p><img src="file://{R}/desenhos/partes-do-aviao.svg"><p class="av"><b>Projeto preliminar, não ensaiado.</b> Voar em aeronave experimental pode matar. Nada aqui está liberado para voo sem os planos originais do fabricante, a revisão de um engenheiro habilitado, todos os ensaios e um piloto formado.</p><p>Revisão 3</p></div>'
    manual=capa+f'<div class="toc"><h1>Sumário</h1><ol>{toc}</ol></div>'+"".join(f'<section id="{n}">{b}</section>' for n,b in D)
    fichas=corpo(R+"/docs/fichas-de-oficina.md")[1].replace("<h2","<h2 class='q'")
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda a:pdf(*a),[("manual-ultraleve",manual),("fichas-de-oficina","<style>h2.q:not(:first-of-type){break-before:page}</style>"+fichas)]))
    print("PDFs gerados")
