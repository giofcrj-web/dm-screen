# Builds dist/dm-screen.html from app/dm-screen.src.html.
# The page is published as a single file, so the translation list and the SRD monster list are
# embedded in it (the Claude phone app does not always load a page's separate files).
# Usage: python3 tools/build.py
import json, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(f'{R}/app/dm-screen.src.html', encoding='utf-8').read()
mons = json.load(open(f'{R}/app/srd-monsters.json', encoding='utf-8'))
blob = '<script>window.__MONSTERS=' + json.dumps(mons, separators=(',', ':')).replace('<', '\\u003c') + ';</script>'
i18n = open(f'{R}/app/i18n-pt.js', encoding='utf-8').read().replace('</', '<\\/')
out = src.replace('<!--I18N-->', '<script>' + i18n + '</script>', 1).replace('<!--ASSETS-->', blob, 1)
assert '<!--I18N-->' not in out and '<!--ASSETS-->' not in out
os.makedirs(f'{R}/dist', exist_ok=True)
open(f'{R}/dist/dm-screen.html', 'w', encoding='utf-8').write(out)
print('built dist/dm-screen.html,', round(len(out) / 1e3), 'KB,', len(mons), 'monsters')
