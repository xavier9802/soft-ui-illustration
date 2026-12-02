from pathlib import Path
import sys,subprocess,concurrent.futures
ROOT=Path(__file__).resolve().parents[1]
paths=sorted((ROOT/'examples/aihys').glob('*/illustration.json'))
def render(p):
 html=p.parent/'illustration.html';png=p.parent/'illustration.png';qa=p.parent/'render-qa.json';subprocess.run([sys.executable,str(ROOT/'scripts/build.py'),str(p),str(html)],check=True);return subprocess.run([sys.executable,str(ROOT/'scripts/render.py'),str(html),str(png),'--report',str(qa)],capture_output=True,text=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  results=list(pool.map(render,paths))
 for p,result in zip(paths,results):print(p.parent.name,result.stdout,result.stderr)
 raise SystemExit(any(x.returncode for x in results))
