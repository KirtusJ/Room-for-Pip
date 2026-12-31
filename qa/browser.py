"""Optional local playback and album checks. Requires Playwright and Chromium."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil,sys,os
from PIL import Image
root=Path.cwd()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM',shutil.which('chromium')),args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 page=browser.new_page()
 for w,h in [(1280,860),(390,840)]:
  page.set_viewport_size({'width':w,'height':h})
  page.goto((root/'The-Album.html').as_uri())
  page.evaluate('document.fonts.ready')
  issues=page.evaluate('''() => [document.body.scrollWidth, [...document.images].filter(i=>!i.complete||!i.naturalWidth).length, [...document.links].map(a=>a.getAttribute("href"))]''')
  assert w>=issues[0] and not issues[1],issues[:2]
  for link in issues[2]:
   assert page.locator(link).count()==1 if link.startswith('#') else (root/link).is_file(),link
  page.screenshot(path='work/layout%d.png'%w,full_page=True)
  print('Album',w,'px, all images loaded, no overflow,',len(issues[-1]),'links resolved',flush=True)
 page.set_viewport_size({'width':960,'height':540})
 movie=Path(sys.argv[1] if len(sys.argv)>1 else 'out/Room-for-Pip.mp4').resolve()
 assert movie.is_file()
 (root/'work/screen.html').write_text('<!doctype html><meta charset="utf-8"><style>*{margin:0}</style><video width="960" height="540" muted src="'+movie.as_uri()+'"></video>')
 page.goto((root/'work/screen.html').as_uri())
 page.wait_for_function('document.querySelector("video").readyState>=2 || document.querySelector("video").error!==null')
 meta=page.evaluate('''()=>{window.v=document.querySelector("video");return [v.duration,v.videoWidth,v.videoHeight,v.error?.message||"ok",v.textTracks.length]}''')
 print('Local playback',meta,flush=True)
 assert meta[:3]==[180,1920,1080]
 for i,t in enumerate((2.5,15.25,29,34.5,60.6,69.0,84.2,109.0,119.5,159.2,173.9,179.75)):
  page.evaluate('''async t=>{await new Promise((resolve,reject)=>{v.onseeked=resolve;v.currentTime=t})}''',t)
  assert abs(page.evaluate('v.currentTime')-t)<.05
  page.screenshot(path='work/screen%d.png'%i)
 print('12 seeks passed')
 page.evaluate('''async()=>{v.currentTime=177.5;await v.play()}''')
 page.wait_for_function('v.ended',timeout=12000)
 print('Reached end at',page.evaluate('v.currentTime'))
 browser.close()
