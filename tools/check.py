import subprocess,time,sys,os,re,glob
from playwright.sync_api import sync_playwright
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'))
srv=subprocess.Popen([sys.executable,'-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
bad=[]
for f in glob.glob('*.html'):
    for l in re.findall(r'(?:href|src|data-i)="([^"#:]+)"',open(f).read()):
        t=l.lstrip('/') or 'index.html'
        if not (os.path.exists(t) or os.path.exists(t+'.html')): bad.append((f,l))
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in ((390,844),(1280,900)):
        pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda x:errs.append(str(x)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
        for f in sorted(glob.glob('*.html')):
            pg.goto('http://localhost:8765/'+f);pg.wait_for_load_state('networkidle')
            over=pg.evaluate('document.documentElement.scrollWidth-innerWidth')
            if over>0: bad.append((f,w,'overflow',over))
            if f in('index.html','questions.html','types.html','horn-wraps.html'): pg.screenshot(path=f'/tmp/v/{w}-{f[:-5]}.png',full_page=True)
        pg.goto('http://localhost:8765/near-me.html');pg.fill('#z','85390');pg.click('#f button.btn:not(.ghost)')
        print(w,pg.inner_text('#msg'),pg.eval_on_selector_all('#places li','l=>l.map(x=>x.querySelector("h3").textContent+" "+x.querySelector(".dist").textContent)'))
        pg.fill('#z','00000');pg.click('#f button.btn:not(.ghost)');print(pg.inner_text('#msg'))
        pg.goto('http://localhost:8765/manufacturers.html');pg.select_option('#mo','lo');pg.check('#mp');print('dir',pg.inner_text('#mc'),pg.locator('#dir li:visible h3').first.inner_text());pg.select_option('#ms','AZ');print('AZ',pg.locator('#dir li:visible h3').all_inner_texts());pg.screenshot(path=f'/tmp/v/{w}-dir.png')
        pg.goto('http://localhost:8765/questions.html');pg.fill('#q','gullet');print('qa',pg.locator('#qa details:visible').count())
        if w==390:
            pg.goto('http://localhost:8765/index.html');pg.click('.menu');print('menu',pg.locator('nav a:visible').count())
        print('errors',errs)
    b.close()
srv.kill();print('problems',bad)
