"""python -B conferir.py [pdf] · edição regular 1.2"""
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
assert len(dom.select('table'))==23 and len(dom.select('div[data-tex]'))==28
for role in 'qr':
    assert [x['id'] for x in dom.select('.'+role)]==[f'{role}-{i}' for i in range(1,44)]
assert [x.text for x in dom.select('.q span')]==[x.text for x in dom.select('.r span')]
assert [x['href'] for x in dom.select('.entry a')]==[f'#{k}-{i}' for k in 'rq' for i in range(1,44)]
assert [x['data-tex'] for x in dom.select('div[data-tex]')]==re.findall(r'\$\$(.*?)\$\$',src,re.S)
assert not re.search(r'[\\$]',dom.text)
tables = dom.select('table')
rows = [[[c.text for c in tr.select('th,td')] for tr in tb.select('tbody tr')] for tb in tables]
def vf(*values):
    return ['V' if x else 'F' for x in values]
for i,(p,q) in enumerate(product([1,0],repeat=2)):
    imp=not p or q
    assert rows[1][i]==vf(p,q,imp,imp and p,imp and q)
sections=dom.select('.source-section')
assert [len(s.select('table')) for s in sections]==[13,5,5]
assert [len(s.select('math')) for s in sections]==[493,214,347]
assert [len(s.select('div[data-tex]')) for s in sections]==[24,1,3]
assert len(dom.select('.part-title'))==4 and len(dom.select('.movement:not(.refs)'))==11
assert [li.text[:2] for li in dom.select('#q-8 + p + ul li')]==['A.','B.','C.','D.','E.']
assert dom.select_one('#q-9 + p + div').text.count('□')==2
assert len(dom.select('.argument-stack div'))==3
for s in sections[1:]:
    assert [len(list(h.find_previous_siblings(class_='entry'))) for h in s.select('h2:not(.refs)')]==[0,8,19,27,37]
assert [x['href'] for x in dom.select('a[href^="https"]')]==re.findall(r'\]\((https://[^)]+)\)',theory+practice)
assert len(dom.select('strong'))==(theory+practice).count('**')//2-2
assert len(dom.select('em'))==(theory+practice).replace('**','').count('*')//2-4
assert len(dom.select('math mo'))>0
for tree,s in zip(dom.select('math'),tex,strict=True):
    assert s.count(r'\begin{aligned}')==s.count(r'\end{aligned}')==len(tree.select('mtable'))
    assert s.count('_')==len(tree.select('msub')) and s.count('^')+s.count("'")==len(tree.select('msup'))
    assert [base.text for base in tree.select('msup > mrow:first-child')]==[x.replace('-','−') for x in re.findall(r'(\(n\+1\)|\[3\(x-2\)\+5\])\^2',s)]
    assert all(x.find(recursive=False).name in ('mi','mrow') for x in tree.select('msup,msub'))
    assert s.count(r'\exists!')==tree.text.count('∃!')
    assert s.count(r'\frac')==len(tree.select('mfrac'))
    stack=[]
    for ch in tree.text:
        if ch in '([{': stack.append(ch)
        if ch in ')]}': assert stack.pop()=='([{'[')]}'.index(ch)],s
    assert not stack,s
    for cmd,sign in zip('to models equiv leftrightarrow forall exists land lor ne neg le ge in Longleftrightarrow therefore square cdots cdot'.split(),'→⊨≡↔∀∃∧∨≠¬≤≥∈⟺∴□⋯⋅'):
        assert len(re.findall(r'\\'+cmd+r'(?![A-Za-z])',s))==tree.text.count(sign),s
# Validade e contramodelos de 2 e 5.
def failures(p,q):
    imp=not p or q
    return [imp and p and not q,imp and q and not p,imp and not q and p,imp and not p and q]
assert [r[-1] for r in rows[13]]==['VF','VV','FF','FF']
assert [[vf(p,q) for p,q in product([1,0],repeat=2) if failures(p,q)[i]] for i in range(4)]==[[],[['F','V']],[],[['F','V']]]
for p,q,r,s in product([1,0],repeat=4):
    rules=[p or q,not p or r,not q or s,not r]
    assert not all(rules) or s
    for i,(_,line) in enumerate(rows[18]):
        if line==''.join(vf(p,q,r,s)):
            assert not s and rules==[j!=i for j in range(4)]
assert [r[1:] for r in rows[19]]==[list('✓·'),list('·✓')]
assert [r[1:] for r in rows[20]]==[list('✓✓·'),list('·✓✓'),list('✓·✓')]
# Regressões finitas, complementares às provas.
def distances(start,neighbors):
    d={start:0}
    todo=[start]
    for x in todo:
        for y in neighbors(x):
            if y not in d:
                todo.append(y)
                d[y]=d[x]+1
    return d
for c,l in product(range(10),repeat=2):
    for split in (False,True):
        def moves(x):
            a,b=x
            if a>=2: yield a-2,b+1
            if b and split: yield a+2,b-1
        assert distances((c,l),moves)=={(c+2*(l-L),L):abs(L-l) for L in range(0 if split else l,l+c//2+1)}
from itertools import combinations_with_replacement
reports={(a+b,a+c,b+c):(a,b,c) for a,b,c in combinations_with_replacement(range(1,16),3)}
for u,v,w in combinations_with_replacement(range(1,16),3):
    n=u+v-w
    x=n//2
    assert reports.get((u,v,w))==((x,u-x,v-x) if n>0 and n%2==0 else None)
for k in range(1,7):
    pairs=[3<<i for i in range(3*k-1)]
    states=distances(0,lambda x:(x|j for j in pairs if not x&j))
    finals=[m for x,m in states.items() if all(x&j for j in pairs)]
    assert (min(finals),max(finals))==(k,3*k//2)
for n in range(1,11):
    for adjacent in (False,True):
        masks=[(1<<i)|(1<<j) for i,j in combinations(range(n),2) if not adjacent or i+1==j]
        d=distances(0,lambda x:(x^j for j in masks))
        for x in range(1<<n):
            cuts=sum((x%(1<<i)).bit_count()%2 for i in range(1,n))
            assert d.get(x)==(None if x.bit_count()%2 else cuts if adjacent else x.bit_count()//2)
for line,result in zip(rows[17][1:],rows[21],strict=True):
    diff=[i for i in range(1,7) if line[i]!=rows[17][0][i]]
    cuts=[sum(j<=i for j in diff) for i in range(1,6)]
    seq=lambda xs:', '.join(map(str,xs))
    assert result==[line[0][-1],seq(diff),seq(cuts),'impossível' if len(diff)%2 else seq(i for i,c in enumerate(cuts,1) if c%2)]
def reduce_words(x):
    return distances(x,lambda s:(s[:i]+s[i+2:] for i in range(len(s)-1) if s[i]!=s[i+1]))
for n in range(9):
    for w in product('AB',repeat=n):
        diff=w.count('A')-w.count('B')
        assert {s for s in reduce_words(''.join(w)) if len(set(s))<=1}=={'A'*diff+'B'*(-diff)}
assert 'BA' not in reduce_words('AABB')
for k in range(1,65):
    patterns=[''.join('S' if j<=i<j+k else 'N' for j in range(k)) for i in range(2*k)]
    assert len(set(patterns))==2*k
    if k==3: assert [r[1:] for r in rows[22]]==list(map(list,patterns))
for k in range(1,4):
    n=2*k+1
    spans=[set(range(i,j+1)) for i in range(n) for j in range(i,n)]
    assert all(len({tuple(i in s for s in g) for i in range(n)})<n for g in combinations_with_replacement(spans,k))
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
 if(prev.matches('.entry,.movement,.item-title,blockquote,.part-opening'))bad.push(page(prev))
}
let samples=all('.entry,table,blockquote,mtable').map(x=>[x.id||x.tagName,page(x)]);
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
    print('Amostras',[(k,i) for k,i in m['samples'] if k in ('q-9','q-24','q-41','r-43','mtable','DIV')])
    assert not errors and m['same'] and len(m['links'])==86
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
    assert len(doc.resolve_names())==86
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
    # Comparação ordenada do miolo com as três marcas automáticas da lista.
    import unicodedata
    def normalize(s):
        return re.sub(r'\s','',unicodedata.normalize('NFKC',s).lower())
    source=BeautifulSoup(html,'html.parser').select_one('#source-content')
    for i,li in enumerate(source.select('ol li'),1):
        li.insert(0,str(i)+'.')
    body=''.join('\n'.join(pg.get_text().splitlines()[2:-2]) for pg in list(doc)[1:])
    a,b=normalize(source.text),normalize(body)
    if a!=b:
        i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
        raise ValueError((i,a[i-40:i+70],b[i-40:i+70]))
    print('Caracteres normalizados em ordem',len(normalize(body)))
    assert {x['uri'] for pg in doc for x in pg.get_links() if 'uri' in x}=={a['href'] for a in source.select('a[href^="https"]')}
    print('Conferência concluída.')
