"""Composição local 1.1, revisão 1. Executar com Python 3.14."""
import re
from html import escape as esc
from pathlib import Path

root = Path(__file__).resolve().parent
base = root.parents[2]/'ferramentas/base'
name = 'Topico_1.1_Linguagem_e_Logica_Matematica_V5.0_Experimental'
def read(folder, pattern):
    path, = folder.glob(pattern)
    return path.read_text(encoding='utf-8-sig')

theory, practice = [read(root/'fontes', f'Texto_{k}*.md') for k in 'TP']
symbols = dict(zip('cdot colon equiv exists forall ge in land ldots le leftrightarrow lor models ne neg to'.split(),
                   '⋅:≡∃∀≥∈∧…≤↔∨⊨≠¬→', strict=True))
spaces = {' ':'.33', ',':'.167', 'quad':'1', 'qquad':'2'}
def row(tex):
    # Vocabulário fechado dos mestres. Índice e expoente de um só caractere.
    nodes = []
    for t in re.findall(r'\\text\{[^{}]*\}|\\(?:bigl|bigr|Bigl|Bigr).|\\(?:[a-zA-Z]+|.)|[_^].|\d+|\S', tex):
        if t[0] in '_^':
            tag = 'msup' if t == '^2' else 'msub'
            assert t in ('^2','_N')
            nodes.append(f'<{tag}>{nodes.pop()}{row(t[1])}</{tag}>')
        elif t.startswith(r'\text{'):
            nodes.append('<mtext>'+esc(t[6:-1]).replace(' ','&#160;')+'</mtext>')
        elif t[1:] in spaces and t.startswith('\\'):
            nodes.append(f'<mspace width="{spaces[t[1:]]}em"/>')
        elif t.isdigit():
            nodes.append(f'<mn>{t}</mn>')
        elif t.isalpha():
            nodes.append(f'<mi>{t}</mi>')
        else:
            size = ''
            if t.startswith(('\\big','\\Big')):
                size = ' class="big"' if t[1]=='b' else ' class="larger"'
                t = t[-1]
            elif t in (r'\{',r'\}'):
                t = t[-1]
            elif t.startswith('\\'):
                t = symbols[t[1:]]
            assert t in '()[]{}=+-,.:<>' or t in symbols.values(), (t,tex)
            nodes.append(f'<mo{size}>{esc(t.replace("-","−"))}</mo>')
    return ''.join(nodes)

def formula(tex, display=False):
    aligned = tex.strip().startswith(r'\begin{aligned}')
    tag, style = ('div','math-structural' if aligned else 'math-line') if display else ('span','math-inline')
    if aligned:
        lines = tex.strip().removeprefix(r'\begin{aligned}').removesuffix(r'\end{aligned}').split(r'\\')
        cells = [x.split('&') for x in lines]
        assert all(len(x)==2 for x in cells)
        if all(not a.strip() for a,b in cells):
            cells = [[b] for a,b in cells]
        tree = '<mtable>'+''.join('<mtr>'+''.join('<mtd><mrow>'+row(c)+'</mrow></mtd>' for c in line)+'</mtr>' for line in cells)+'</mtable>'
    else:
        tree = '<mrow>'+row(tex)+'</mrow>'
    return f'<{tag} class="{style}" data-tex="{esc(tex)}"><math xmlns="http://www.w3.org/1998/Math/MathML" display="inline">{tree}</math></{tag}>'

def inline(s):
    def prose(x):
        x = re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',esc(x))
        x = re.sub(r'\*([^*]+)\*',r'<em>\1</em>',x)
        return re.sub(r'\[(.*?)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',x)
    return ''.join(formula(x) if i%2 else prose(x) for i,x in enumerate(s.split('$')))

def table(s,n):
    styles = ['truth','truth','truth','translation','comparison','comparison','matrix',
              'worksheet','truth','matrix','analysis','truth','truth','truth','truth','analysis','matrix']
    rows = [[c.strip() for c in x[1:-1].split('|')] for x in s.splitlines()]
    assert all(len(r)==len(rows[0]) for r in rows)
    def tr(r,head=False):
        out = ''
        for j,x in enumerate(r):
            y = inline(x)
            if head or (not j and n in (0,2,3,5,6,9,11,15,16)):
                scope = 'col' if head else 'row'
                out += f'<th scope="{scope}">{y}</th>'
            else:
                out += f'<td>{y}</td>'
        return '<tr>'+out+'</tr>'
    return f'<div class="table-wrap"><table class="{styles[n]}-table"><thead>'+tr(rows[0],True)+'</thead><tbody>'+''.join(map(tr,rows[2:]))+'</tbody></table></div>'

def compose(separate=False):
    sections = []
    n = 0
    role = 't'
    def section(context):
        sections.append((context,[]))
    def add(html,join=False):
        sections[-1][1].append((html,join))
    for source in (theory,practice):
        text = source[source.index('## '):].strip()
        for s in re.split(r'\n\s*\n',text):
            s = s.strip()
            if s.startswith('## Parte'):
                part = s[3:].split(' — ')[0]
                if separate or part=='Parte I':
                    section('Texto Teórico'+(' · '+part if separate else ''))
                label = '<h1 class="outline-root">Texto Teórico</h1>' if part=='Parte I' else 'Texto Teórico'
                add(f'<header class="part-opening"><div class="part-label">{label}</div><h2 class="part-title">{s[3:]}</h2></header>',True)
            elif s in ('## Exercícios','## Gabarito comentado'):
                role = 'q' if s=='## Exercícios' else 'r'
                title = 'Texto Prático — Exercícios' if role=='q' else s[3:]
                section(title)
                add(f'<header class="section-opening"><h1 class="section-title">{title}</h1></header>',True)
            elif s.startswith('## Refer'):
                add(f'<h2 class="movement refs">{s[3:]}</h2>',True)
            elif s.startswith('### '):
                tag,cl = ('div','item-title') if role=='t' else ('h2','movement')
                add(f'<{tag} class="{cl}">{s[4:]}</{tag}>',True)
            elif s.startswith('#### '):
                num = int(s[5:].split('.')[0])
                target,label = ('r','Resolução') if role=='q' else ('q','Questão')
                add(f'<div class="item-title entry {role}" id="{role}-{num}"><span>{s[5:]}</span><a href="#{target}-{num}">{label} {num}</a></div>',True)
            elif s.startswith('$$'):
                assert s.endswith('$$')
                add(formula(s[2:-2],True))
            elif s.startswith('|'):
                add(table(s,n))
                n += 1
            elif s.startswith(('1. ','- ')):
                tag = 'ol' if s[0]=='1' else 'ul'
                items = re.split(r'(?m)^(?:\d+\. |- )',s)[1:]
                add(f'<{tag}>'+''.join('<li>'+inline(x.strip())+'</li>' for x in items)+f'</{tag}>', tag=='ol')
            else:
                assert not s.startswith('#') and '$$' not in s, s
                add('<p>'+inline(s)+'</p>', s.startswith('*Adaptação') or s.endswith('perguntas que convém separar.'))
    assert n==17
    output = []
    for ctx,blocks in sections:
        output.append(f'<section class="source-section" data-context="{ctx}">')
        start = 0
        for i,(node,join) in enumerate(blocks):
            nxt = blocks[i+1][0] if i+1<len(blocks) else ''
            if nxt.startswith(('<p>Qual das conclusões','<p>Nas comparações,','<p>Escreva com quantificadores e avalie','<p>Com essa distância,')):
                continue
            if join or nxt.startswith(('<div class="math-', '<ol>', '<div class="table-wrap"','<p>(a)')) or (node.startswith('<p>(') and re.match(r'<p>\([b-d]\)',nxt)):
                continue
            group = [x for x,_ in blocks[start:i+1]]
            if len(group)>1:
                group[0] = group[0].replace('>',f' data-keep-count="{len(group)}">',1)
            output.extend(group)
            start = i+1
        assert start==len(blocks)
        output.append('</section>')
    template = read(base,'*.html')
    head = template[:template.index('<section class="source-section"')]
    head = head.replace('Plano_Matematico_Base_V1.0.css',name+'.css').replace('Base HTML/CSS do Plano de Estudo Matemático para instanciação de apostilas.', 'Tópico 1.1 · Teoria, exercícios e gabarito comentado.').replace('Plano de Estudo Matemático — Base HTML/CSS V1.0','1.1 — Linguagem e Lógica Matemática · V5.0 Experimental')
    head = head.replace('class="theme--math"','class="theme--math piloto"').replace('[IDENTIDADE DA APOSTILA]','1.1   ·   Linguagem e Lógica Matemática   /   V5.0 Experimental')
    head = head.replace('[TÓPICO / BLOCO / UNIDADE]','Tópico 1.1').replace('[TÍTULO DA APOSTILA]','Linguagem e Lógica Matemática').replace('APOSTILA DE ESTUDO — [ANO]','V5.0   ·   CANDIDATO EDITORIAL EXPERIMENTAL')
    head = head.replace('</div>\n            </div>', '</div>\n                <div class="macro">Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático</div>\n            </div>',1)
    head = head.replace('<div class="cover-rule"', '<div class="contents">Texto Teórico e Texto Prático com gabarito comentado</div>\n                <div class="cover-rule"')
    return head+'\n'.join(output)+'\n</div>\n</main>\n    '+template[template.index('<script>'):]

css = read(base,'*.css')+"""
/* Tópico 1.1 · V5.0 · extensões experimentais */
.piloto { --text-size: 10pt; }
.piloto .macro { margin-top:3mm; font-size:11pt; color:white }
.piloto .contents { margin-top:5mm; color:var(--secondary); font-size:12pt }
.piloto .part-opening:not(:first-child) { margin-top:6mm }
.piloto .part-title { font-size:16.5pt; white-space:nowrap }
.piloto .movement { font: bold 13pt/1.18 var(--font-heading); color:var(--primary);
    margin:5mm 0 2.3mm; padding-bottom:1.6mm; border-bottom:.4mm solid var(--support) }
.piloto .entry { display:flex; align-items:baseline; justify-content:space-between; gap:3mm; font-size:10.7pt; margin:3.3mm 0 1.1mm }
.piloto .entry.r { color:var(--accent) }
.piloto a { color:var(--secondary); text-underline-offset:.18em }
.piloto .entry a { white-space:nowrap; font:normal 8pt var(--font-heading) }
.piloto .page-content > :first-child { margin-top:0 }
.piloto math { font:normal 1em var(--font-math); text-transform:none; letter-spacing:normal }
.piloto .big { font-size:1.13em }
.piloto .larger { font-size:1.32em }
.piloto mtd { text-align:left; padding:.18em }
.piloto .math-line { margin:2mm auto 2.6mm; text-align:center; font-size:11pt }
.piloto .math-structural { font-weight:normal }
.piloto table { table-layout:auto; width:auto; min-width:49%; margin:auto; font-size:9pt }
.piloto :is(td,th) { padding:1.25mm 3mm; text-align:center; vertical-align:middle; text-transform:none; letter-spacing:normal }
.piloto th .math-inline { color:inherit; font-size:9.5pt }
.piloto tbody th { color:var(--primary); background:inherit; font:inherit }
.piloto :is(.translation-table,.comparison-table) :is(th,td) { text-align:left }
.piloto .worksheet-table { width:85%; table-layout:fixed }
.piloto .worksheet-table td { height:9mm }
.piloto .matrix-table { border-collapse:collapse; background:white }
.piloto .matrix-table tbody tr { background:white }
.piloto .matrix-table td { font:11pt "Segoe UI Symbol",var(--font-body); min-width:14mm }
.piloto ul { font-size:.94em }
.piloto ol { display:flex; justify-content:space-around; padding:0 4mm }
"""
if __name__=='__main__':
    for ext,data in [('html',compose()),('css',css)]:
        (root/f'{name}.{ext}').write_text(data,encoding='utf8',newline='\n')
