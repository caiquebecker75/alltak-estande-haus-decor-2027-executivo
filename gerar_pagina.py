# Gera index.html da página do executivo (sem custo). Rodar: python3 -E gerar_pagina.py
import os, json, re, html
AQUI = os.path.dirname(os.path.abspath(__file__))
EXE = "/Volumes/hd caique becker/Mac Caique/Projetos/alltak-stand-novo/executivo"
D = json.load(open(os.path.join(EXE, "documentos", "_dados.json"), encoding="utf-8"))
REL = "https://github.com/caiquebecker75/alltak-estande-haus-decor-2027-executivo/releases/download/R00/"
e = html.escape
mb = lambda p: f"{os.path.getsize(p) / 1e6:.0f} MB".replace(".", ",") if os.path.getsize(p) > 1e6 else f"{os.path.getsize(p) / 1e3:.0f} kB"
R = os.path.join(AQUI, "_release")
IX = json.load(open(os.path.join(EXE, "completo", "_indice.json"), encoding="utf-8"))
CPL = IX["completo"]
PARTES = "".join(f"<a class='doc parte' href='{REL}{x['arquivo']}'><b>Parte {x['n']} · {e(x['titulo'])}</b><span>para {e(x['quem'])}</span><small>{x['paginas']} páginas · PDF {mb(os.path.join(R, x['arquivo']))}</small></a>" for x in IX["partes"])

cad = []
for c, x in D["cadernos"].items():
    if c == "AK00": continue
    f = f"{c}_executivo_R00.pdf"
    extra = " · opção B" if c == "AK03" else (" · opção A" if c == "AK02" else (" · executado pela montadora" if c == "AK12" else ""))
    peso = f"{x['massa']:,.0f}".replace(",", ".")
    cad.append(f"<a class='cad' href='{REL}{f}'><b>{c}</b><span>{e(x['nome'])}</span><small>{x['qtd']} un.{(' · ' + peso + ' kg cada') if c != 'AK12' else ''} · {x['folhas']} folhas{extra} · PDF {mb(os.path.join(R, f))}</small></a>")
g = dict(nome="Caderno geral: implantação, elevações, suspensão, iluminação, engenharia elétrica, portas e ferragens, comunicação visual e montagem", folhas=json.load(open(os.path.join(EXE, "AK00", "_resumo.json")))["folhas"])

DOCS = [
    ("Memorial descritivo", "Alltak_Memorial_Descritivo_R00_MINUTA.docx", "o estande, as 2 opções de testeira, peças, materiais, quem faz o quê, acessibilidade e segurança"),
    ("Memorial de cálculo", "Alltak_Memorial_de_Calculo_R00_MINUTA.xlsx", "massas e centro de gravidade, cargas, suspensão, flechas, tombamento, empurrão de uso, vidro, elétrica, pendências e fontes"),
    ("Memorial elétrico", "Alltak_Memorial_Eletrico_R00_MINUTA.docx", "fornecimento, quadro de cargas, cabos, queda de tensão, caminho dos cabos, aterramento"),
    ("Dados para ART e RRT", "Alltak_Dados_para_ART_RRT_MINUTA.docx", "dados da obra e escopo de cada responsabilidade técnica: projeto, execução, montadora, suspensão e elétrica"),
    ("Pedido de pontos à GL Events", "Alltak_Pedido_Pontos_Suspensao_GL_Events_MINUTA.docx", "8 pontos com X, Y, Z e carga nas 2 opções de testeira"),
    ("Conferência do manual do expositor", "Alltak_Conferencia_Manual_Expositor_R00.xlsx", "cada exigência do manual e como o projeto atende"),
    ("Plano de montagem, segurança e qualidade", "Alltak_Plano_Montagem_Seguranca_CQ_R00.docx", "sequência D-4 a D-1, NR-35, NR-10, controle de qualidade e desmontagem"),
    ("Dossiê técnico preliminar", "Alltak_Dossie_Tecnico_Preliminar_R00.pdf", "resumo, verificações e as folhas de implantação, suspensão, elétrica e verificação de cada caderno"),
]
docs = "".join(f"<a class='doc' href='documentos/{f}'><b>{e(t)}</b><span>{e(d)}</span><small>{f.rsplit('.', 1)[1].upper()} · {mb(os.path.join(AQUI, 'documentos', f))}</small></a>" for t, f, d in DOCS)
SUSP = D["geral"]["susp"]; EL = D["geral"]["eletrica"]
mA, mB = D["cadernos"]["AK02"]["massa"], D["cadernos"]["AK03"]["massa"]
n = lambda v, k=0: f"{v:,.{k}f}".replace(",", "X").replace(".", ",").replace("X", ".")

import glob
_fe = sorted(f for f in os.listdir(os.path.join(AQUI, "artes", "fechadas")) if f.endswith(".pdf"))
ARTES = "".join(f"<a class='doc' href='artes/fechadas/{f}'><b>{e(f[:-4].split('_')[0])}</b><span>{e(' '.join(f[:-4].split('_')[1:]).replace('-', ' '))}</span><small>PDF fechado · {mb(os.path.join(AQUI, 'artes', 'fechadas', f))}"
                + (f" · <span style='display:inline'>aberto: </span>SVG e DXF" if os.path.exists(os.path.join(AQUI, 'artes', 'abertas', f[:-4] + '.svg')) else "") + "</small></a>" for f in _fe)
RENDERS = "".join(f"<a href='renders/{f}'><img loading='lazy' src='renders/{f}' alt=''></a>" for f in sorted(os.listdir(os.path.join(AQUI, "renders"))) if f.endswith(".jpg"))
ADES = "".join(f"<a href='renders/adesivos/{f}'><img loading='lazy' src='renders/adesivos/{f}' alt=''></a>" for f in sorted(os.listdir(os.path.join(AQUI, "renders", "adesivos"))) if f.endswith(".jpg"))
page = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Alltak · Estande Haus Decor 2027 · Projeto executivo</title><meta name="robots" content="noindex">
<style>
:root{{--ink:#00205B;--pet:#1F4E6B;--paper:#F3EBE0;--ouro:#C9A55C;--cinza:#5b6470}}
*{{box-sizing:border-box}}body{{margin:0;font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:var(--ink);background:#fbf8f3;line-height:1.45}}
header{{position:relative;min-height:62vh;display:flex;align-items:flex-end;background:#0d1b2a url(img/camera01.webp) center/cover}}
header:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,20,40,.05) 30%,rgba(0,20,40,.82))}}
.hd{{position:relative;z-index:1;padding:40px 6vw;color:#fff;max-width:1100px}}
.hd img{{height:30px;margin-right:18px;vertical-align:middle}}.hd .l75{{height:26px;filter:invert(1)}}
h1{{font-size:clamp(28px,4.4vw,52px);margin:14px 0 6px;line-height:1.05}}.hd p{{margin:0;font-size:17px;opacity:.9}}
main{{max-width:1100px;margin:0 auto;padding:28px 6vw 60px}}h2{{font-size:24px;margin:42px 0 6px}}.sub{{color:var(--cinza);margin:0 0 16px}}
.kpi{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:22px 0}}.kpi div{{background:#fff;border:1px solid #e6ddd0;border-radius:10px;padding:14px}}
.kpi b{{display:block;font-size:22px}}.kpi span{{font-size:13px;color:var(--cinza)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:10px}}
a.cad,a.doc,a.big{{display:block;background:#fff;border:1px solid #e6ddd0;border-radius:10px;padding:14px 16px;text-decoration:none;color:var(--ink);transition:.15s}}
a.cad:hover,a.doc:hover,a.big:hover{{border-color:var(--pet);box-shadow:0 4px 14px rgba(0,32,91,.08)}}
a b{{display:block;font-size:16px}}a span{{display:block;font-size:14px;margin:2px 0 4px}}a small{{color:var(--cinza);font-size:12px}}
a.big{{background:var(--pet);color:#fff;border:0}}a.big small{{color:#cfe0ea}}
.op{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.op figure{{margin:0;background:#fff;border:1px solid #e6ddd0;border-radius:10px;overflow:hidden}}
.op img{{width:100%;display:block;aspect-ratio:16/9;object-fit:cover}}.op figcaption{{padding:10px 14px;font-size:14px}}
table{{border-collapse:collapse;width:100%;background:#fff;font-size:13px}}td,th{{border:1px solid #e6ddd0;padding:6px 8px;text-align:left}}th{{background:var(--paper)}}
\n.rend{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:8px}}.rend img{{width:100%;display:block;border-radius:6px}}.ades{{grid-template-columns:repeat(auto-fill,minmax(340px,1fr))}}\n.aviso{{background:#fff4e5;border:1px solid #f0c98a;border-radius:10px;padding:14px 16px;font-size:14px;margin-top:14px}}
footer{{text-align:center;color:var(--cinza);font-size:13px;padding:30px}}@media(max-width:700px){{.op{{grid-template-columns:1fr}}}}
</style></head><body>
<header><div class="hd"><img src="img/alltak.png" alt="Alltak"><img class="l75" src="img/logo-75lab.png" alt="75 LAB">
<h1>Estande Alltak · Haus Decor 2027<br>Projeto executivo</h1><p>Ilha de 12 x 7 m (84 m²), lote B02, pavilhão 8, São Paulo Expo · revisão R00 de 10/12/2026</p></div></header>
<main>
<div class="kpi"><div><b>{len(D['cadernos']) + 1}</b><span>cadernos técnicos (AK00 a AK12)</span></div><div><b>{sum(x['folhas'] for x in D['cadernos'].values()) + g['folhas']}</b><span>folhas A2 cotadas</span></div>
<div><b>2 opções</b><span>de testeira: MDF ({n(mA)} kg) ou tecido ({n(mB)} kg)</span></div><div><b>{n(EL['total_tipico'] / 1000, 1)} kW</b><span>de carga típica; pedir 12 kVA trifásico</span></div>
<div><b>0</b><span>interferências entre as peças no estande montado</span></div></div>

<h2>Documento completo</h2><p class="sub">Tudo em um só arquivo, na ordem de leitura: renders, os 13 cadernos técnicos (AK00 a AK12, com o piso), os documentos técnicos, a lista consolidada de materiais e a lista das artes. Marcadores por seção e por folha.</p>
<div class="grid"><a class="big" href="{REL}{CPL['arquivo']}"><b>Baixar o documento completo</b><span>projeto executivo R00, {CPL['paginas']} páginas</span><small>PDF {mb(os.path.join(R, CPL['arquivo']))}</small></a></div>

<h2>Baixar só uma parte</h2><p class="sub">Recortes do documento completo para cada fornecedor, com as mesmas páginas. Cada página leva na margem de baixo o número dela no documento completo, então todos falam da mesma página.</p>
<div class="grid">{PARTES}</div>

<h2>As duas opções de testeira</h2><p class="sub">Mesma medida (4,0 x 2,5 x 1,0 m), mesmo quadro de luz e os mesmos 4 pontos de suspensão. Muda a casca.</p>
<div class="op"><figure><img src="img/camera27.webp" alt="Testeira em MDF"><figcaption><b>Opção A · MDF</b> (AK02): painéis caixão com o filme Alltak e logo em relevo nas 4 faces. {n(mA)} kg cada.</figcaption></figure>
<figure><img src="img/tecido_camera27.webp" alt="Testeira em tecido"><figcaption><b>Opção B · tecido tensionado</b> (AK03): quadro de alumínio com tecido sublimado. {n(mB)} kg cada.</figcaption></figure></div>

<h2>Por caderno</h2><p class="sub">Cada caderno recortado do documento completo: vistas cotadas, explodida, detalhes, planificados, plano de corte, verificação estrutural e montagem.</p>
<div class="grid"><a class="cad" href="{REL}AK00_executivo_R00.pdf"><b>AK00</b><span>{e(g['nome'])}</span><small>{g['folhas']} folhas · PDF {mb(os.path.join(R, 'AK00_executivo_R00.pdf'))}</small></a>{''.join(cad)}</div>

<h2>Documentos técnicos editáveis</h2><p class="sub">Os mesmos documentos que estão no documento completo, em Word e Excel, para os responsáveis técnicos completarem e assinarem.</p>
<div class="grid">{docs}</div>
<div class="aviso"><b>Minutas.</b> Os memoriais e as fichas de ART e RRT foram preparados pela 75 LAB com os números do executivo para os responsáveis técnicos (projeto, execução, montadora, GL Events e eletricista) revisarem, completarem e assinarem. Não são laudo, ART nem RRT. Piso, paredes da cozinha e do depósito, reforços, cabos de aço e pontos de rigging são dimensionados pelo engenheiro da montadora e da GL Events.</div>

<h2>Pontos de suspensão</h2><p class="sub">Cargas de serviço por ponto, medidas no modelo 3D. X da esquerda para a direita olhando da frente; Y do corredor da frente para o de trás.</p>
<table><tr><th>Ponto</th><th>Testeira</th><th>X (mm)</th><th>Y (mm)</th><th>Z do olhal (mm)</th><th>Opção A (kg)</th><th>Opção B (kg)</th></tr>
{''.join(f"<tr><td>{s['ponto']}</td><td>{e(s['testeira'])}</td><td>{n(s['X'])}</td><td>{n(s['Y'])}</td><td>{n(s['Z'])}</td><td>{n(s['kgA'], 1)}</td><td>{n(s['kgB'], 1)}</td></tr>" for s in SUSP)}</table>

<h2>Listas e arquivos de fábrica</h2>
<div class="grid"><a class="doc" href="listas/Estande-Alltak-HausDecor2027_lista-consolidada_R00.xlsx"><b>Lista consolidada</b><span>materiais e componentes de todos os cadernos, com pendências</span><small>XLSX</small></a>
<a class="doc" href="{REL}Estande-Alltak-HausDecor2027_DXF-facas-e-nesting_R00.zip"><b>DXF de corte</b><span>facas 1:1 de cada peça e planos de corte por chapa</span><small>ZIP {mb(os.path.join(R, 'Estande-Alltak-HausDecor2027_DXF-facas-e-nesting_R00.zip'))}</small></a>
<a class="doc" href="listas/LEIA-ME.txt"><b>LEIA-ME geral</b><span>como ler o executivo, ordem dos cadernos e pendências</span><small>TXT</small></a>
{''.join(f"<a class='doc' href='listas/{c}_lista-materiais.xlsx'><b>Lista de materiais {c}</b><span>{e(x['nome'])}</span><small>XLSX</small></a>" for c, x in D['cadernos'].items() if os.path.exists(os.path.join(AQUI, 'listas', f'{c}_lista-materiais.xlsx')))}</div>
<h2>Artes de produção</h2><p class="sub">Arquivos fechados (PDF 1:1 em CMYK com faca em cor especial) e abertos (SVG em camadas, DXF de corte e imagens de origem). A situação de cada arte está na planilha.</p>
<div class="grid"><a class="doc" href="artes/Alltak_Artes_de_Producao_R00.xlsx"><b>Lista das artes</b><span>código, arquivo, medida, material, quantidade e situação</span><small>XLSX</small></a>
<a class="doc" href="artes/LEIA-ME_artes.txt"><b>LEIA-ME das artes</b><span>como usar os arquivos e o que ainda falta da Alltak</span><small>TXT</small></a>
{ARTES}</div>
<h2>Superfícies em adesivo Alltak</h2><p class="sub">Piso, paredes e praticáveis dos módulos, testeiras em MDF, bancada, bar, móveis e paredes da cozinha e do depósito são 100% em adesivo Alltak, fornecido e aplicado pela equipe Alltak. Quem fabrica entrega a base em MDF laqueado liso (laca PU, topos selados, 7 dias de cura). Detalhes no caderno AK00, folha Superfícies em adesivo Alltak.</p>
<div class="rend ades">{ADES}</div>
<h2>Renders</h2><div class="rend">{RENDERS}</div>
</main><footer>75 LAB · Projeto executivo do estande Alltak para a Haus Decor 2027 · R00 de 10/12/2026</footer></body></html>"""
assert not re.search(r"R\$|custo|pre[çc]o|or[çc]amento|—|–|\bR12\b|\bV2\b|\bV3\b", page, re.I), "texto proibido"
open(os.path.join(AQUI, "index.html"), "w", encoding="utf-8").write(page)
print("ok", len(page))
