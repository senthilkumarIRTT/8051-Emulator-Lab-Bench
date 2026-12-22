"""Build index.html, a single self-contained file, from the files in src/."""
import os
here = os.path.dirname(os.path.abspath(__file__))
src = lambda name: open(os.path.join(here, 'src', name), encoding='utf-8').read()
js = '\n'.join(src(f) for f in ['cpu.js', 'asm.js', 'examples.js', 'examples2.js', 'mods.js', 'modui.js', 'app.js'])
js = js.replace('</script>', '<\\/script>')
page = src('head.html') + '\n' + src('body.html') + '\n<script>\n' + js + '\n</script>\n'
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(page)
print('Built index.html,', len(page), 'characters')
