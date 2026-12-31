"""Build the paired offline players from the captions in each edition."""
import base64
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
editions = [
    ("Premiere", "Watch.html", "Room-for-Pip.mp4", "access", "lens"),
    ("Second Sitting", "Watch-Second-Sitting.html",
     "Second-Sitting/Room-for-Pip-Second-Sitting.mp4", "Second-Sitting/access", "pip"),
]
template = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Room for Pip · {cut}</title>
<style>
@font-face{{font-family:Title;src:url(fonts/BodoniModa_700Bold.ttf)}}
@font-face{{font-family:Label;src:url(fonts/Jost_700Bold.ttf)}}
body{{background:#091b24;color:#f6eace;margin:auto;max-width:1280px;padding:3vh 4vw;font:16px/1.5 Georgia,serif}}
header,footer,nav{{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}}
h1{{font:clamp(30px,4vw,49px) Title,serif;margin:0}}
small{{font:13px Label,sans-serif;letter-spacing:.16em;color:#f8c075;text-transform:uppercase}}
a{{color:#f8c075;text-underline-offset:5px}}
nav{{gap:0;border:1px solid #98693a;border-radius:6px;overflow:hidden}}
nav a{{font:16px Label,sans-serif;padding:.55em .85em;text-decoration:none}}
nav a:hover,nav a:focus-visible{{text-decoration:underline}}
nav [aria-current]{{background:#f5c177;color:#091b24}}
video{{display:block;width:100%;max-height:70vh;background:black;margin:2vh 0;outline:1px solid #98693a;aspect-ratio:16/9}}
p{{color:#c1cdd0;font-size:14px;overflow-wrap:anywhere}}
video::cue{{background:#051922e6;color:#fff5e5;font-family:sans-serif}}
</style>
<header><div><small>The Clockwork Court &nbsp; ◆ &nbsp; 01</small><h1>Room for Pip</h1></div>
<nav aria-label="Edition">{links}</nav></header>
<video controls playsinline preload="metadata" aria-label="Room for Pip · {cut}" poster="album/{poster}.jpg" src="{movie}"><track kind="captions" srclang="en" label="English · sounds" src="data:text/vtt;charset=utf-8;base64,{payload}"></video>
<footer><small>{cut} · 03:00 · 1080p · Stereo</small><a href="The-Album.html">Pip’s album &amp; production notes</a></footer>
<p>Choose English in the player’s captions menu for sound descriptions. <a href="{access}/Room-for-Pip.en.srt">Save the SRT</a></p>
<p>If the film is missing, follow the <a href="README.md">assembly instructions</a> for {cut}. The player looks for <code>{movie}</code>.</p>
</html>
"""
for cut, page, movie, access, poster in editions:
    srt = root / access / "Room-for-Pip.en.srt"
    vtt = "WEBVTT\n\n" + re.sub(r"(\d\d:\d\d:\d\d),(\d{3})", r"\1.\2", srt.read_text())
    srt.with_suffix(".vtt").write_text(vtt)
    links = ""
    for label, url, *_ in editions:
        current = ' aria-current="page"' if label == cut else ""
        links += f'<a href="{url}"{current}>{label}</a>'
    (root / page).write_text(template.format(cut=cut, movie=movie, access=access,
        poster=poster, links=links, payload=base64.b64encode(vtt.encode()).decode()))
