"""Composição local 1.3, edição regular R1. Executar com Python 3.14."""
import re
from html import escape as esc
from pathlib import Path

root = Path(__file__).resolve().parent.parent
base = root.parents[3]/'ferramentas/base'
name = 'Topico_1.3_Teoria_dos_Conjuntos_V5.0'
def read(folder, pattern):
    path, = folder.glob(pattern)
    return path.read_text(encoding='utf-8-sig')

theory, practice = [read(root/'fontes', f'Texto_{k}*.md') for k in 'TP']
symbols = dict(zip(
    'in notin subseteq subsetneq nsubseteq subset cap cup setminus varnothing triangle iff land lor ge le ne forall exists neg to leftrightarrow Longrightarrow alpha beta gamma ldots cdots cdot bullet bigcup bigcap'.split(),
    '∈∉⊆⊊⊈⊂∩∪∖∅△⇔∧∨≥≤≠∀∃¬→↔⟹αβγ…⋯⋅•⋃⋂',strict=True))
spaces = {' ':'.33', ',':'.167', 'quad':'1', 'qquad':'2'}
# Gramática da edição. Ler grupos completos antes de anexar índices e expoentes.
def row(tex):
    tokens=re.findall(r'\\text\{[^{}]*\}|\\(?:[a-zA-Z]+|.)|\d+|\S',tex)
    close={'(':')','[':']',r'\{':r'\}',r'\lvert':r'\rvert','|':'|','{':'}'}
    def fence(s,large=False):
        if s in ('{','}'): return ''
        ch='|' if s in ('|',r'\lvert',r'\rvert') else s[-1]
        attr=' class="big"' if large else ''
        return f'<mo{attr} fence="true" lspace="0" rspace="0">{ch}</mo>'
    i=0
    def peek():
        return tokens[i] if i<len(tokens) else ''
    def take():
        nonlocal i
        if not peek(): raise ValueError('Grupo incompleto em '+tex)
        i+=1
        return tokens[i-1]
    def atom():
        s=take()
        large=s in (r'\bigl',r'\left')
        if large: s=take()
        if s in close:
            inner=seq(close[s])
            if peek() in (r'\bigr',r'\right'): take()
            assert take()==close[s],tex
            return '<mrow>'+fence(s,large)+inner+fence(close[s],large)+'</mrow>'
        if s.startswith(r'\text{'):
            return '<mtext>'+esc(s[6:-1]).replace(' ','&#160;')+'</mtext>'
        if s==r'\mathcal':
            return '<mi mathvariant="normal">'+{'P':'𝒫','F':'ℱ'}[take()]+'</mi>'
        if s==r'\square':
            return '<mo class="blank">□</mo>'
        if s.startswith('\\'):
            op=s[1:]
            if op in spaces: return f'<mspace width="{spaces[op]}em"/>'
            if op not in symbols: raise ValueError(f'Comando desconhecido {s} em {tex}')
            s=symbols[op]
        elif not (s.isalnum() or s in '=+-,.:<>?'):
            raise ValueError(f'Símbolo inesperado {s} em {tex}')
        if s.isdigit(): return '<mn>'+s+'</mn>'
        if s.isalpha() or s=='∅': return '<mi>'+s+'</mi>'
        gap=' lspace=".13em" rspace=".13em"' if s in '∖∪∩△' else ''
        return f'<mo{gap}>'+esc(s.replace('-','−'))+'</mo>'
    def seq(end=None):
        result=[]
        while peek() and peek() not in (end,r'\bigr',r'\right'):
            base=atom()
            fields={}
            while peek() in ('_','^'):
                k=take()
                assert k not in fields,tex
                fields[k]=atom()
            if fields:
                tag='msubsup' if len(fields)==2 else 'msup' if '^' in fields else 'msub'
                base=f'<{tag}>'+base+fields.get('_','')+fields.get('^','')+f'</{tag}>'
            result.append(base)
        return ''.join(result)
    result=seq()
    assert i==len(tokens),tex
    return result

def formula(tex,display=False):
    s=tex.strip()
    boxed=s.startswith(r'\boxed{')
    stop=''
    if boxed:
        if s.endswith('.'): stop,s='.',s[:-1]
        assert s.endswith('}')
        s=s[7:-1].strip()
    aligned=s.startswith(r'\begin{aligned}')
    objects=s.startswith(r'\varnothing,\qquad \{\varnothing\},')
    if objects:
        tree='<mtable><mtr>'+''.join('<mtd><mrow>'+row(c)+'</mrow></mtd>' for c in s.split(r'\qquad'))+'</mtr></mtable>'
    elif aligned:
        assert s.endswith(r'\end{aligned}')
        lines=s.removeprefix(r'\begin{aligned}').removesuffix(r'\end{aligned}').split(r'\\')
        cells=[line.split('&') for line in lines]
        assert len(cells[0]) in (2,4,6) and all(len(line)==len(cells[0]) for line in cells)
        tree='<mtable>'+''.join('<mtr>'+''.join('<mtd><mrow>'+row(c)+'</mrow></mtd>' for c in line)+'</mtr>' for line in cells)+'</mtable>'
    else:
        tree='<mrow>'+row(s)+'</mrow>'
    tag,style=('div','math-structural' if aligned else 'math-line') if display else ('span','math-inline')
    if objects: style+=' objects'
    if boxed: style+=' result'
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
    styles = ("comparison comparison analysis truth comparison comparison comparison matrix matrix analysis "
              "analysis wide analysis profiles profiles matrix worksheet profiles comparison truth profiles comparison wide comparison").split()
    rows = [[c.strip() for c in x[1:-1].split('|')] for x in s.splitlines()]
    assert all(len(r)==len(rows[0]) for r in rows)
    def tr(r,head=False):
        out = ''
        for j,x in enumerate(r):
            y = inline(x)
            if head or (not j and n not in (3,5,16,17,19,21)):
                scope = 'col' if head else 'row'
                out += f'<th scope="{scope}">{y}</th>'
            else:
                out += f'<td>{y}</td>'
        return '<tr>'+out+'</tr>'
    return f'<div class="table-wrap"><table class="{styles[n]}-table"><thead>'+tr(rows[0],True)+'</thead><tbody>'+''.join(map(tr,rows[2:]))+'</tbody></table></div>'

# Identificadores sem dependência de página. Os perfis seguem a ordem dos contornos.
def label(x,y,value,kind='data',meta=''):
    return f'<text class="{kind}" x="{x}" y="{y}" {meta}>{esc(str(value))}</text>'

def diagram(key,caption,desc,w,h,body):
    return (f'<figure class="visual {key}" id="{key}"><svg viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="{key}-title {key}-desc" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{key}-title">{caption}</title><desc id="{key}-desc">{desc}</desc>'
            f'{body}</svg><figcaption>{caption}</figcaption></figure>')

def frame(w,h):
    return f'<rect class="universe" x="2" y="2" width="{w-4}" height="{h-4}"/>'+label(21,21,'U','name')

def ring(k,x,y,r,lx,ly):
    return f'<circle class="ring" data-set="{k}" cx="{x}" cy="{y}" r="{r}"/>'+label(lx,ly,k,'name')

def cards(euler=False):
    body=frame(440,202)
    if euler:
        body+=ring('E',218,101,91,166,49)+ring('M',248,101,48,248,73)
        groups={'VV':[(225,108,4),(247,108,8),(270,108,12)],'VF':[(166,82,2),(166,112,6),(166,142,10)],
                'FF':[(x,y,i) for x,nums in [(72,[1,3,5]),(366,[7,9,11])] for y,i in zip([62,102,142],nums)]}
        key,caption,desc='euler','Euler · Pares e múltiplos de 4','M está dentro de E. Em M, 4, 8 e 12. Em E fora de M, 2, 6 e 10. Os seis ímpares estão fora de E.'
    else:
        body+=ring('A',171,101,90,135,42)+ring('B',269,101,90,305,42)
        groups={'VF':[(139,87,2),(139,124,4)],'FV':[(304,78,7),(304,109,9),(304,140,11)],
                'VV':[(206,83,6),(234,83,8),(206,119,10),(234,119,12)],'FF':[(42,111,1),(397,82,3),(397,131,5)]}
        key,caption,desc='venn','Venn · Cartões da mesa','Em A somente, 2 e 4. Em B somente, 7, 9 e 11. Em ambos, 6, 8, 10 e 12. Fora dos dois, 1, 3 e 5.'
    for prof,points in groups.items():
        for x,y,k in points:
            body+=label(x,y,k,meta=f'data-profile="{prof}"')
    return diagram(key,caption,desc,440,202,body)

def levels(solution=False):
    xy={'':(220,220),'a':(72,154),'b':(220,154),'c':(368,154),
        'ab':(72,88),'ac':(220,88),'bc':(368,88),'abc':(220,22)}
    body=''
    for a,(x,y) in xy.items():
        for b,(u,v) in xy.items():
            if len(b)==len(a)+1 and set(a)<set(b):
                coords=f'x1="{x}" y1="{y}" x2="{u}" y2="{v}"'
                body+=f'<line class="gap" {coords}/><line class="edge" data-pair="{a}:{b}" {coords}/>'
    for k,(x,y) in xy.items():
        value='{'+', '.join(k)+'}' if k else '∅'
        if solution and k=='abc': value='T'
        body+=f'<rect class="node" x="{x-44}" y="{y-15}" width="88" height="30" rx="6"/>'
        body+=label(x,y,value,'choice',f'data-choice="{k}"')
    return diagram('andares' if solution else 'partes','Escolhas por número de peças',
                   'Do vazio até a escolha total. As doze ligações correspondem às adições de uma peça indicadas na tabela. Cruzamentos não são escolhas.',440,242,body)

def triple(solution=False):
    from math import sqrt
    body=frame(420,298)
    circles=[(210,102),(157,194),(263,194)]
    if solution:
        # Hachurar (A união C) menos B por segmentos, sem máscara rasterizada.
        for y in range(16,285,6):
            def span(i):
                x,v=circles[i]
                dx=sqrt(max(0,91**2-(y-v)**2))
                return (x-dx,x+dx) if dx else (500,-500)
            a,b,c=map(span,range(3))
            lo,hi=min(a[0],c[0]),max(a[1],c[1])
            for l,r in [(lo,min(hi,b[0])),(max(lo,b[1]),hi)]:
                if l+3<r: body+=f'<line class="shade" x1="{l+1:.2f}" x2="{r-1:.2f}" y1="{y}" y2="{y}"/>'
    for k,(x,y),(lx,ly) in zip('ABC',circles,[(320,50),(49,227),(371,227)]):
        body+=ring(k,x,y,91,lx,ly)
    locations={'VFF':(210,65),'FVF':(118,216),'FFV':(302,216),'VVF':(151,132),
               'VFV':(269,132),'FVV':(210,232),'VVV':(210,161),'FFF':(368,74)}
    values=['t − 1','t − 2','t − 2','6 − t','5 − t','4 − t','t','4 − t']
    if solution: values=['','','','p','','q','vazia','r']
    for (prof,(x,y)),v in zip(locations.items(),values,strict=True):
        if v: body+=label(x,y,v,'quantity',f'data-profile="{prof}"')
    if solution:
        return diagram('regiao','Hachuras · (A ∪ C) ∖ B','p em VVF, q em FVV e r em FFF. O centro está vazio. Hachuras em VFF, VFV e FFV. Ausência de marca não indica vazio.',420,298,body)
    return diagram('filtros','Três filtros · Quantidades por região',
                   'A acima, B abaixo à esquerda e C abaixo à direita. As oito expressões seguem os perfis da tabela, com t no centro.',420,298,body)

def witnesses():
    body=''
    for j in range(2):
        body+=f'<g transform="translate({j*306},0)">'+frame(294,172)
        body+=ring('B',110,86,73,74,45)+ring('C',184,86,73,220,45)+ring('A',147,86,30,147,71)
        for x,y,v in [(147,96,'p'),(78,96,'q'),(217 if j else 272,96,'r')]:
            body+=label(x,y,v,'point')
        body+='</g>'
    return diagram('testemunhas','Euler · Duas realizações em U','Nos dois casos p está em A, dentro de B e C, e q fica só em B. À esquerda r está no exterior e à direita só em C.',600,172,body)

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
                extra = ' wide' if part in ('Parte II','Parte IV') else ''
                add(f'<header class="part-opening{extra}"><div class="part-label">{label}</div><h2 class="part-title">{s[3:]}</h2></header>',True)
            elif s in ('## Exercícios','## Gabarito comentado'):
                role = 'q' if s=='## Exercícios' else 'r'
                title = 'Texto Prático — Exercícios' if role=='q' else s[3:]
                section(title)
                add(f'<header class="section-opening"><h1 class="section-title">{title}</h1></header>',True)
            elif s.startswith('## Refer'):
                role='refs'
                add(f'<h2 class="movement refs">{s[3:]}</h2>',True)
            elif s.startswith('### Investigação'):
                add(f'<h3 class="movement">{s[4:]}</h3>',True)
            elif role=='t' and s.startswith('#### '):
                add(f'<div class="item-title">{s[5:]}</div>',True)
            elif s.startswith('### '):
                tag,cl = ('div','item-title') if role in ('t','refs') else ('h2','movement')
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
                if n==4: add(cards())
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
                add('<p>'+inline(s)+'</p>',s.endswith((',',':')))
                if s.startswith('Compare com um **diagrama de Euler'): add(cards(True))
                if s.startswith('Para visualizar as inclusões'): add(levels())
                if s.startswith('Pense em desenhar o contorno'): add(triple())
                if s.startswith('Mantenha os contornos'): add(witnesses())
                if s.startswith('**a)** No retângulo, faça'): add(triple(True))
                if s.startswith('Cada linha fornece um ponto.'): add(levels(True))
    assert n==24
    output = []
    for ctx,blocks in sections:
        output.append(f'<section class="source-section" data-context="{ctx}">')
        start = 0
        for i,(node,join) in enumerate(blocks):
            nxt = blocks[i+1][0] if i+1<len(blocks) else ''
            if 'fornece os candidatos,' in nxt or nxt.startswith(('<p>Quantos índices existem', '<p>Determine quando existe solução',
                    '<p>Uma instrução é uma expressão', '<p>Faltar em todos significa','<p>Com um índice,','<p>Encontre todas as respostas.')):
                continue
            if ctx.endswith('Exercícios') and nxt.startswith(('<p><strong>b)</strong> <span class="math-inline" data-tex="[(',
                    '<p><strong>c)</strong> <span class="math-inline" data-tex="(A','<p>Se apenas <span', '<p>Qual relação foi provada?', '<p>Desenhe duas realizações')):
                continue
            if join or nxt.startswith(('<div class="math-','<div class="table-wrap"','<blockquote','<ul>','<figure')):
                continue
            if re.match(r'<p>[a-zé]',nxt) or nxt.startswith('<p><strong>a)</strong>') and ctx.endswith('Exercícios'):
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
    head = head.replace('Plano_Matematico_Base_V1.0.css',name+'.css').replace('Base HTML/CSS do Plano de Estudo Matemático para instanciação de apostilas.', 'Tópico 1.3 · Teoria, exercícios e gabarito comentado.').replace('Plano de Estudo Matemático — Base HTML/CSS V1.0','1.3 — Teoria dos Conjuntos · V5.0 · R1')
    head = head.replace('class="theme--math"','class="theme--math topico-1-3"').replace('[IDENTIDADE DA APOSTILA]','1.3   ·   Teoria dos Conjuntos   /   V5.0 · R1')
    head = head.replace('[TÓPICO / BLOCO / UNIDADE]','Tópico 1.3').replace('[TÍTULO DA APOSTILA]','Teoria dos Conjuntos').replace('APOSTILA DE ESTUDO — [ANO]','V5.0   ·   REVISÃO 1 · CANDIDATO À EDIÇÃO DEFINITIVA')
    head = head.replace('</div>\n            </div>', '</div>\n                <div class="macro">Programa de Formação Matemática Fundamental</div><div class="macro">Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático</div>\n            </div>',1)
    head = head.replace('PLANO DE ESTUDO MATEMÁTICO</div>', 'PLANO DE ESTUDO MATEMÁTICO V5.0</div>')
    head = head.replace('<div class="cover-rule"', '<div class="contents">Texto Teórico e Texto Prático com gabarito comentado</div>\n                <div class="cover-rule"')
    return head+'\n'.join(output)+'\n</div>\n</main>\n    '+template[template.index('<script>'):]

css = read(base,'*.css')+"""
/* Tópico 1.3 · V5.0 · extensões locais */
.topico-1-3 { --text-size: 10pt; }
.topico-1-3 .macro { margin-top:3mm; font-size:11pt; color:white }
.topico-1-3 .contents { margin-top:5mm; color:var(--secondary); font-size:12pt }
.topico-1-3 .part-opening:not(:first-child) { margin-top:6mm }
.topico-1-3 .part-title { font-size:16.5pt }
.topico-1-3 .wide .part-title { font-size:14.5pt }
.topico-1-3 .movement { font: bold 13pt/1.18 var(--font-heading); color:var(--primary);
    margin:5mm 0 2.3mm; padding-bottom:1.6mm; border-bottom:.4mm solid var(--support) }
.topico-1-3 .entry { display:flex; align-items:baseline; justify-content:space-between; gap:3mm; font-size:10.7pt; margin:3.3mm 0 1.1mm }
.topico-1-3 .entry.r { color:var(--accent) }
.topico-1-3 a { color:var(--secondary); text-underline-offset:.18em }
.topico-1-3 .entry a { white-space:nowrap; font:normal 8pt var(--font-heading) }
.topico-1-3 .page-content > :first-child { margin-top:0 }
.topico-1-3 math { font:normal 1em var(--font-math); text-transform:none; letter-spacing:normal }
.topico-1-3 .big { font-size:1.13em }
.topico-1-3 mtd { text-align:left; padding:.18em }
.topico-1-3 .math-line { margin:2mm auto 2.6mm; text-align:center; font-size:11pt }
.topico-1-3 .math-structural { font-weight:normal }
.topico-1-3 table { table-layout:auto; width:auto; min-width:49%; margin:auto; font-size:9pt }
.topico-1-3 :is(td,th) { padding:1.25mm 3mm; text-align:center; vertical-align:middle; text-transform:none; letter-spacing:normal }
.topico-1-3 th .math-inline { color:inherit; font-size:9.5pt }
.topico-1-3 tbody th { color:var(--primary); background:inherit; font:inherit }
.topico-1-3 :is(.comparison-table,.analysis-table) :is(th,td) { text-align:left }
.topico-1-3 .analysis-table th:first-child { min-width:20mm }
.topico-1-3 .matrix-table { min-width:56% }
.topico-1-3 .profiles-table :is(td,th), .topico-1-3 .wide-table :is(td,th) { padding-inline:1.9mm }
.topico-1-3 .worksheet-table { width:96% }
.topico-1-3 .worksheet-table td { height:10mm }
.topico-1-3 .worksheet-table :is(td,th) { padding-inline:1.5mm }
.topico-1-3 ul { font-size:.94em }
.topico-1-3 mtd:nth-child(odd) { text-align:right }
.topico-1-3 mtd:nth-child(3),.topico-1-3 mtd:nth-child(5) { padding-left:1.3em }
.topico-1-3 .objects { width:fit-content; border:var(--line-regular) solid var(--support); padding:0 2mm .8mm }
.topico-1-3 .objects mtd:nth-child(n) {
    padding:4mm 4mm 0; text-align:center;
    background:radial-gradient(circle at 50% 2.1mm,var(--primary) .65mm,transparent .72mm)
}
.topico-1-3 .item-title:not(.entry) { margin-bottom:1.1mm }
.topico-1-3 strong math { font-weight:bold }
.topico-1-3 blockquote { margin:2mm 6mm 3mm; padding-left:3mm; border-left:.5mm solid var(--border) }
.topico-1-3 .blank { font-size:1.25em; padding-inline:.45em }
.topico-1-3 .math-inline:has(.blank) { padding:1mm 3mm; line-height:2.25; border-bottom:1px dotted var(--support) }
.topico-1-3 .result math { border:1pt solid var(--primary); padding:1.5mm 3mm }
/* Diagramas desta unidade */
.topico-1-3 .visual { width:116mm; margin:3mm auto 4mm; color:var(--primary) }
.topico-1-3 :is(.filtros,.regiao) { width:108mm }
.topico-1-3 .testemunhas { width:155mm }
.topico-1-3 .visual svg { width:100%; height:auto }
.topico-1-3 figcaption { text-align:center; margin-top:1.6mm; font: bold 9pt/1.2 var(--font-heading) }
.topico-1-3 svg text { font: 16px var(--font-math); fill:var(--text); text-anchor:middle; dominant-baseline:central }
.topico-1-3 svg .name { font:italic bold 17px var(--font-math); fill:var(--primary) }
.topico-1-3 .universe { stroke:var(--support); fill:white; stroke-width:1.4 }
.topico-1-3 .ring { fill:none; stroke:var(--primary); stroke-width:1.9 }
.topico-1-3 .ring[data-set="B"], .topico-1-3 .ring[data-set="M"] { stroke:var(--secondary); stroke-dasharray:7 3 }
.topico-1-3 .ring[data-set="C"] { stroke:var(--accent); stroke-dasharray:10 3 2 3 }
.topico-1-3 .shade { stroke:var(--muted); stroke-width:1.1 }
.topico-1-3 .edge { stroke:var(--secondary); stroke-width:1.6 }
.topico-1-3 .gap { stroke:var(--paper); stroke-width:7 }
.topico-1-3 .node { fill:var(--soft); stroke:var(--support); stroke-width:1.2 }
.topico-1-3 svg .choice, .topico-1-3 svg .point { font-size:17px }
"""
if __name__=='__main__':
    for ext,data in [('html',compose()),('css',css)]:
        (root/f'{name}.{ext}').write_text(data,encoding='utf8',newline='\n')
