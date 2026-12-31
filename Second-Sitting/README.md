# Second Sitting · restored edition

**Watch the release.** From this folder run `sh assemble.sh` on Linux or macOS, or run `.\assemble.ps1` in PowerShell. The four parts in print/ reconstruct Room-for-Pip-Second-Sitting.mp4 and the script checks its SHA-256. No rendering tools are needed. In the full repository, open [the offline player](../Watch-Second-Sitting.html) locally or return to [both editions](../README.md).

[Open the revised Blender scene](Second-Sitting.blend) in Blender 4.3.2. Jump to frame 1 and press Space. Its packed stereo track and all 60 timeline markers travel with the file. The scene opens at the fourth portrait, frame 3793.

The red pointer now advances through four delay settings. It sticks after the fourth portrait and snaps back before the encore. The paper holds give 42 exposures back to the performances. The original five shutter instants and three-minute running time are unchanged.

## Restored edition

The original film and build remain at the repository root. This folder stands alone. The Humboldt animation record and uncompressed stereo master matched their recorded checksums after recovery. This release uses a fresh native 1920 × 1080 render. The previous supersampled MP4 was lost. Its checksum does not identify this edition.

The stage is an editable companion with its own lighting. The release renderer uses the royal mesh cache, procedural set, shutter plates and optical printer in this directory. The stereo performance is preserved as lossless audio extracted from the packed scene. Its original synthesis session is unavailable.

## Rebuild

Use Linux x86-64 with Bash, Python 3.12, FFmpeg and ffprobe with libx264 and AAC support, EGL and OpenGL 4.3. Python requirements are pinned. The two graphics wheels are included for CPython 3.12 on compatible Linux hosts. With NumPy and Pillow installed, run these commands from this directory.

```sh
python -m pip install --no-index --target lib wheels/*.whl
chmod +x Humboldt/humboldt
bash rebuild.sh verify
bash rebuild.sh render
```

The first check compiles the director, runs corruption controls, tests portrait visibility and checks all caption text. Render repeats these checks and writes out/Room-for-Pip.mp4. Use bash rebuild.sh check to recheck a completed run with its reels and reference frames. Keep Python assertions enabled. Codec, driver and font library differences can change the exact encoded bytes.

The Humboldt director emits the poses, lens settings and print instructions. Humboldt also generates the English captions and clears the subtitle default flag on the local FFmpeg output. The two caption programs are scoped to this film. Python drives the graphics bindings, optical printer and QA. Blender and Lattice are unnecessary for playback or rerendering.

Pip-Lattice.json retains the original recovery index and adds linked checkpoints. Its earlier locks are reconstructed history. The file stores references and decisions. The source, scene and audio carry the actual work.

[Read the fresh ACR and limitations](Review.md) · [Master checksum](master.sha256)
