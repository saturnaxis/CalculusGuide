from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'_extras/_static/interactives'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); failures=[]; count=0
 for name in ['function-transform','unit-circle','sinusoid','beats','vector-addition','complex-product','limit-approach']:
  for w in [360,480,620,768,1000]:
   for theme in ['light','dark']:
    page=b.new_page(viewport={'width':w,'height':1000},color_scheme=theme); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
    import re
    html=(root/(name+'.html')).read_text()
    html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (root/m[1]).read_text()+'</style>',html)
    scripts=re.findall(r'<script defer src="([^"]+)"></script>',html)
    html=re.sub(r'<script defer src="[^"]+"></script>','',html)
    page.set_content(html)
    for script in scripts: page.add_script_tag(content=(root/script).read_text())
    page.wait_for_timeout(40)
    info=page.evaluate('''()=>({width:document.documentElement.scrollWidth, viewport:innerWidth, controls:[...document.querySelectorAll('input,select,button')].map(e=>({id:e.id,h:e.getBoundingClientRect().height})), columns:getComputedStyle(document.querySelector('.compact-layout,.limit-layout')||document.body).gridTemplateColumns})''')
    try:
     assert info['width']<=w,info
     if w<=480: assert all(c['h']>=44 for c in info['controls']),info
     slider=page.locator('input[type=range]').first; old=slider.input_value(); slider.focus(); slider.press('ArrowRight'); assert slider.input_value()!=old
     page.locator('#reset').click(); assert slider.input_value()==old
     assert not errors,errors
     count+=1
    except Exception as e: failures.append((name,w,theme,str(e)))
    page.close()
 b.close(); print('passed',count,'failures',len(failures)); print(*failures,sep='\n'); assert not failures
