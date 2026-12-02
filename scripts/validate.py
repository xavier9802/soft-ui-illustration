import json,sys,subprocess
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/'schemas/illustration.schema.json').read_text())
TYPES=set(json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(Object.keys(require('./components/registry.js').registry)))"],cwd=ROOT)))
def validate(d):
 Draft202012Validator(SCHEMA).validate(d)
 ids=set()
 def comp(c,depth=0):
  if depth>8: raise ValueError('Component nesting too deep')
  if c.get('type') not in TYPES: raise ValueError('Unknown component: '+str(c.get('type')))
  p=c.get('props',{})
  if not isinstance(p,dict): raise ValueError('props must be an object')
  for sub in p.get('children',[]): comp(sub,depth+1)
 for l in d['layers']:
  if l['id'] in ids: raise ValueError('Duplicate layer id: '+l['id'])
  ids.add(l['id']);comp(l)
  if l['x']+l['w']>1116 or l['y']+l['h']>816: raise ValueError('Layer outside scene: '+l['id'])
 return d
if __name__=='__main__':
 for f in sys.argv[1:]: validate(json.loads(Path(f).read_text()));print('PASS',f)
