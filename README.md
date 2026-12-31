# Room for Pip

The Clockwork Court · Episode 01 · 180 seconds · 24 fps · 1920 × 1080

A wind-up photographer has one small problem. How does he get into his own picture?

[![The Clockwork Court](album/card1.jpg)](Room-for-Pip.png)

## Choose a screening

| | [Premiere](Watch.html) | [Second Sitting](Watch-Second-Sitting.html) |
|---|---|---|
| Cut | The original performance, with a little longer to linger over the prints | Four closer looks at the timer, a spring that sticks and 3½ seconds returned to the acting |
| Film | `Room-for-Pip.mp4` | `Second-Sitting/Room-for-Pip-Second-Sitting.mp4` |
| English captions | [54 cues](access/Room-for-Pip.en.srt) | [55 cues](Second-Sitting/access/Room-for-Pip.en.srt) |
| Blender | [Portrait Room](Portrait-Room.blend) · silent | [Second Sitting](Second-Sitting/Second-Sitting.blend) · packed stereo |
| Production | [Original review](Review.md) · [Humboldt checks](Pip-Checks/) | [Studio](Second-Sitting/) · [Recovery review](Second-Sitting/Review.md) · [Lattice](Second-Sitting/Pip-Lattice.json) |

Both cuts run three minutes. Listen for the same five shutters. Watch what Pip does with the time between them.

### Watch offline

[Download both editions](https://github.com/KirtusJ/Room-for-Pip/archive/refs/heads/main.zip) and extract the ZIP, or clone this repository. GitHub displays the HTML source. Open the players locally after assembling the films.

Run either or both commands below from the repository root. The scripts join the stored parts and verify each film without re-encoding it. You need no studio software to watch.

| Platform | Premiere · 3 parts | Second Sitting · 4 parts |
|---|---|---|
| Linux | `sh assemble.sh` | `sh Second-Sitting/assemble.sh` |
| Windows PowerShell | `.\assemble.ps1` | `.\Second-Sitting\assemble.ps1` |
| macOS | `sh assemble.sh` | `sh Second-Sitting/assemble.sh` |

Open **Watch.html** or **Watch-Second-Sitting.html** in the top folder. Switch editions above the picture. Each player carries its own English sound descriptions. You can also open either assembled MP4 directly. [Both film checksums](Films.sha256) identify the two prints.

[Poster](Room-for-Pip.png) · [Pip’s album](The-Album.html) · [Premiere ACR](Pip-Final-ACR.html)

The album contains the ending. Open it locally after the show for the original five photographs, cast and production notes.

## Premiere studio

The remaining instructions cover the original cut. For the revised director, release mix and tests, use the [Second Sitting guide](Second-Sitting/README.md).

## If you want to animate

The separate **Portrait-Room.blend** contains the editable set and shot camera. Open it in Blender 4.3.2. It starts on frame 3793, the fourth portrait, so the three puppets are easy to find. Jump to frame 1 for the start. The timeline carries 56 markers. The first exposure of a shot lands on an odd frame. All curves step, including the camera. Press Numpad 0 to leave the camera and move around the room. The set needs no external libraries or add-ons. This is a silent production file. Optical effects and the soundtrack are part of the MP4.

The smaller **Royal-Duet.blend** inside this package is the original two-character input. The renderer uses the supplied mesh cache generated from those two collections. The movie never renders their old turntables. Pip, his camera and the room are new Humboldt geometry.

## What runs where

| Source | Job |
| --- | --- |
| src/00 through 15 | Fixed-point helpers, paint, set, Pip and photographic apparatus |
| src/20 through 32 | Exposure tracks, mechanical joints and the three performances |
| src/40 through 90 | Cuts, camera placement, timer, print commands, beaks, cue placement and the main loop |
| radio/cues.hum and press.hum | Effects schedule and sample synthesis, including voice slides, winding, ticks, feet and shutter |
| qa/exam.hum | A second Humboldt program reads the completed negative |
| lobby/sitting.hum | A separate sitting for the portrait-format poster |
| src/gl.py, GLSL, reels.py | Mesh preparation, rig transforms, shadow map, material shading and miniature lens |
| src/finish.py and project.py | Type, paper, image effects, reference captures and encoding |
| set/ | Export the live timeline to editable Blender curves and check the saved scene |

Kirtus Justus created the Emperor family tools and the ACR framework. Humboldt v0.6.0 translated these programs to checked Emperor EH02 machine code. The native Linux tool in this package came from [Humboldt](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c). Its MIT license, acknowledgments and language notes are included. Use the HUMBOLDT environment variable to select a different local build. Compare the test hashes with the supplied version before attributing downstream differences to the animation.

## Quick replay

The tested environment was Linux x86-64, Bash, Python 3.12, FFmpeg and ffprobe 7.1.6 with libx264 and AAC, Mesa EGL with desktop OpenGL 4.3 and Blender 4.3.2. Blender is only needed to rebuild the working set. Run commands from the extracted folder in a clean workspace. If extraction removed the executable bit, restore it with `chmod +x Humboldt/humboldt`. Review third-party software before running it.

```sh
sh assemble.sh
sha256sum -c Files.sha256
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash replay.sh verify
bash replay.sh sample
```

The first command assembles the premiere. The second checks its files. The verification step regenerates the picture records, sound cues, stereo effects and checked binaries. It tests 11 damaged negatives and compares 11 build hashes. The sample step renders the 5.75-second flip and print insert to **out/Flip.mp4** without sound. A machine that already has NumPy and Pillow can install the two bundled CPython 3.12 Linux x86-64 renderer wheels offline instead of installing the full requirements file.

```sh
python -m pip install --no-index --target lib wheels/*.whl
```

## Full release replay

Keep the downloaded film outside the working output directory. The separate MP4 supplies the finished soundtrack, including the original Sound instrumental. The replay copies that audio stream once, without adding the effects twice. The unmastered score is excluded. The effects can be regenerated in isolation as **work/sound.wav**. The original mastering commands are in **mix.sh** for reference.

```sh
bash replay.sh verify
bash replay.sh render Room-for-Pip.mp4
bash replay.sh check
bash replay.sh set
bash replay.sh poster
bash replay.sh album
```

The render creates five reels, grayscale references and the joined MP4. Allow at least 2 GB of free space. The check step decodes all reels and the joined file. Its frame comparison needs the references produced by the render. The set, poster and album are optional and independent of the movie encode. The album and check steps regenerate images in this working copy. Preserve the original archive for comparison. Different graphics drivers, Blender builds, font rasterizers and encoders can change pixels or container bytes.

The optional **qa/browser.py** test uses Playwright, local Chromium and Pillow for album layout, link checks, playback and seeking. It accepts CHROMIUM as an executable path and a movie path as its first argument. Browser codec support varies. The separate **access/Room-for-Pip.en.srt** file can be loaded if a player ignores embedded timed text.

## Provenance

Original wordless story and staging. Reference reading and links are in **refs/Direction.md**. The soundtrack combines original music generated for this episode through Sound with the Humboldt effects bus. Bodoni Moda, Jost and Caveat appear under their included SIL Open Font Licenses. The two renderer wheels contain their upstream MIT notices. Software licenses apply to their respective components. This release makes no new licensing declaration for the film or its characters.
