"""python -B conferir.py [pdf] · edição regular 1.3"""
import sys, platform, re
from itertools import combinations, product
from playwright.sync_api import sync_playwright
from compor import root, name, theory, practice, compose, css
from bs4 import BeautifulSoup

html = (root/(name+'.html')).read_text(encoding='utf8')
assert html==compose() and css==(root/(name+'.css')).read_text(encoding='utf8')
def clean(s):
    return re.sub(r'[\s*|$]','',s)
def master(s):
    s = s[s.index('## '):]
    s = re.sub(r'(?m)^(?:> |\|[-:|]+\|$|#+ |[ ]*\- |\d\. )','',s)
    return re.sub(r'\[(.*?)\]\(https://[^)]+\)',r'\1',s)

src = master(theory)+master(practice)
tex = [a or b for a,b in re.findall(r'\$\$(.*?)\$\$|\$([^$]+)\$',src,re.S)]
soup = BeautifulSoup(html,'html.parser')
dom = soup.select_one('#source-content')
assert [x['data-tex'] for x in dom.select('[data-tex]')]==tex
assert len(dom.select('math'))==len(tex)
assert len(dom.select('table'))==24 and len(dom.select('div[data-tex]'))==90
for role in 'qr':
    assert [x['id'] for x in dom.select('.'+role)]==[f'{role}-{i}' for i in range(1,49)]
assert [x.text for x in dom.select('.q span')]==[x.text for x in dom.select('.r span')]
assert [x['href'] for x in dom.select('.entry a')]==[f'#{k}-{i}' for k in 'rq' for i in range(1,49)]
assert [x['data-tex'] for x in dom.select('div[data-tex]')]==re.findall(r'\$\$(.*?)\$\$',src,re.S)
assert not re.search(r'[\\$]',dom.text)
tables = dom.select('table')
rows = [[[c.text for c in tr.select('th,td')] for tr in tb.select('tbody tr')] for tb in tables]
def vf(*values):
    return ['V' if x else 'F' for x in values]
sections=dom.select('.source-section')
for selector,expected in [('p',[211,129,129]),('table',[15,2,7]),('th,td',[329,36,180]),('li',[11,0,14]),
                          ('math',[762,308,612]),('div[data-tex]',[66,12,12]),('figure',[4,0,3])]:
    assert [len(s.select(selector)) for s in sections]==expected,selector
assert len(dom.select('.part-title'))==4 and len(dom.select('.movement:not(.refs)'))==11
for s in sections[1:]:
    assert [len(list(h.find_previous_siblings(class_='entry'))) for h in s.select('h2:not(.refs)')]==[0,7,16,30,41]
assert [x['href'] for x in dom.select('a[href^="https"]')]==re.findall(r'\]\((https://[^)]+)\)',theory+practice)
assert len(dom.select('strong'))==src.count('**')//2
assert len(dom.select('em'))==src.replace('**','').count('*')//2
assert len(dom.select('blockquote .blank'))==4
assert rows[16]==[list('VVVF????'), list('VVF?????')]
def parts(section):
    num=None
    result=[]
    for node in section.find_all(recursive=False):
        if node.get('id','').startswith(('q-','r-')): num=int(node['id'][2:])
        if re.match(r'^[a-z]\)',node.text): result.append((num,node.text[:2]))
    return result
assert parts(sections[1])==parts(sections[2]) and len(parts(sections[1]))==41
# Ordem de blocos independente do agrupamento físico.
def kind(block):
    for prefix,tag in [('#### ','div'),('### ','title'),('## ','section'),('$$','math'),('|','table'),('- ','ul'),('> ','blockquote')]:
        if block.startswith(prefix): return tag
    return 'p'
def tag(node):
    if node.name=='header' or 'refs' in node.get('class',[]): return 'section'
    if node.name in ('h2','h3'):return 'title'
    if node.has_attr('data-tex'):return 'math'
    if node.find('table'):return 'table'
    if node.name=='div' and 'item-title' in node.get('class',[]) and 'entry' not in node.get('class',[]):
        return 'title'
    return node.name
blocks=[block.strip() for s in (theory,practice) for block in re.split(r'\n\s*\n',s[s.index('## '):].strip())]
nodes=[n for s in sections for n in s.find_all(recursive=False) if n.name!='figure']
for block,node in zip(blocks,nodes,strict=True):
    if block.startswith('#### ') and not block[5].isdigit():
        assert node.name=='div' and node.text==block[5:]
    else: assert kind(block)==tag(node),(block[:50],tag(node))
    if block.startswith('#'):
        assert node.text.replace('Texto Prático — Exercícios','Exercícios').removeprefix('Texto Teórico').startswith(block.lstrip('# ')),block

# Segunda leitura dos símbolos, independente da construção da árvore.
from compor import symbols
def flatten(s):
    s=re.sub(r'\\(?:begin|end)\{aligned\}|\\\\|\\(?:qquad|quad|bigl|bigr|left(?![a-z])|right|boxed|text|,| )',' ',s)
    s=re.sub(r'\\mathcal\s*([FP])',lambda m:{'P':'𝒫','F':'ℱ'}[m[1]],s)
    s=s.replace(r'\{','⦃').replace(r'\}','⦄')
    s=re.sub(r'\\(lvert|rvert|[A-Za-z]+)',lambda m:'|' if m[1] in ('lvert','rvert') else '□' if m[1]=='square' else symbols[m[1]],s)
    return re.sub(r'[\s{}^_&]','',s).replace('⦃','{').replace('⦄','}').replace('-','−')
for wrapper,s in zip(dom.select('[data-tex]'),tex,strict=True):
    tree=wrapper.math
    assert re.sub(r'\s','',wrapper.text)==flatten(s),s
    if 'objects' in wrapper['class']:
        assert [c.text for c in tree.select('mtd')]==['∅,','{∅},','{a},','{a,∅}.']
    else:
        assert s.count(r'\begin{aligned}')==s.count(r'\end{aligned}')==len(tree.select('mtable'))
    assert s.count('_')==len(tree.select('msub,msubsup')) and s.count('^')==len(tree.select('msup,msubsup'))
    for obj in tree.select('msub,msup,msubsup'):
        base,*args=obj.find_all(recursive=False)
        assert base.name in ('mi','mn') or (base.name=='mrow' and base.text[0] in '([' and base.text[-1] in ')]') or base.text in '⋃⋂',s
        if obj.name=='msubsup':
            assert [a.text for a in args]==(['i=1','n'] if base.text in '⋃⋂' else ['1' if '_1' in s else 'i','c']),s
        if obj.name=='msup':
            assert len(args)==1 and args[0].text in ('c','n','0','2','3','4','5','7','m','r','n−1','n−3','|A|','|B|','|S|','|S∖D|'),s
    if tree.mtable and 'objects' not in wrapper['class']:
        assert [len(tr.select('mtd')) for tr in tree.select('mtr')]==[line.count('&')+1 for line in s.split(r'\\')]
assert [m.get_text() for m in dom.select('msup > mrow:first-child')].count('[(A∪B)c∪(Ac∩B)]')==1

# Figuras de Venn e Euler. Calcular a posição a partir das coordenadas.
from math import hypot
def profile(group,item):
    x,y=float(item['x']),float(item['y'])
    result=[]
    for circle in group.select('circle'):
        d=hypot(x-float(circle['cx']),y-float(circle['cy']))-float(circle['r'])
        assert abs(d)>10,(item,d)
        result.extend(vf(d<0))
    return ''.join(result)
for key in ('venn','euler','filtros','regiao'):
    fig=dom.find(id=key)
    data=fig.select('[data-profile]')
    assert all(profile(fig,item)==item['data-profile'] for item in data)
    if key in ('venn','euler'):
        assert sorted(int(item.text) for item in data)==list(range(1,13))
        for item in data:
            k=int(item.text)
            assert list(profile(fig,item))==vf(k%2==0,k>5 if key=='venn' else k%4==0)
    if key=='filtros':
        assert [(v['data-profile'],v.text.replace(' ','')) for v in data]==[(r[0],r[-1]) for r in rows[10]]
    if key=='regiao':
        assert {i.text:profile(fig,i) for i in data}=={'p':'VVF','q':'FVV','r':'FFF','vazia':'VVV'}
        seen=set()
        for line in fig.select('.shade'):
            for x in range(int(float(line['x1']))+1,int(float(line['x2']))):
                y=float(line['y1'])
                seen.add(''.join(vf(*(hypot(x-float(c['cx']),y-float(c['cy']))<float(c['r']) for c in fig.select('circle')))))
        assert seen=={'VFF','VFV','FFV'}
for g,r in zip(dom.select('#testemunhas g'),['FFF','FVF'],strict=True):
    assert [profile(g,z) for z in g.select('.point')]==['VVV','VFF',r] # ordem B,C,A
for key in ('partes','andares'):
    fig=dom.find(id=key)
    vertices={m['data-choice']:(m['x'],m['y']) for m in fig.select('.choice')}
    assert list(vertices)==['','a','b','c','ab','ac','bc','abc']
    assert len(fig.select('.edge'))==12
    edges=set()
    for line in fig.select('.edge'):
        a,b=line['data-pair'].split(':')
        assert vertices[a]==(line['x1'],line['y1']) and vertices[b]==(line['x2'],line['y2'])
        assert int(vertices[a][1])>int(vertices[b][1])
        edges.add((a,b))
    assert edges=={(a,b) for a in vertices for b in vertices if set(a)<set(b) and len(b)==len(a)+1}

# Perfis, realizações e testes finitos.
for line,(a,b) in zip(rows[3],product([1,0],repeat=2),strict=True):
    assert line==vf(a,b,a or b,a and b,a and not b,b and not a,not a,a!=b)
for line,(a,b,c) in zip(rows[19],product([1,0],repeat=3),strict=True):
    assert line==vf(a,b,c,b!=c,a and b!=c,a and b,a and c,(a and b)!=(a and c))
for i,k in enumerate([2,3,4],1):
    groups=[[int(v) for v in re.findall(r'\d+',r[i])] for r in rows[12]]
    assert sorted(sum(groups,[]))==list(range(1,15))
    assert list(map(len,groups))==list(map(int,rows[11][i-1][1:]))==[k-1,k-2,k-2,6-k,5-k,4-k,k,4-k]
    A,B,C=[{v for group,r in zip(groups,rows[12]) if r[0][j]=='V' for v in group} for j in range(3)]
    for r,x in zip(rows[13],[A,B,C,A&B,A&C,B&C],strict=True):
        left,right=r[i].split('=')
        assert sum(map(int,left.split('+')))==int(right)==len(x)
    assert [len(A&B&C),len(A|B|C),14-len(A|B|C)]==list(map(int,rows[14][i-1]))
from itertools import combinations_with_replacement
for n in range(1,13):
    for k in range(1,n+1):
        assert {sum(g) for g in combinations(range(1,n+1),k)}==set(range(k*(k+1)//2,k*(2*n-k+1)//2+1))
for A,B,C in product(range(16),repeat=3):
    assert A&~(B&~C)==(A&~B)|(A&C)
    assert (A|B|C in (A,B,C))==all(any(X&Y==X for Y in (A,B,C)) for X in range(16) if X&(A|B|C)==X)
assert sum(len({(v in 'abcd',v in 'cde',v in 'abe',v in d) for v in 'abcdefg'})==7
           for k in range(8) for d in combinations('abcdefg',k))==16
for n in range(1,5):
    best=0
    for family in range(1,1<<(2**n-1)):
        sets=[x for x in range(1,2**n) if family>>(x-1)&1]
        if all(x&y for x,y in combinations(sets,2)):best=max(best,len(sets))
    assert best==2**(n-1)
for x in dom.select('.entry a,.part-label,figure'):
    x.decompose()
for x in dom.select('[data-tex]'):
    x.replace_with(x['data-tex'])
for tab,raw in zip(tables,re.findall(r'(?m)^\| .*(?:\n\|.*)+',theory+practice),strict=True):
    lines=raw.splitlines()
    assert [[clean(c.text) for c in r.select('td,th')] for r in tab.select('tr')]==[[clean(c) for c in l[1:-1].split('|')] for l in lines[:1]+lines[2:]]
a,b = clean(src),clean(dom.text.replace('Texto Prático — Exercícios','Exercícios'))
if a!=b:
    i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
    raise ValueError((i,a[i-35:i+65],b[i-35:i+65]))
print(platform.platform(),len(tex),'expressões',len(a),'caracteres')
measure = """() => {
let all=(q,e=document)=>Array.from(e.querySelectorAll(q)), pages=all('.page'), bad=[];
let rect=x=>x.getBoundingClientRect(), page=x=>pages.indexOf(x.closest('.page'))+1;
let ids=all('[id]').map(x=>x.id);
if(ids.length!=new Set(ids).size||all('.page--overflow-warning,#source-content').length||!document.querySelector('link').sheet) bad.push('estrutura');
for(let svg of all('svg')){
 let box=rect(svg), labels=all('text',svg);
 for(let id of svg.getAttribute('aria-labelledby').split(' '))if(!document.getElementById(id))bad.push(id);
 for(let [i,x] of labels.entries()){
  let b=rect(x);
  if(b.left<box.left||b.top<box.top||b.bottom>box.bottom||b.right>box.right)bad.push([page(x),x.textContent,'SVG']);
  for(let y of labels.slice(i+1)){
   let a=rect(y);
   if(b.left<a.right&&a.left<b.right&&b.top<a.bottom&&a.top<b.bottom)bad.push([page(x),x.textContent,y.textContent]);
  }
 }
}
let links=all('.entry a').map(x=>[page(x),page(document.querySelector(x.hash)),x.hash]);
let ends=all('.page-content').map((c,i)=>{
let r=rect(c), p=c.parentNode;
if(!c.children.length||p.querySelector('.page-number').textContent!=i+2||!p.querySelector('.header-context').textContent||rect(p.querySelector('footer')).top<r.bottom-1)bad.push(i+2);
for(let x of all('p,li,math,table,figure,svg,svg text,blockquote,.entry,h1,h2,h3,th,td,.header-context',p)){
let box=rect(x), bound=x.closest('th,td')||c, z=rect(bound);
if(box.left<z.left-1||box.right>z.right+1||box.bottom>r.bottom+1||box.top<r.top-1&&!x.matches('.header-context')||x.scrollWidth>x.clientWidth+1&&x.clientWidth>0&&!x.matches('math'))
bad.push([i+2,x.tagName,x.textContent.slice(0,30),box.width,x.scrollWidth,x.clientWidth]);
}
return [Math.round((r.bottom-rect(c.lastElementChild).bottom)*25.4/96),c.firstElementChild.textContent.slice(0,21),c.lastElementChild.textContent.slice(0,21)]
});
for(let c of all('.page-content')){
 let prev=null;
 for(let x of c.children){
   if(prev&&rect(prev).bottom>rect(x).top+1)bad.push([page(x),'sobreposição',x.textContent.slice(0,25)]);
   prev=x;
 }
 if(prev.matches('.entry,.movement,.item-title,blockquote,.part-opening'))bad.push(page(prev))
}
let samples=all('.entry,table,blockquote,mtable,figure').map(x=>[x.id||x.tagName,page(x)]);
return {bad,links,ends,samples,heads:all('h1,h2,h3').map(x=>[+x.tagName[1],x.textContent,page(x)]),count:pages.length,
same:JSON.stringify(all('.page-content>*').map(x=>x.outerHTML))===before,
text:all('.page-content').map(x=>x.innerText)}
}"""
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome',headless=True)
    print(browser.version)
    pg = browser.new_page()
    errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.on('requestfailed',lambda r:errors.append(r.url))
    pg.emulate_media(media='print')
    content=html.replace('<script>',"""<script>const before=JSON.stringify(Array.from(document.querySelectorAll('.source-section>*'),x=>x.outerHTML));</script><script>""")
    pg.goto((root/(name+'.html')).as_uri())
    pg.set_content(content)
    pg.evaluate('document.fonts.ready')
    assert pg.evaluate('''()=>['Georgia','Arial','Cambria Math'].every(f=>document.fonts.check('10pt "'+f+'"'))''')
    assert pg.evaluate('''()=>['primary','secondary','accent','support','soft','border','text','muted','paper'].map(k=>getComputedStyle(document.body).getPropertyValue('--'+k).trim())''')=='#252B5E #3657A7 #6558A6 #7396C8 #EEF2F8 #C5CEDD #252A33 #6F7583 #FBFCFE'.split()
    m=pg.evaluate(measure)
    print(m['count'],m['bad'][:12],m['same'])
    print('aberturas',[x[2] for x in m['heads']])
    print('Amostras',[(k,i) for k,i in m['samples'] if k in ('q-10','q-14','q-19','q-20','q-33','q-39','q-42','q-48','r-42','r-48','mtable','venn','euler','partes','andares','regiao','filtros','testemunhas')])
    assert not errors and m['same'] and len(m['links'])==96
    pg.wait_for_timeout(250)
    assert m==pg.evaluate(measure)
    for i,x in enumerate(m['ends'],2):
        print(i,*x)

    assert not m['bad']
    browser.close()

if 'pdf' in sys.argv:
    import pymupdf as fitz
    doc=fitz.open(root/(name+'.pdf'))
    print(len(doc),doc.metadata,doc.get_toc())
    print(sorted({f[3].split('+')[-1] for p in doc for f in p.get_fonts()}))
    assert len(doc)==m['count'] and len(doc.get_toc())==20
    assert doc.metadata['title']==soup.title.text
    for p in list(doc)[1:]:
        context='TEXTO TEÓRICO' if p.number+1<m['heads'][7][2] else 'TEXTO PRÁTICO — EXERCÍCIOS' if p.number+1<m['heads'][13][2] else 'GABARITO COMENTADO'
        lines=p.get_text().splitlines()
        assert lines[:2]==['PLANO DE ESTUDO — MATEMÁTICA',context] and lines[-2].startswith('1.3 · TEORIA DOS CONJUNTOS')

    assert all(doc.extract_font(i)[3] for i in {x[0] for p in doc for x in p.get_fonts()})
    assert len(doc.resolve_names())==96
    links=[]
    for i,p in enumerate(doc,1):
        assert abs(p.rect.width-595)<2 and abs(p.rect.height-842)<2
        t=p.get_text()
        assert t.strip() and '\ufffd' not in t
        if i>1:
            assert t.strip().endswith(str(i)) and 'PLANO DE ESTUDO' in t
            words=lambda x:re.findall(r'[a-zA-ZÀ-ÿ]{4,}',x.lower())
            missing=set(words(m['text'][i-2]))-set(words(t))
            assert not missing,(i,missing)
        for x in p.get_links():
            if x['kind']!=fitz.LINK_URI:
                links.append((i,x.get('page',-2)+1,x.get('to'),x.get('nameddest')))
    print('links',len(links),links[:3])
    assert [(a,b) for a,b,*_ in links]==[(a,b) for a,b,c in m['links']]
    assert all(x[3]==y[2][1:] for x,y in zip(links,m['links']))
    assert doc.get_toc()==m['heads']
    # SVG imprime somente rótulos visíveis e legendas.
    import unicodedata
    def normalize(s):
        return re.sub(r'\s','',unicodedata.normalize('NFKC',s).lower())
    source=BeautifulSoup(html,'html.parser').select_one('#source-content')
    for x in source.select('svg title,svg desc'): x.decompose()
    body=''.join('\n'.join(pg.get_text().splitlines()[2:-2]) for pg in list(doc)[1:])
    a,b=normalize(source.text),normalize(body)
    if a!=b:
        i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
        raise ValueError((i,a[i-40:i+70],b[i-40:i+70]))
    print('Caracteres normalizados em ordem',len(normalize(body)))
    assert {x['uri'] for pg in doc for x in pg.get_links() if 'uri' in x}=={a['href'] for a in source.select('a[href^="https"]')}
    print('Conferência concluída.')
