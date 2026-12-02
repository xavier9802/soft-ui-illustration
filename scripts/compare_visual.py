"""Compare regenerated PNGs against a local, authorized golden image set."""
import argparse,json
from pathlib import Path
from PIL import Image,ImageChops

def compare(before,after):
 with Image.open(before) as a,Image.open(after) as b:
  if a.size!=b.size:return {'same_size':False,'before':list(a.size),'after':list(b.size),'changed_fraction':1.0}
  diff=ImageChops.difference(a.convert('RGB'),b.convert('RGB'))
  r,g,bl=diff.split();changed=ImageChops.lighter(ImageChops.lighter(r,g),bl)
  fraction=1-changed.histogram()[0]/(a.width*a.height)
  return {'same_size':True,'size':list(a.size),'changed_fraction':fraction,'bbox':diff.getbbox()}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('baseline',type=Path);p.add_argument('candidate',type=Path);p.add_argument('--max-changed',type=float,default=0);args=p.parse_args()
 if not 0<=args.max_changed<=1:p.error('max-changed must be between 0 and 1')
 if args.baseline.is_dir():
  paths=sorted(args.baseline.glob('*/illustration.png'))
  if not paths:p.error('no */illustration.png in baseline')
  pairs=[(x,args.candidate/x.relative_to(args.baseline)) for x in paths]
 else:pairs=[(args.baseline,args.candidate)]
 result={};failed=False
 for a,b in pairs:
  r=compare(a,b) if b.is_file() else {'missing':str(b),'changed_fraction':1.0,'same_size':False}
  result[str(a)]=r;failed|=not r['same_size'] or r['changed_fraction']>args.max_changed
 print(json.dumps(result,ensure_ascii=False,indent=2));return int(failed)
if __name__=='__main__':raise SystemExit(main())
