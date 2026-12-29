"""python -B conferir.py [pdf] · edição regular 1.1"""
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
    s = re.sub(r'(?m)^(?:\|[-:|]+\|$|#+ |[ ]*\- |\d\. )','',s)
    return re.sub(r'\[(.*?)\]\(https://[^)]+\)',r'\1',s)

src = master(theory)+master(practice)
tex = [a or b for a,b in re.findall(r'\$\$(.*?)\$\$|\$([^$]+)\$',src,re.S)]
soup = BeautifulSoup(html,'html.parser')
dom = soup.select_one('#source-content')
assert [x['data-tex'] for x in dom.select('[data-tex]')]==tex
assert len(dom.select('math'))==len(tex)
assert len(dom.select('table'))==27 and len(dom.select('div[data-tex]'))==42
assert [x.text for x in dom.select('#q-38 + p + div tbody td')]==list('✓✓···✓✓·✓·✓·')
for role in 'qr':
    assert [x['id'] for x in dom.select('.'+role)]==[f'{role}-{i}' for i in range(1,51)]
assert [x.text for x in dom.select('.q span')]==[x.text for x in dom.select('.r span')]
assert [x['href'] for x in dom.select('.entry a')]==[f'#{k}-{i}' for k in 'rq' for i in range(1,51)]
assert [x['data-tex'] for x in dom.select('div[data-tex]')]==re.findall(r'\$\$(.*?)\$\$',src,re.S)
assert not re.search(r'[\\$]',dom.text)
tables = dom.select('table')
rows = [[[c.text for c in tr.select('th,td')] for tr in tb.select('tbody tr')] for tb in tables]
def vf(*values):
    return ['V' if x else 'F' for x in values]
for i,(p,q) in enumerate(product([1,0],repeat=2)):
    assert rows[1][i][1:]==vf(p,q,not p,p and q,p or q)
    assert rows[3][i]==vf(p,q,not(p and q),not p or not q,not(p or q),not p and not q)
    assert rows[4][i][1:]==vf(p,q,not p or q,not p or q)
    assert rows[12][i]==vf(p,q,not p or q)
    assert rows[21][i]==vf(p,q,not p or q,not q or p,p and not q,not p or not q)
for i,v in enumerate(product([1,0],repeat=3)):
    assert rows[20][i]==vf(*v,sum(v)>=2,sum(v)>=2,sum(v)==2)
# Questão 27. Procurar violações com r falso em cada subconjunto de dados.
groups=[]
for n in range(5):
    for g in combinations(range(1,5),n):
        if all(any(not [p or q,not p,not q,not p][i-1] for i in g) for p,q in product([1,0],repeat=2)):
            groups.append(g)
assert groups==[(1,2,3),(1,3,4),(1,2,3,4)]
marks={(i,j) for i,line in enumerate(rows[15]) for j,c in enumerate(line[1:]) if c=='✓'}
def valid(m):
    return (len({i for i,j in m})==3 and len({j for i,j in m})==4
            and any(all((i,j) in m for i in range(3)) for j in range(4)))
free=set(product(range(3),range(4)))-marks
assert [sum(valid(marks|set(c)) for c in combinations(free,k)) for k in range(3)]==[0,0,9]
assert [line[1] for line in rows[23]]==list('VFFF')
assert {v.count('VV') for v in product(['VV','VF','FV'],repeat=3) if 'VF' in v and 'FV' in v}=={0,1}
# As grades e as árvores são comparadas também em sua estrutura.
assert [len(s.select('table')) for s in dom.select('.source-section')]==[11,6,10]
assert [len(s.select('div[data-tex]')) for s in dom.select('.source-section')][:1]==[32]
assert len(dom.select('.modality'))==3 and len(dom.select('.part-title'))==4
assert [len(x.select('li')) for x in dom.select('.tree')]==[9,9]
for tree,md in zip(dom.select('.tree'),re.findall(r'(?m)^- \$\\(?:lor|neg)\$(?:\n +\- .*?)+(?=\n\n)',practice),strict=True):
    assert [(len(x.find_parents('ul'))-1,x.span['data-tex']) for x in tree.select('li')]==[(len(l.split('-')[0])//4,l.split('$')[1]) for l in md.splitlines()]
assert [x['href'] for x in dom.select('a[href^="https"]')]==re.findall(r'\]\((https://[^)]+)\)',theory+practice)
assert len(dom.select('strong'))==(theory+practice).count('**')//2-3
assert len(dom.select('em'))==(theory+practice).replace('**','').count('*')//2-1
assert len(dom.select('math mo'))>0
for tree,s in zip(dom.select('math'),tex,strict=True):
    assert s.count(r'\begin{aligned}')==s.count(r'\end{aligned}')==len(tree.select('mtable'))
    assert s.count('_')==len(tree.select('msub')) and s.count('^')==len(tree.select('msup'))
    assert s.count(r'\exists!')==tree.text.count('∃!')
    stack=[]
    for ch in tree.text:
        if ch in '([{': stack.append(ch)
        if ch in ')]}': assert stack.pop()=='([{'[')]}'.index(ch)],s
    assert not stack,s
    for cmd,sign in zip('to models equiv leftrightarrow forall exists land lor ne neg le ge in'.split(),'→⊨≡↔∀∃∧∨≠¬≤≥∈'):
        assert len(re.findall(r'\\'+cmd+r'(?![A-Za-z])',s))==tree.text.count(sign),s
assert [x.text for x in dom.select('#q-40 + p + div tbody td')]==list('✓✓·✓·✓✓✓·')
def flags(c):
    return vf(c>0,c<=1,c==1,c>=2,c!=1)
for line,k in zip(rows[22],[-1,0,1,4],strict=True):
    assert line[2:]==flags(sum(x*x==k for x in range(-2,3)))
def lab(grid):
    common=sum(all(col) for col in zip(*grid))
    return ''.join(vf(all(map(any,grid)),all(sum(r)==1 for r in grid),common>=1,common==1))
original=[c=='✓' for line in rows[16] for c in line[1:]]
cost={}
for g in product([0,1],repeat=9):
    key=lab([g[:3],g[3:6],g[6:]])
    cost[key]=min(cost.get(key,10),sum(a!=b for a,b in zip(g,original)))
assert 'VVVF' not in cost
for j,key in enumerate(['VFVF','VVFF','FFFF'],1):
    grid=[[x=='✓' for x in r[j].split()] for r in rows[25]]
    assert lab(grid)==key and sum(a!=b for a,b in zip(sum(grid,[]),original))==cost[key]
for i,line in enumerate(rows[26],1):
    assert line[1:]==['S' if abs(i-j)<=1 else 'N' for j in (2,3,4)]
for n in range(1,16):
    d=range(1,n+1)
    for s in range(1,2*n+2):
        assert all(s-x in d for x in d)==(s==n+1)
        assert all(s-x in d and s-x!=x for x in d)==(s==n+1 and n%2==0)
        assert any(all(x+y==s for x in d) for y in d)==(n==1 and s==2)
sufficient=[]
for size in range(5):
    for group in combinations(range(4),size):
        if all(any(not [p,not p,q,not q or p][i] for i in group) for p,q in product([0,1],repeat=2)):
            if not any(set(h)<=set(group) for h in sufficient):
                sufficient.append(group)
assert sufficient==[(0,1),(1,2,3)]
for x in dom.select('.entry a,.part-label'):
    x.decompose()
for x in dom.select('[data-tex]'):
    x.replace_with(x['data-tex'])
for tab,raw in zip(tables,re.findall(r'(?m)^\|.*(?:\n\|.*)+',theory+practice),strict=True):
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
let links=all('.entry a').map(x=>[page(x),page(document.querySelector(x.hash)),x.hash]);
let ends=all('.page-content').map((c,i)=>{
let r=rect(c), p=c.parentNode;
if(!c.children.length||p.querySelector('.page-number').textContent!=i+2||!p.querySelector('.header-context').textContent||rect(p.querySelector('footer')).top<r.bottom-1)bad.push(i+2);
for(let x of all('p,li,math,table,.entry,h1,h2,h3,th,td,.header-context',p)){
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
 if(prev.matches('.entry,.movement,.item-title,.modality,.part-opening'))bad.push(page(prev))
}
let samples=all('.entry,table,.modality,mtable').map(x=>[x.id||x.tagName,page(x)]);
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
    m=pg.evaluate(measure)
    print(m['count'],m['bad'][:12],m['same'])
    print('aberturas',[x[2] for x in m['heads']])
    print('Amostras',[(k,i) for k,i in m['samples'] if k in ('q-9','q-30','q-40','r-50','mtable','DIV')])
    assert not errors and m['same'] and len(m['links'])==100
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
    assert len(doc)==m['count']
    assert all(doc.extract_font(i)[3] for i in {x[0] for p in doc for x in p.get_fonts()})
    assert len(doc.resolve_names())==100
    assert '1✓✓··2·✓✓·3✓·✓·' in clean(doc[m['links'][37][0]-1].get_text())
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
    # Comparação ordenada do miolo com as quatro marcas automáticas da lista.
    import unicodedata
    def normalize(s):
        return re.sub(r'\s','',unicodedata.normalize('NFKC',s).lower())
    source=BeautifulSoup(html,'html.parser').select_one('#source-content')
    for i,li in enumerate(source.select('ol li'),1):
        li.insert(0,str(i)+'.')
    body=''.join('\n'.join(pg.get_text().splitlines()[2:-2]) for pg in list(doc)[1:])
    assert normalize(source.text)==normalize(body)
    print('Caracteres normalizados em ordem',len(normalize(body)))
    assert {x['uri'] for pg in doc for x in pg.get_links() if 'uri' in x}=={a['href'] for a in source.select('a[href^="https"]')}
    print('Conferência concluída.')
