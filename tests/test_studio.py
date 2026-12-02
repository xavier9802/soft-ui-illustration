import subprocess,sys,time,json,urllib.request,io,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,str(ROOT/'scripts/serve.py'),'--port','18765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 for _ in range(50):
  try:urllib.request.urlopen('http://127.0.0.1:18765/studio/',timeout=.5);break
  except Exception:time.sleep(.2)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto('http://127.0.0.1:18765/studio/');page.wait_for_selector('.tile');assert page.locator('.tile').count()==44
  page.screenshot(path=str(ROOT/'tests/studio-preview.png'))
  page.locator('#search').fill('状态');assert page.locator('.tile').count()>0;page.locator('#search').fill('');page.locator('[data-add="highlight"]').click();assert page.locator('.layeritem').count()==3
  page.locator('#propsjson').fill('{"text":"测试内容"}');page.locator('#apply').click();assert page.locator('#art').get_by_text('测试内容').count()==1
  page.locator('#delete').click();assert page.locator('.layeritem').count()==2
  page.locator('#theme').select_option('lavender');assert page.locator('#art .scene.lavender').count()==1
  page.locator('#save').click();page.reload();assert page.locator('#art .scene.lavender').count()==1
  page.locator('#template').select_option('examples:3');assert page.locator('#art').get_by_text('合规审查：暂未发现问题').count()==1
  with page.expect_download() as download:page.locator('#html').click()
  assert download.value.suggested_filename.endswith('.html')
  exported=Path(download.value.path()).read_text();assert '合规审查：暂未发现问题' in exported and '<style>' in exported
  # Independent exported HTML must not reuse the live Studio document or its ResizeObserver.
  exported_page=b.new_page(viewport={'width':1200,'height':900});exported_page.on('pageerror',lambda e:errors.append(str(e)))
  exported_page.set_content(exported);assert exported_page.locator('#art').get_by_text('合规审查：暂未发现问题').count()==1
  exported_page.close()
  with page.expect_download(timeout=120000) as download:page.locator('#png').click()
  assert Image.open(download.value.path()).size==(2400,1800)
  page.locator('#new').click();page.locator('[data-add="thumbnail"]').click()
  img=io.BytesIO();Image.new('RGB',(12,12),'#85abf7').save(img,format='PNG')
  page.locator('#imagefile').set_input_files({'name':'fixture.png','mimeType':'image/png','buffer':img.getvalue()})
  page.wait_for_function("document.querySelector('#art img')?.naturalWidth===12")
  page.locator('#save').click();page.reload();page.wait_for_function("document.querySelector('#art img')?.naturalWidth===12")
  with page.expect_download() as dl:page.locator('#json').click()
  config=Path(dl.value.path()).read_bytes();page.locator('#new').click()
  page.locator('#file').set_input_files({'name':'fixture.json','mimeType':'application/json','buffer':config})
  page.wait_for_function("document.querySelector('#art img')?.naturalWidth===12")
  assert not errors,errors
  b.close()
 print('PASS: 44 registry entries, search, add/edit/delete, theme, save/reload, example loading, HTML and PNG export')
finally:server.terminate();server.wait(timeout=5)
