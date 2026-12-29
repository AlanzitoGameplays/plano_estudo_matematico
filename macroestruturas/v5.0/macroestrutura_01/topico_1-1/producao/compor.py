"""Composição local 1.1, edição regular R1. Executar com Python 3.14."""
import re
from html import escape as esc
from pathlib import Path

root = Path(__file__).resolve().parent.parent
base = root.parents[3]/'ferramentas/base'
name = 'Topico_1.1_Linguagem_e_Logica_Matematica_V5.0'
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
    for t in re.findall(r'\\exists!|\\text\{[^{}]*\}|\\(?:bigl|bigr|Bigl|Bigr).|\\(?:[a-zA-Z]+|.)|[_^].|\d+|\S', tex):
        if t[0] in '_^':
            tag = 'msup' if t.startswith('^') else 'msub'
            assert t in ('^2','^n','_N','_a','_1','_2')
            nodes.append(f'<{tag}>{nodes.pop()}{row(t[1])}</{tag}>')
        elif t.startswith(r'\text{'):
            nodes.append('<mtext>'+esc(t[6:-1]).replace(' ','&#160;')+'</mtext>')
        elif t[1:] in spaces and t.startswith('\\'):
            nodes.append(f'<mspace width="{spaces[t[1:]]}em"/>')
        elif t == r'\exists!':
            nodes.append('<mo lspace="0em" rspace=".12em">∃!</mo>')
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
                if t[1:] not in symbols:
                    raise ValueError(f"Comando desconhecido {t} em {tex}")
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
        assert len(cells[0]) in (2,4) and all(len(x)==len(cells[0]) for x in cells)
        if all(not c[0].strip() for c in cells):
            cells = [[b] for a,b in cells]
        def cell(c):
            if not c.strip():
                return '<mtd></mtd>'
            if c.strip() in ('I','II','III','IV'):
                return '<mtd><mtext>'+c.strip()+'</mtext></mtd>'
            return '<mtd><mrow>'+row(c)+'</mrow></mtd>'
        tree = '<mtable>' +''.join('<mtr>'+''.join(cell(c) for c in line)+'</mtr>' for line in cells)+'</mtable>'
    else:
        tree = '<mrow>'+row(tex)+'</mrow>'
    return f'<{tag} class="{style}" data-tex="{esc(tex)}"><math xmlns="http://www.w3.org/1998/Math/MathML" display="inline">{tree}</math></{tag}>'

def inline(s):
    def prose(x):
        x = re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',esc(x))
        x = re.sub(r'\*([^*]+)\*',r'<em>\1</em>',x)
        return re.sub(r'\[(.*?)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',x)
    bits=s.split('$')
    assert len(bits)%2==1,s
    x=prose(''.join(f'@@{i}@@' if i%2 else v for i,v in enumerate(bits)))
    return re.sub(r'@@(\d+)@@',lambda m:formula(bits[int(m[1])]),x)

def syntax_tree(s):
    stack=[]
    for line in s.splitlines():
        depth=(len(line)-len(line.lstrip()))//4
        node=[inline(line.strip().removeprefix('- ')),[]]
        if depth:
            stack[depth-1][1].append(node)
        else:
            tree=node
        stack[depth:]=[node]
    def render(node):
        label,children=node
        return '<li>'+label+('<ul>'+''.join(map(render,children))+'</ul>' if children else '')+'</li>'
    return '<ul class="tree">'+render(tree)+'</ul>'

def table(s,n):
    styles = ("analysis truth comparison truth truth translation comparison comparison comparison matrix comparison "
              "worksheet truth analysis translation matrix matrix analysis truth truth truth truth analysis analysis matrix matrix analysis").split()
    rows = [[c.strip() for c in x[1:-1].split('|')] for x in s.splitlines()]
    assert all(len(r)==len(rows[0]) for r in rows)
    def tr(r,head=False):
        out = ''
        for j,x in enumerate(r):
            y = inline(x)
            if head or (not j and n in (1,2,4,5,6,8,9,10,13,14,15,16,18,22,23,24,25,26)):
                scope = 'col' if head else 'row'
                out += f'<th scope="{scope}">{y}</th>'
            else:
                out += f'<td>{y}</td>'
        return '<tr>'+out+'</tr>'
    return f'<div class="table-wrap"><table class="{styles[n]}-table"><thead>'+tr(rows[0],True)+'</thead><tbody>'+''.join(map(tr,rows[2:]))+'</tbody></table></div>'

def compose():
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
                if part=='Parte I':
                    section('Texto Teórico')
                label = '<h1 class="outline-root">Texto Teórico</h1>' if part=='Parte I' else 'Texto Teórico'
                add(f'<header class="part-opening"><div class="part-label">{label}</div><h2 class="part-title">{s[3:]}</h2></header>',True)
            elif s in ('## Exercícios','## Gabarito comentado'):
                role = 'q' if s=='## Exercícios' else 'r'
                title = 'Texto Prático — Exercícios' if role=='q' else s[3:]
                section(title)
                add(f'<header class="section-opening"><h1 class="section-title">{title}</h1></header>',True)
            elif s.startswith('## Refer'):
                add(f'<h2 class="movement refs">{s[3:]}</h2>',True)
            elif s.startswith('### Investigação'):
                add(f'<h3 class="movement">{s[4:]}</h3>',True)
            elif s.startswith('#### Modalidade'):
                add(f'<div class="minor-title modality">{s[5:]}</div>',True)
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
            elif s.startswith('- ') and '\n    - ' in s:
                add(syntax_tree(s),role=='q')
            elif s.startswith(('1. ','- ')):
                tag = 'ol' if s[0]=='1' else 'ul'
                items = re.split(r'(?m)^(?:\d+\. |- )',s)[1:]
                add(f'<{tag}>'+''.join('<li>'+inline(x.strip())+'</li>' for x in items)+f'</{tag}>', tag=='ol')
            else:
                assert not s.startswith('#') and '$$' not in s, s
                add('<p>'+inline(s)+'</p>', s.startswith('*Adaptação') or s.endswith('perguntas que convém separar.'))
    assert n==27
    output = []
    for ctx,blocks in sections:
        output.append(f'<section class="source-section" data-context="{ctx}">')
        start = 0
        for i,(node,join) in enumerate(blocks):
            nxt = blocks[i+1][0] if i+1<len(blocks) else ''
            if nxt.startswith(('<p>Escreva a condicional correspondente','<p>Queremos garantir','<p>Traduza e avalie','<p>Partindo sempre','<p>Seria possível obter','<p>Escreva as cinco','<ul class="tree"','<ul><li>E —','<p>O critério exato é','<p>A condicional é <span','<p>Como <span class="math-inline" data-tex="x\\le N"','<p>Nas comparações,','<p>Escreva com quantificadores e avalie','<p>Com essa distância,','<p>A segunda soma excede')):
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
    head = head.replace('Plano_Matematico_Base_V1.0.css',name+'.css').replace('Base HTML/CSS do Plano de Estudo Matemático para instanciação de apostilas.', 'Tópico 1.1 · Teoria, exercícios e gabarito comentado.').replace('Plano de Estudo Matemático — Base HTML/CSS V1.0','1.1 — Linguagem e Lógica Matemática · V5.0 · R1')
    head = head.replace('class="theme--math"','class="theme--math topico-1-1"').replace('[IDENTIDADE DA APOSTILA]','1.1   ·   Linguagem e Lógica Matemática   /   V5.0 · R1')
    head = head.replace('[TÓPICO / BLOCO / UNIDADE]','Tópico 1.1').replace('[TÍTULO DA APOSTILA]','Linguagem e Lógica Matemática').replace('APOSTILA DE ESTUDO — [ANO]','V5.0   ·   REVISÃO 1 · CANDIDATO À EDIÇÃO DEFINITIVA')
    head = head.replace('</div>\n            </div>', '</div>\n                <div class="macro">Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático</div>\n            </div>',1)
    head = head.replace('PLANO DE ESTUDO MATEMÁTICO</div>', 'PLANO DE ESTUDO MATEMÁTICO V5.0</div>')
    head = head.replace('<div class="cover-rule"', '<div class="contents">Texto Teórico e Texto Prático com gabarito comentado</div>\n                <div class="cover-rule"')
    return head+'\n'.join(output)+'\n</div>\n</main>\n    '+template[template.index('<script>'):]

css = read(base,'*.css')+"""
/* Tópico 1.1 · V5.0 · extensões locais */
.topico-1-1 { --text-size: 10pt; }
.topico-1-1 .macro { margin-top:3mm; font-size:11pt; color:white }
.topico-1-1 .contents { margin-top:5mm; color:var(--secondary); font-size:12pt }
.topico-1-1 .part-opening:not(:first-child) { margin-top:6mm }
.topico-1-1 .part-title { font-size:16.5pt }
.topico-1-1 .movement { font: bold 13pt/1.18 var(--font-heading); color:var(--primary);
    margin:5mm 0 2.3mm; padding-bottom:1.6mm; border-bottom:.4mm solid var(--support) }
.topico-1-1 .entry { display:flex; align-items:baseline; justify-content:space-between; gap:3mm; font-size:10.7pt; margin:3.3mm 0 1.1mm }
.topico-1-1 .entry.r { color:var(--accent) }
.topico-1-1 a { color:var(--secondary); text-underline-offset:.18em }
.topico-1-1 .entry a { white-space:nowrap; font:normal 8pt var(--font-heading) }
.topico-1-1 .page-content > :first-child { margin-top:0 }
.topico-1-1 math { font:normal 1em var(--font-math); text-transform:none; letter-spacing:normal }
.topico-1-1 .big { font-size:1.13em }
.topico-1-1 .larger { font-size:1.32em }
.topico-1-1 mtd { text-align:left; padding:.18em }
.topico-1-1 .math-line { margin:2mm auto 2.6mm; text-align:center; font-size:11pt }
.topico-1-1 .math-structural { font-weight:normal }
.topico-1-1 table { table-layout:auto; width:auto; min-width:49%; margin:auto; font-size:9pt }
.topico-1-1 :is(td,th) { padding:1.25mm 3mm; text-align:center; vertical-align:middle; text-transform:none; letter-spacing:normal }
.topico-1-1 th .math-inline { color:inherit; font-size:9.5pt }
.topico-1-1 tbody th { color:var(--primary); background:inherit; font:inherit }
.topico-1-1 :is(.translation-table,.comparison-table) :is(th,td) { text-align:left }
.topico-1-1 .worksheet-table { width:85%; table-layout:fixed }
.topico-1-1 .worksheet-table td { height:9mm }
.topico-1-1 .matrix-table { border-collapse:collapse; background:white }
.topico-1-1 .matrix-table tbody tr { background:white }
.topico-1-1 .matrix-table td { font:11pt "Segoe UI Symbol",var(--font-body); min-width:14mm }
.topico-1-1 ul { font-size:.94em }
/* Listas e alinhamentos da edição */
.topico-1-1 .tree { margin:2mm 0 2mm 6mm; font-size:11pt; line-height:1.18 }
.topico-1-1 .tree ul { margin:0 0 0 1mm; padding-left:7mm; border-left:.3mm solid var(--border); font-size:inherit }
.topico-1-1 .tree li { list-style:none; margin:0 }
.topico-1-1 mtd:nth-child(odd):not(:only-child) { text-align:right }
.topico-1-1 mtd:nth-child(3) { padding-left:1.5em }
.topico-1-1 .modality { margin:4mm 0 1.5mm; font-size:10pt }
.topico-1-1 .item-title:not(.entry) { margin-bottom:1.1mm }
.topico-1-1 .comparison-table th:first-child { min-width:25mm }
.topico-1-1 .matrix-table td { white-space:pre; word-spacing:1mm }
.topico-1-1 .matrix-table { min-width:56% }
.topico-1-1 .page-content > ol { padding-left:8mm }
.topico-1-1 strong math { font-weight:bold }
"""
if __name__=='__main__':
    for ext,data in [('html',compose()),('css',css)]:
        (root/f'{name}.{ext}').write_text(data,encoding='utf8',newline='\n')
