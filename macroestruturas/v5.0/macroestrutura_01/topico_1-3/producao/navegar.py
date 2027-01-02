"""Testes funcionais no leitor de PDF incorporado ao Chrome 159 em pt-BR."""
from playwright.sync_api import sync_playwright
import pymupdf as fitz
from compor import root, name

path=root/(name+'.pdf')
doc=fitz.open(path)
links={l['nameddest']:(p.number,l['from']) for p in doc for l in p.get_links() if l.get('nameddest')}
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',headless=True)
    g=browser.new_page(viewport={'width':1300,'height':950})
    g.goto(path.as_uri())
    for _ in range(60):
        frames=[f for f in g.frames if f.url.startswith('chrome-extension://')]
        if frames: break
        g.wait_for_timeout(100)
    f=frames[0]
    v=f.locator('pdf-viewer')
    f.locator('[title="Visualização do documento"]').click(timeout=8000)
    def rect(n):
        return v.evaluate('(e,n)=>e.viewport.getPageScreenRect(n)',n)
    def arrived(n,y):
        for _ in range(40):
            g.wait_for_timeout(75)
            r=rect(n)
            offset=r['y']+y*r['height']/doc[n].rect.height
            if abs(offset)<12:
                return
        raise AssertionError((n+1,offset,f.locator('#pageSelector').input_value()))
    toc=doc.get_toc(False)
    assert len(toc)==20
    for title in ['Texto Teórico','Parte IV — Conjuntos de conjuntos, cardinalidade e investigação',
                  'Texto Prático — Exercícios','Gabarito comentado']:
        # O controle de expansão pertence ao mesmo nó do título.
        f.locator('viewer-bookmark #title').filter(has_text=title).first.evaluate(
            "e=>e.getRootNode().querySelector('#expand').click()")
        g.wait_for_timeout(250)
    labels=f.locator('viewer-bookmark #title')
    titles=labels.all_text_contents()
    assert sorted(titles)==sorted(x[1] for x in toc),titles
    used=set()
    for level,title,page,target in toc:
        i=next(j for j,t in enumerate(titles) if t==title and j not in used)
        used.add(i)
        labels.nth(i).click(timeout=5000)
        arrived(page-1,target['to'].y)
        print(title,page)
    content=f.locator('#content').first.bounding_box()
    def click(key):
        n,area=links[key]
        r=rect(n)
        y=(area.y0+area.y1)/2*r['height']/doc[n].rect.height
        if not 0<r['y']+y<content['height']:
            v.evaluate('(e,n)=>e.viewport.goToPage(n)',n)
            g.wait_for_timeout(250)
            r=rect(n)
            if y+r['y']>content['height']-20:
                v.evaluate('e=>e.viewport.scrollBy({x:0,y:350})')
                g.wait_for_timeout(250)
                r=rect(n)
        x=(area.x0+area.x1)/2*r['width']/doc[n].rect.width
        g.mouse.click(content['x']+r['x']+x,content['y']+r['y']+y)
        back=key.translate(str.maketrans('qr','rq'))
        dest,box=links[back]
        arrived(dest,box.y0)
    for k in range(1,49):
        click('r-'+str(k))
        click('q-'+str(k))
        print(k,'ida e volta')
    browser.close()
