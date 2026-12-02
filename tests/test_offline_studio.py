from pathlib import Path
import shutil,io
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'studio/index.html').read_text()
for p in ['design-system/tokens.css','components/components.css','studio/studio.css']:
 href=p if p.startswith('studio/') else '../'+p
 if p.startswith('studio/'):href='studio.css'
 html=html.replace(f'<link rel="stylesheet" href="{href}">','<style>'+(ROOT/p).read_text()+'</style>')
for href,p in [('../components/registry.js','components/registry.js'),('catalog.js','studio/catalog.js'),('studio.js','studio/studio.js'),('rc3.js','studio/rc3.js')]:
 html=html.replace(f'<script src="{href}"></script>','<script>'+(ROOT/p).read_text()+'</script>')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(html,wait_until='load');page.wait_for_selector('.tile');assert page.locator('.tile').count()==44
 page.screenshot(path=str(ROOT/'tests/studio-preview.png'))
 page.locator('#search').fill('状态');assert 0<page.locator('.tile').count()<44;page.locator('#search').fill('');page.locator('[data-add="highlight"]').click();assert page.locator('.layeritem').count()==3
 page.locator('#visual-props [data-visual-key="text"]').fill('可视化编辑')
 page.locator('#visual-props [data-visual-key="text"]').press('Tab')
 assert page.locator('#art').get_by_text('可视化编辑').count()==1
 page.locator('#undo').click();assert page.locator('#art').get_by_text('重点内容').count()==1
 page.locator('#redo').click();assert page.locator('#art').get_by_text('可视化编辑').count()==1
 # Drag and resize a real layer on the scaled canvas.
 layer=page.locator('#art .layer.selected-outline');before=layer.evaluate('(e)=>({x:parseFloat(e.style.left),w:parseFloat(e.style.width)})');r=layer.bounding_box()
 page.mouse.move(r['x']+20,r['y']+20);page.mouse.down();page.mouse.move(r['x']+55,r['y']+20,steps=4);page.mouse.up()
 assert layer.evaluate('(e)=>parseFloat(e.style.left)')>before['x']
 h=layer.locator('.resize-handle').bounding_box();page.mouse.move(h['x']+h['width']/2,h['y']+h['height']/2);page.mouse.down();page.mouse.move(h['x']+h['width']/2+25,h['y']+h['height']/2+15,steps=4);page.mouse.up()
 assert layer.evaluate('(e)=>parseFloat(e.style.width)')>before['w']
 page.locator('#propsjson').fill('{"text":"测试内容"}');page.locator('#apply').click();assert page.locator('#art').get_by_text('测试内容').count()==1
 page.locator('#delete').click();assert page.locator('.layeritem').count()==2
 page.locator('#theme').select_option('lavender');assert page.locator('#art .scene.lavender').count()==1
 page.locator('#template').select_option('examples:3');assert page.locator('#art').get_by_text('合规审查：暂未发现问题').count()==1
 # Verify actual DOM export and a real download without a server.
 with page.expect_download() as dl:page.locator('#json').click()
 assert dl.value.suggested_filename.endswith('.json')
 page.locator('#new').click();page.locator('[data-add="card"]').click()
 page.locator('[data-child-type]').select_option('heading');page.locator('[data-add-child]').click()
 page.locator('[data-array="children"][data-index="1"][data-order="-1"]').click()
 assert page.evaluate('JSON.parse(document.querySelector("#propsjson").value).children[0].type')=='heading'
 page.locator('#undo').click();assert page.evaluate('JSON.parse(document.querySelector("#propsjson").value).children[0].type')=='text'
 page.locator('#redo').click();assert page.evaluate('JSON.parse(document.querySelector("#propsjson").value).children[0].type')=='heading'
 page.locator('#new').click();page.locator('[data-add="thumbnail"]').click()
 img=io.BytesIO();Image.new('RGB',(12,12),'#85abf7').save(img,format='PNG')
 page.locator('#imagefile').set_input_files({'name':'fixture.png','mimeType':'image/png','buffer':img.getvalue()})
 page.wait_for_function("document.querySelector('#art img')?.naturalWidth===12")
 page.locator('#undo').click();assert page.locator('#art img').count()==0
 page.locator('#redo').click();page.wait_for_function("document.querySelector('#art img')?.naturalWidth===12")
 with page.expect_download() as dl:page.locator('#json').click()
 config=Path(dl.value.path()).read_bytes();page.locator('#new').click()
 page.locator('#file').set_input_files({'name':'fixture.json','mimeType':'application/json','buffer':config})
 page.wait_for_function("document.querySelector('#art img')?.naturalWidth===12")
 assert not errors,errors
 b.close()
print('PASS: offline Studio registry, search, add/edit/delete, theme, example load, JSON download')
