"""Composição local 1.2, edição regular R1. Executar com Python 3.14."""
import re
from html import escape as esc
from pathlib import Path

root = Path(__file__).resolve().parent.parent
base = root.parents[3]/'ferramentas/base'
name = 'Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0'
def read(folder, pattern):
    path, = folder.glob(pattern)
    return path.read_text(encoding='utf-8-sig')

theory, practice = [read(root/'fontes', f'Texto_{k}*.md') for k in 'TP']
symbols = dict(zip('Longleftrightarrow cdot cdots equiv exists forall ge in land ldots le leftrightarrow lor models ne neg square therefore to'.split(),
                   '⟺⋅⋯≡∃∀≥∈∧…≤↔∨⊨≠¬□∴→', strict=True))
spaces = {' ':'.33', ',':'.167', 'quad':'1', 'qquad':'2'}
def row(tex):
    # Vocabulário fechado e validação de todo o trecho consumido.
    nodes = []
    opened = []
    tokens = re.findall(r'\\exists!|\\frac\{m\}\{2\}|\\text\{[^{}]*\}|\\(?:bigl|bigr).|\\(?:[a-zA-Z]+|.)|_\{i\+1\}|[_^].|\d+|\S', tex)
    assert ''.join(''.join(tokens).split())==''.join(tex.split())
    for pos,t in enumerate(tokens):
        if t[0] in '_^':
            tag = 'msup' if t.startswith('^') else 'msub'
            assert t in ('^2','_N','_i','_k','_1','_2','_{i+1}')
            index = row(t[1]) if len(t)==2 else '<mrow>'+row(t[2:-1])+'</mrow>'
            # A base de uma potência pode ser toda a expressão delimitada.
            base = nodes.pop()
            nodes.append(f'<{tag}>{base}{index}</{tag}>')
        elif t==r'\frac{m}{2}':
            nodes.append('<mfrac><mi>m</mi><mn>2</mn></mfrac>')
        elif t.startswith(r'\text{'):
            nodes.append('<mtext>'+esc(t[6:-1]).replace(' ','&#160;')+'</mtext>')
        elif t[1:] in spaces and t.startswith('\\'):
            nodes.append(f'<mspace width="{spaces[t[1:]]}em"/>')
        elif t == r'\exists!':
            nodes.append('<mo lspace="0em" rspace=".12em">∃!</mo>')
        elif t=="'":
            nodes.append(f'<msup>{nodes.pop()}<mo>′</mo></msup>')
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
            assert t in '()[]{}=+-,.:<>/' or t in symbols.values(), (t,tex)
            if t in '([':
                opened.append((t,len(nodes)))
            nodes.append(f'<mo{size}>{esc(t.replace("-","−"))}</mo>')
            if t in ')]':
                left,start = opened.pop()
                assert (left,t) in (('(',')'),('[',']')),tex
                if tokens[pos+1:pos+2]==['^2']:
                    nodes[start:] = ['<mrow>'+''.join(nodes[start:])+'</mrow>']
    assert not opened,tex
    return ''.join(nodes)

def formula(tex, display=False):
    aligned = tex.strip().startswith(r'\begin{aligned}')
    tag, style = ('div','math-structural' if aligned else 'math-line') if display else ('span','math-inline')
    if aligned:
        lines = tex.strip().removeprefix(r'\begin{aligned}').removesuffix(r'\end{aligned}').split(r'\\')
        cells = [x.split('&') for x in lines]
        assert all(len(x)==2 and x[1].startswith('=') for x in cells)
        tree = '<mtable>'+''.join('<mtr>'+''.join('<mtd><mrow>'+row(c)+'</mrow></mtd>' for c in line)+'</mtr>' for line in cells)+'</mtable>'
    elif tex.strip().startswith(r'\boxed{'):
        assert tex.strip().endswith('}.')
        tree = '<mrow class="answer-box">'+row(tex.strip()[7:-2])+'</mrow>'
        style += ' result'
    else:
        tree = '<mrow>'+row(tex)+'</mrow>'
    if r'\frac' in tex:
        tree = '<mstyle displaystyle="true">'+tree+'</mstyle>'
    stop = '.' if style.endswith(' result') else ''
    return f'<{tag} class="{style}" data-tex="{esc(tex)}"><math xmlns="http://www.w3.org/1998/Math/MathML" display="inline">{tree}</math>{stop}</{tag}>'

def inline(s):
    def prose(x):
        x = re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',esc(x))
        x = re.sub(r'\*([^*]+)\*',r'<em>\1</em>',x)
        return re.sub(r'\[(.*?)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',x)
    bits=s.split('$')
    assert len(bits)%2==1,s
    x=prose(''.join(f'@@{i}@@' if i%2 else v for i,v in enumerate(bits)))
    return re.sub(r'@@(\d+)@@',lambda m:formula(bits[int(m[1])]),x)

def table(s,n):
    styles = ("comparison truth analysis pairs comparison comparison matrix comparison "
              "matrix matrix analysis matrix comparison analysis analysis matrix comparison "
              "matrix truth matrix matrix analysis matrix").split()
    rows = [[c.strip() for c in x[1:-1].split('|')] for x in s.splitlines()]
    assert all(len(r)==len(rows[0]) for r in rows)
    def tr(r,head=False):
        out = ''
        for j,x in enumerate(r):
            y = inline(x)
            if head or (not j and n not in (0,1,10)):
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
                extra = ' wide' if part=='Parte IV' else ''
                add(f'<header class="part-opening{extra}"><div class="part-label">{label}</div><h2 class="part-title">{s[3:]}</h2></header>',True)
            elif s in ('## Exercícios','## Gabarito comentado'):
                role = 'q' if s=='## Exercícios' else 'r'
                title = 'Texto Prático — Exercícios' if role=='q' else s[3:]
                section(title)
                add(f'<header class="section-opening"><h1 class="section-title">{title}</h1></header>',True)
            elif s.startswith('## Refer'):
                add(f'<h2 class="movement refs">{s[3:]}</h2>',True)
            elif s.startswith('### Investigação'):
                add(f'<h3 class="movement">{s[4:]}</h3>',True)
            elif role=='t' and s.startswith('#### '):
                add(f'<div class="item-title">{s[5:]}</div>',True)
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
            elif s.startswith('> '):
                lines = [inline(x[2:].strip()) for x in s.splitlines()]
                style = 'argument-stack' if len(lines)>1 else 'statement-example'
                add(f'<blockquote class="{style}">'+''.join('<div>'+x+'</div>' for x in lines)+'</blockquote>')
            elif s.startswith(('1. ','- ')):
                tag = 'ol' if s[0]=='1' else 'ul'
                items = re.split(r'(?m)^(?:\d+\. |- )',s)[1:]
                add(f'<{tag}>'+''.join('<li>'+inline(x.strip())+'</li>' for x in items)+f'</{tag}>',role=='q')
            else:
                assert not s.startswith('#') and '$$' not in s, s
                attr = ' class="attempt-block"' if s.startswith(('**Solução ','**Tentativa.')) else ''
                add(f'<p{attr}>'+inline(s)+'</p>',s.endswith('**') or s.startswith(('**Afirmação.','**Solução A.')))
    assert n==23
    output = []
    for ctx,blocks in sections:
        output.append(f'<section class="source-section" data-context="{ctx}">')
        start = 0
        for i,(node,join) in enumerate(blocks):
            nxt = blocks[i+1][0] if i+1<len(blocks) else ''
            if node.startswith(('<p>Para a passagem pedida,','<p>Nas investigações, escolha','<p>Compare posição por posição.')):
                continue
            if nxt.startswith(('<p>Há nove figuras.', '<p>Por que preencher a primeira', '<p>Compare com o argumento “Testei', '<p>A justificativa abrange todo', '<p>Para dois dias,', '<p>Isso ainda parece permitir',
                               '<p>A partir de <span','<p>Com três consultas,','<p>Generalize para qualquer número','<p>Investigue se AABBA',
                               '<p>Conclua (a) por contraposição','<p>Sem ordem temos 123','<p>Ao chegar a <span',
                               '<p>Reconstrua os passos omitidos')):
                continue
            if join or nxt.startswith(('<div class="math-', '<ol>', '<div class="table-wrap"','<blockquote','<ul>','<p>(a)')):
                continue
            if ctx.endswith('Exercícios') and nxt.startswith(('<p>(b)','<p>(c)','<p class="attempt-block"')):
                continue
            if re.match(r'<p>[a-zé]',nxt):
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
    head = head.replace('Plano_Matematico_Base_V1.0.css',name+'.css').replace('Base HTML/CSS do Plano de Estudo Matemático para instanciação de apostilas.', 'Tópico 1.2 · Teoria, exercícios e gabarito comentado.').replace('Plano de Estudo Matemático — Base HTML/CSS V1.0','1.2 — Argumentação, Demonstração e Refutação · V5.0 · R1')
    head = head.replace('class="theme--math"','class="theme--math topico-1-2"').replace('[IDENTIDADE DA APOSTILA]','1.2   ·   Argumentação, Demonstração e Refutação   /   V5.0 · R1')
    head = head.replace('[TÓPICO / BLOCO / UNIDADE]','Tópico 1.2').replace('[TÍTULO DA APOSTILA]','Argumentação, Demonstração e Refutação').replace('APOSTILA DE ESTUDO — [ANO]','V5.0   ·   REVISÃO 1 · CANDIDATO À EDIÇÃO DEFINITIVA')
    head = head.replace('</div>\n            </div>', '</div>\n                <div class="macro">Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático</div>\n            </div>',1)
    head = head.replace('PLANO DE ESTUDO MATEMÁTICO</div>', 'PLANO DE ESTUDO MATEMÁTICO V5.0</div>')
    head = head.replace('<div class="cover-rule"', '<div class="contents">Texto Teórico e Texto Prático com gabarito comentado</div>\n                <div class="cover-rule"')
    return head+'\n'.join(output)+'\n</div>\n</main>\n    '+template[template.index('<script>'):]

css = read(base,'*.css')+"""
/* Tópico 1.2 · V5.0 · extensões locais */
.topico-1-2 { --text-size: 10pt; }
.topico-1-2 .macro { margin-top:3mm; font-size:11pt; color:white }
.topico-1-2 .contents { margin-top:5mm; color:var(--secondary); font-size:12pt }
.topico-1-2 .part-opening:not(:first-child) { margin-top:6mm }
.topico-1-2 .part-title { font-size:16.5pt }
.topico-1-2 .wide .part-title { font-size:14.5pt }
.topico-1-2 .movement { font: bold 13pt/1.18 var(--font-heading); color:var(--primary);
    margin:5mm 0 2.3mm; padding-bottom:1.6mm; border-bottom:.4mm solid var(--support) }
.topico-1-2 .entry { display:flex; align-items:baseline; justify-content:space-between; gap:3mm; font-size:10.7pt; margin:3.3mm 0 1.1mm }
.topico-1-2 .entry.r { color:var(--accent) }
.topico-1-2 a { color:var(--secondary); text-underline-offset:.18em }
.topico-1-2 .entry a { white-space:nowrap; font:normal 8pt var(--font-heading) }
.topico-1-2 .page-content > :first-child { margin-top:0 }
.topico-1-2 math { font:normal 1em var(--font-math); text-transform:none; letter-spacing:normal }
.topico-1-2 .big { font-size:1.13em }
.topico-1-2 mtd { text-align:left; padding:.18em }
.topico-1-2 .math-line { margin:2mm auto 2.6mm; text-align:center; font-size:11pt }
.topico-1-2 .math-structural { font-weight:normal }
.topico-1-2 table { table-layout:auto; width:auto; min-width:49%; margin:auto; font-size:9pt }
.topico-1-2 :is(td,th) { padding:1.25mm 3mm; text-align:center; vertical-align:middle; text-transform:none; letter-spacing:normal }
.topico-1-2 th .math-inline { color:inherit; font-size:9.5pt }
.topico-1-2 tbody th { color:var(--primary); background:inherit; font:inherit }
.topico-1-2 :is(.comparison-table,.analysis-table) :is(th,td) { text-align:left }
.topico-1-2 .analysis-table th:first-child { min-width:20mm }
.topico-1-2 .matrix-table { border-collapse:collapse; background:white; min-width:56% }
.topico-1-2 .matrix-table tbody tr { background:white }
.topico-1-2 .matrix-table td { font:10pt "Segoe UI Symbol",var(--font-body); min-width:13mm }
.topico-1-2 .pairs-table td { white-space:pre; font:10pt "Segoe UI Symbol",var(--font-body) }
.topico-1-2 ul { font-size:.94em }
.topico-1-2 mtd:first-child { text-align:right }
.topico-1-2 .item-title:not(.entry) { margin-bottom:1.1mm }
.topico-1-2 .page-content > ol { padding-left:8mm }
.topico-1-2 strong math { font-weight:bold }
/* Passagens sob exame e cálculo do mínimo */
.topico-1-2 blockquote { margin:2mm 6mm 3mm; padding-left:3mm; border-left:.5mm solid var(--border) }
.topico-1-2 .argument-stack { width:fit-content }
.topico-1-2 .argument-stack div:last-child { margin-top:1mm; padding-top:1mm; border-top:1px solid var(--secondary) }
.topico-1-2 .attempt-block { margin-inline:4mm; text-align:left }
.topico-1-2 .result math { border:1pt solid var(--primary); padding:1.5mm 3mm }
.topico-1-2 #q-9 + p + .math-line { margin-block:4mm; font-size:13pt }
"""
if __name__=='__main__':
    for ext,data in [('html',compose()),('css',css)]:
        (root/f'{name}.{ext}').write_text(data,encoding='utf8',newline='\n')
