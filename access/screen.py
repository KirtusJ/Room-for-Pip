"""Optional native video player with an embedded WebVTT alternative."""
from pathlib import Path
import re,base64
s=Path('access/Room-for-Pip.en.srt').read_text()
vtt='WEBVTT\n\n'+re.sub(r'(\d\d:\d\d:\d\d),(\d{3})',r'\1.\2',s)
Path('access/Room-for-Pip.en.vtt').write_text(vtt)
payload=base64.b64encode(vtt.encode()).decode()
Path('Watch.html').write_text('''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Room for Pip • The Clockwork Court</title>
<style>@font-face{font-family:Title;src:url(fonts/BodoniModa_700Bold.ttf)}@font-face{font-family:Label;src:url(fonts/Jost_700Bold.ttf)}
body{background:#091b24;color:#f6eace;text-align:center;margin:0 auto;max-width:1320px;padding:4vh 3vw;font:16px/1.55 Georgia,serif}
header,footer{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
h1{font:clamp(28px,4vw,49px) Title,serif;margin:0}small{font:13px Label,sans-serif;letter-spacing:.18em;color:#f8c075;text-transform:uppercase}a{color:#f8c075;text-underline-offset:5px}
video{display:block;width:100%;max-height:72vh;background:black;margin:2vh 0;border:1px solid #98693a;aspect-ratio:16/9}
p{color:#b1bfc3;font-size:14px;text-align:left}video::cue{background:#051922e6;color:#fff5e5;font-family:sans-serif}
</style>
<header><h1>Room for Pip</h1><small>The Clockwork Court &nbsp; ◆ &nbsp; 01</small></header>
<video controls playsinline preload="metadata" poster="album/lens.jpg" src="Room-for-Pip.mp4"><track kind="captions" srclang="en" label="English · sounds" src="data:text/vtt;charset=utf-8;base64,'''+payload+'''"></video>
<footer><small>03:00 &nbsp; / &nbsp; 1080p &nbsp; / &nbsp; Stereo</small><a href="The-Album.html">Pip’s album &amp; production notes</a></footer>
<p>Keep Room-for-Pip.mp4 in this folder beside Watch.html. Choose English in the player’s captions menu for the sound descriptions.</p>
</html>''')
