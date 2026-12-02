from pathlib import Path
import json
r=Path(__file__).resolve().parents[1]
order=['ai-diagnosis','ai-tongue-face','ai-lab-report','ai-rational-drug','ai-inventory']
d={'examples':[json.loads((r/'examples/aihys'/n/'illustration.json').read_text()) for n in order],'templates':[json.loads(p.read_text()) for p in sorted((r/'templates').glob('*.json'))]}
(r/'studio/catalog.js').write_text('window.SOFTUI_CATALOG='+json.dumps(d,ensure_ascii=False)+';')
