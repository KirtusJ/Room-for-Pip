from playwright.sync_api import sync_playwright
from pathlib import Path
import os,shutil
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM',shutil.which('chromium')),args=['--no-sandbox'])
 t=b.new_page(viewport={'width':960,'height':730})
 t.goto(Path('Watch.html').resolve().as_uri())
 t.evaluate('''()=>{window.v=document.querySelector('video');v.textTracks[0].mode='showing'}''')
 t.wait_for_function('v.textTracks[0].cues && v.textTracks[0].cues.length===54 && v.readyState>=1',timeout=9000)
 t.evaluate('v.currentTime=15.16')
 t.wait_for_function('!v.seeking && v.readyState>=2 && v.textTracks[0].activeCues.length===1',timeout=9000)
 print(t.evaluate('''()=>[v.duration,v.textTracks[0].cues.length,v.textTracks[0].activeCues[0].text]'''))
 t.screenshot(path='work/cc.png')
 b.close()
