#!/usr/bin/env python3
"""Offline Chromium render of a static HTML canvas, with basic QA checks."""
import argparse,json,shutil,struct
from pathlib import Path
from playwright.sync_api import sync_playwright

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('html',type=Path);p.add_argument('png',type=Path);p.add_argument('--width',type=int,default=1200);p.add_argument('--height',type=int,default=900);p.add_argument('--scale',type=int,choices=[1,2,3,4],default=2);p.add_argument('--selector',default='.art');p.add_argument('--browser');p.add_argument('--report',type=Path);a=p.parse_args()
    if min(a.width,a.height)<=0: p.error('positive dimensions required')
    a.png.parent.mkdir(parents=True,exist_ok=True); issues=[];warnings=[];font={}
    with sync_playwright() as pw:
        exe=a.browser or shutil.which('chromium') or shutil.which('chromium-browser')
        browser=pw.chromium.launch(**({'executable_path':exe} if exe else {}),args=['--disable-dev-shm-usage','--no-sandbox']);ctx=browser.new_context(viewport={'width':a.width,'height':a.height},device_scale_factor=a.scale,offline=True);page=ctx.new_page();page.on('pageerror',lambda e:issues.append(str(e)));page.on('requestfailed',lambda r:issues.append(f'Resource failed: {r.url}'));page.set_content(a.html.read_text(encoding='utf-8'),wait_until='load');page.evaluate('document.fonts.ready');loc=page.locator(a.selector);box=loc.bounding_box()
        if not box or abs(box['width']-a.width)>0.5 or abs(box['height']-a.height)>0.5: issues.append(f'Canvas bounding box mismatch: {box}')
        issues+=page.locator('[data-qa]').evaluate_all('els=>els.filter(e=>e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2).map(e=>"Overflow: "+e.className+" "+e.textContent.slice(0,60))')
        geometry=page.evaluate("""()=>{const scene=document.querySelector('.art .scene');if(!scene)return {issues:[],warnings:[]};const s=scene.getBoundingClientRect(),nodes=[...scene.querySelectorAll(':scope > .layer')].map(e=>({id:e.dataset.id,type:e.dataset.type,r:e.getBoundingClientRect()})),issues=[],warnings=[];for(const a of nodes){if(a.r.left<s.left-1||a.r.top<s.top-1||a.r.right>s.right+1||a.r.bottom>s.bottom+1)issues.push('Layer outside scene: '+a.id)}for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){const a=nodes[i],b=nodes[j],w=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left),h=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);if(w>1&&h>1)warnings.push({type:'layer-overlap',layers:[a.id,b.id],area:Math.round(w*h),manual_review:true})}return {issues,warnings}}""")
        issues+=geometry['issues'];warnings+=geometry['warnings']
        font=page.evaluate("()=>({declared:getComputedStyle(document.querySelector('.art')).fontFamily,status:document.fonts.status})")
        loc.screenshot(path=str(a.png),animations='disabled',scale='device');browser.close()
    with a.png.open('rb') as f: h=f.read(24)
    if h[:8]!=b'\x89PNG\r\n\x1a\n': raise ValueError('Not PNG')
    size=list(struct.unpack('>II',h[16:24]));expected=[a.width*a.scale,a.height*a.scale]
    if size!=expected: issues.append(f'PNG size mismatch: {size} vs {expected}')
    report={'status':'pass' if not issues else 'fail','png':a.png.name,'dimensions':size,'font':font,'issues':issues,'warnings':warnings,'manual_review_required':True}
    if a.report: a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2));return 1 if issues else 0
if __name__=='__main__':raise SystemExit(main())
