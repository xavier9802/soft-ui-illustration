"""Local-only Studio; rendering receives validated JSON, never arbitrary HTML."""
import argparse,json,subprocess,tempfile,sys,os
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from validate import validate,ROOT
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT),**kw)
 def do_POST(self):
  if self.path!='/api/render':return self.send_error(404)
  if self.headers.get('Origin') not in (None,f'http://127.0.0.1:{self.server.server_port}',f'http://localhost:{self.server.server_port}'):return self.send_error(403)
  if self.headers.get_content_type()!='application/json':return self.send_error(415)
  try:
   size=int(self.headers.get('Content-Length','0'))
   if not 0<size<=10*1024*1024:raise ValueError('Invalid request size')
   req=json.loads(self.rfile.read(size));d=validate(req['illustration']);scale=req.get('scale',2)
   if scale not in (1,2,4):raise ValueError('Invalid scale')
   with tempfile.TemporaryDirectory() as td:
    p=Path(td);cfg=p/'config.json';html=p/'out.html';png=p/'out.png';cfg.write_text(json.dumps(d,ensure_ascii=False));subprocess.run(['node',str(ROOT/'scripts/build.js'),str(cfg),str(html)],check=True,capture_output=True,timeout=20)
    run=subprocess.run([sys.executable,str(ROOT/'scripts/render.py'),str(html),str(png),'--scale',str(scale)],capture_output=True,text=True,timeout=90)
    if run.returncode:raise ValueError(run.stdout[-1500:] or run.stderr[-1500:])
    data=png.read_bytes();self.send_response(200);self.send_header('Content-Type','image/png');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
  except Exception as e:
   body=str(e).encode();self.send_response(400);self.send_header('Content-Type','text/plain; charset=utf-8');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8765);a=p.parse_args();print(f'Studio: http://127.0.0.1:{a.port}/studio/',flush=True);ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
