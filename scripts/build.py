import json,sys,subprocess
from pathlib import Path
from validate import validate
if len(sys.argv)!=3: raise SystemExit('python scripts/build.py config.json output.html')
validate(json.loads(Path(sys.argv[1]).read_text()))
subprocess.run(['node',str(Path(__file__).with_name('build.js')),sys.argv[1],sys.argv[2]],check=True)
