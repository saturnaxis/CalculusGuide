"""Standalone browser checks for every interactive at representative frame widths."""
from pathlib import Path
import re
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1] / '_extras/_static/interactives'
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    count = 0
    for file in sorted(root.glob('*.html')):
        for width in (360, 620, 768, 1000):
            page = browser.new_page()
            page.set_viewport_size({'width': width, 'height': 1000})
            errors = []
            def on_error(error): errors.append(str(error))
            page.on('pageerror', on_error)
            html = file.read_text()
            html = re.sub(r'<link rel="stylesheet" href="([^"]+)">', lambda m: '<style>'+ (root/m[1]).read_text()+'</style>', html)
            scripts = re.findall(r'<script defer src="([^"]+)"></script>', html)
            html = re.sub(r'<script defer src="[^"]+"></script>', '', html)
            page.set_content(html)
            for script in scripts: page.add_script_tag(content=(root/script).read_text())
            info = page.evaluate('''() => ({overflow:document.documentElement.scrollWidth>innerWidth, plots:[...document.querySelectorAll('svg[role=img]')].map(e=>e.getBoundingClientRect().width), priority:!!document.querySelector('.plot-priority,.circle-layout,.graph-first'), cols:getComputedStyle(document.querySelector('.compact-layout,.graph-first')||document.body).gridTemplateColumns})''')
            assert not errors and not info['overflow'] and all(w>0 for w in info['plots']), (file.name,width,info,errors)
            if info['priority']: assert len(info['cols'].split()) == 1, (file.name,width,info)
            page.remove_listener('pageerror', on_error)
            page.close()
            count += 1
    browser.close()
    print(f'{count} standalone layout checks passed')
