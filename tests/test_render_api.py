"""Exercise the real loopback API without requiring browser HTTP navigation."""
import io,json,socket,subprocess,sys,time,urllib.error,urllib.request
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
with socket.socket() as s:
 s.bind(('127.0.0.1',0));port=s.getsockname()[1]
base=f'http://127.0.0.1:{port}'
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
server=subprocess.Popen([sys.executable,str(ROOT/'scripts/serve.py'),'--port',str(port)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def post(data,origin=None):
 headers={'Content-Type':'application/json'}
 if origin:headers['Origin']=origin
 return opener.open(urllib.request.Request(base+'/api/render',data=json.dumps(data).encode(),headers=headers),timeout=90)
try:
 for _ in range(100):
  try:
   with opener.open(base+'/studio/',timeout=1) as res:assert res.status==200
   break
  except OSError:time.sleep(.1)
 else:raise RuntimeError('Local server not ready')
 d=json.loads((ROOT/'examples/aihys/ai-rational-drug/illustration.json').read_text())
 for scale in (1,2,4):
  with post({'illustration':d,'scale':scale},base) as res:
   assert res.headers.get_content_type()=='image/png'
   with Image.open(io.BytesIO(res.read())) as im:assert im.size==(1200*scale,900*scale)
 for data,origin,code in [({'illustration':d,'scale':3},base,400),({'illustration':d,'scale':2},'https://example.invalid',403)]:
  try:
   with post(data,origin):raise AssertionError('Expected HTTP error')
  except urllib.error.HTTPError as e:assert e.code==code,e.code
 print('PASS: real HTTP render 1x/2x/4x, invalid scale, cross-origin rejection')
finally:
 server.terminate();server.wait(timeout=10)
