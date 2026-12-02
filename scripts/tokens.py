from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]/'design-system'
t=json.loads((p/'tokens.json').read_text())
css=':root{'+''.join('--'+k+':'+v+';' for k,v in t['colors'].items())+f"--radius:{t['radius']}px;--shadow:{t['shadow']};--font:{t['font']};--inset:{t['canvas']['inset']}px;--scene-radius:{t['canvas']['sceneRadius']}px;"+''.join('--theme-'+k+':'+v+';' for k,v in t['themes'].items())+'}\n'
(p/'tokens.css').write_text(css)
