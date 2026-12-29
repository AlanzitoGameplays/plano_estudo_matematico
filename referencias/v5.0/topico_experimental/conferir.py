"""python -B conferir.py [pdf] · ensaio 1.1"""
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
    s = re.sub(r'(?m)^(?:\|[-:|]+\|$|#+ |\- |\d\. )','',s)
    return re.sub(r'\[(.*?)\]\(https://[^)]+\)',r'\1',s)

src = master(theory)+master(practice)
tex = [a or b for a,b in re.findall(r'\$\$(.*?)\$\$|\$([^$]+)\$',src,re.S)]
soup = BeautifulSoup(html,'html.parser')
dom = soup.select_one('#source-content')
assert [x['data-tex'] for x in dom.select('[data-tex]')]==tex
assert len(dom.select('math'))==len(tex)
assert len(dom.select('table'))==17 and len(dom.select('div[data-tex]'))==34
assert [x.text for x in dom.select('#q-34 + p + div tbody td')]==list('✓✓···✓✓·✓·✓·')
for role in 'qr':
    assert [x['id'] for x in dom.select('.'+role)]==[f'{role}-{i}' for i in range(1,45)]
assert [x.text for x in dom.select('.q span')]==[x.text for x in dom.select('.r span')]
assert [x['href'] for x in dom.select('.entry a')]==[f'#{k}-{i}' for k in 'rq' for i in range(1,45)]
assert [x['data-tex'] for x in dom.select('div[data-tex]')]==re.findall(r'\$\$(.*?)\$\$',src,re.S)
assert not re.search(r'[\\$]',dom.text)
tables = dom.select('table')
rows = [[[c.text for c in tr.select('th,td')] for tr in tb.select('tbody tr')] for tb in tables]
def vf(*values):
    return ['V' if x else 'F' for x in values]
for i,(p,q) in enumerate(product([1,0],repeat=2)):
    assert rows[0][i][1:]==vf(p,q,not p,p and q,p or q)
    assert rows[1][i]==vf(p,q,not(p and q),not p or not q,not(p or q),not p and not q)
    assert rows[2][i][1:]==vf(p,q,not p or q,not p or q)
    assert rows[8][i]==vf(p,q,not p or q)
    assert rows[14][i]==vf(p,q,not p or q,not q or p,p and not q,not p or not q)
for i,v in enumerate(product([1,0],repeat=3)):
    assert rows[13][i]==vf(*v,sum(v)>=2,sum(v)>=2,sum(v)==2)
# Questão 25. Procurar violações com r falso em cada subconjunto de dados.
groups=[]
for n in range(5):
    for g in combinations(range(1,5),n):
        if all(any(not [p or q,not p,not q,not p][i-1] for i in g) for p,q in product([1,0],repeat=2)):
            groups.append(g)
assert groups==[(1,2,3),(1,3,4),(1,2,3,4)]
marks={(i,j) for i,line in enumerate(rows[9]) for j,c in enumerate(line[1:]) if c=='✓'}
def valid(m):
    return (len({i for i,j in m})==3 and len({j for i,j in m})==4
            and any(all((i,j) in m for i in range(3)) for j in range(4)))
free=set(product(range(3),range(4)))-marks
assert [sum(valid(marks|set(c)) for c in combinations(free,k)) for k in range(3)]==[0,0,9]
assert [line[1] for line in rows[15]]==list('VFFF')
assert {v.count('VV') for v in product(['VV','VF','FV'],repeat=3) if 'VF' in v and 'FV' in v}=={0,1}
for x in dom.select('.entry a,.part-label'):
    x.decompose()
for x in dom.select('[data-tex]'):
    x.replace_with(x['data-tex'])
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
for(let x of all('p,li,math,table,.entry,h1,h2,th,td,.header-context',p)){
let box=rect(x), bound=x.closest('th,td')||c, z=rect(bound);
if(box.left<z.left-1||box.right>z.right+1||box.bottom>r.bottom+1||box.top<r.top-1&&!x.matches('.header-context')||x.scrollWidth>x.clientWidth+1&&x.clientWidth>0&&!x.matches('math'))
bad.push([i+2,x.tagName,x.textContent.slice(0,30),box.width,x.scrollWidth,x.clientWidth]);
}
return [Math.round((r.bottom-rect(c.lastElementChild).bottom)*25.4/96),c.firstElementChild.textContent.slice(0,21),c.lastElementChild.textContent.slice(0,21)]
});
let samples=['.part-opening + p','.part-opening + .item-title + p','table','#q-41 + p','#r-44 + p + p'].map(q=>{let x=document.querySelector(q);return [page(x),Math.round(rect(x).height)]});
return {bad,links,ends,samples,heads:all('h1,h2').map(x=>[+x.tagName[1],x.textContent,page(x)]),count:pages.length,
same:JSON.stringify(all('.page-content>*').map(x=>x.outerHTML))===before,
text:all('.page-content').map(x=>x.innerText),pend:page(all('div[data-tex]').find(x=>x.dataset.tex.includes('Bigr]')&&!x.dataset.tex.includes('Bigl[')))}
}"""
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome',headless=True)
    print(browser.version)
    pg = browser.new_page()
    errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.on('requestfailed',lambda r:errors.append(r.url))
    pg.emulate_media(media='print')
    for pt,split in [(9.55,False),(10,True),(10,False)]:
        content = compose(split).replace('<script>',f"""<style>.piloto{{--text-size:{pt}pt}}</style>
        <script>const before=JSON.stringify(Array.from(document.querySelectorAll('.source-section>*'),x=>x.outerHTML));</script><script>""")
        pg.goto((root/(name+'.html')).as_uri())
        pg.set_content(content)
        pg.evaluate('document.fonts.ready')
        m=pg.evaluate(measure)
        print(pt,split,m['count'],m['samples'],[x[0] for x in m['ends']],m['bad'][:12],m['same'])
        print('aberturas',[x[2] for x in m['heads']])
        assert not errors and m['same'] and len(m['links'])==88
    pg.wait_for_timeout(250)
    assert m==pg.evaluate(measure)
    for i,x in enumerate(m['ends'],2):
        print(i,*x)
    print('pendência',m['pend'])
    assert not m['bad']
    browser.close()

if 'pdf' in sys.argv:
    import pymupdf as fitz
    doc=fitz.open(root/(name+'.pdf'))
    print(len(doc),doc.metadata,doc.get_toc())
    print(sorted({f[3].split('+')[-1] for p in doc for f in p.get_fonts()}))
    assert len(doc)==m['count']
    assert all(doc.extract_font(i)[3] for i in {x[0] for p in doc for x in p.get_fonts()})
    assert len(doc.resolve_names())==88
    assert '1✓✓··2·✓✓·3✓·✓·' in clean(doc[m['links'][33][0]-1].get_text())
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
    print('Conferência concluída. Pendente o colchete da Parte IV.')
