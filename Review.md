# Release review • Room for Pip

**Disposition — pass for this short.** This is a production self-review using Kirtus Justus’s adversarial claim review approach. The construction program and the negative checker have separate implementations. The same production session created both. No independent human audience trial or external certification took place.

## What could make the claim fail?

A host program could play an unrelated film while a small language demo ran beside it. A correct frame count could hide reordered pictures. A plausible click might precede its contact. A printed gag could use a separate, cleaner pose. A project could save successfully and lose its keys on reopening.

The competing explanation for apparent pauses is ordinary hold timing. At 12 exposures per second the toys often listen for a beat. We checked the requested image against the delivered one rather than imposing a minimum amount of motion.

## Checks on the construction

* Read **audit/proofs/negative** as text. Its 3,594,936 bytes include 836 primitive placements, 37 extra joints, 36 paint definitions, 2,160 camera records, 96,594 pose records, 385 optical commands and 63 voice cues. The 385 commands include the opening title. There are 313 photo insert exposures across five prints.
* **qa/exam.hum** checks order, lens ranges, mandatory joints, positive scale, button instants and print source selection. **qa/mutations.py** exercises truncation, duplication, a missing wing, an invalid scale, a wrong source exposure and six other faults. All 11 were rejected. See **audit/mutations.log**.
* **qa/continuity.py** verifies five countdowns from five illuminated lamps to zero. All 63 reed calls have lower-bill movement within two exposures. The bird counts are 12 for Regent, 14 for the Empress and 37 for Pip. All 1,665 effects fit the bus. See **audit/continuity.log**.
* In the first four releases Pip pushes the side button. On the fifth the detent slips by itself. A test requiring Pip’s wing at the last release would contradict the final joke.

| Sitting | Exposure, zero based | Seconds | Print begins | Source shot |
| --- | ---: | ---: | ---: | ---: |
| I | 396 | 33.000 | 397 | 9 |
| II | 809 | 67.417 | 810 | 21 |
| III | 1308 | 109.000 | 1309 | 36 |
| IV | 1896 | 158.000 | 1897 | 51 |
| V | 2066 | 172.167 | 2067 | 55 |

## What changed under review

1. The original release sat above Pip’s reach. We rebuilt it as a horizontal red plunger and changed his reach. We checked all four contact poses and left recovery time after each stroke.
2. Close framing cut into Pip’s downcast eyes and the group’s feet. The lens follows the nod in two close-ups and leaves more floor in the group portraits. Pip’s bill now hinges at the face so it stays attached when open.
3. The first synthesized whistles had a harsh trailing pitch dive. The final renderer integrates the varying frequency sample by sample. The first compressed audio master reached −0.1 dBTP. Adding fourfold oversampling at the limiter and reducing its ceiling brought the final encode to −1.7 dBTP.
4. The MP4 muxer initially enabled timed text despite the requested disposition. **access/optional.py** clears the enabled bit on the sole tx3g track. We verified the resulting flags and extracted all 54 caption texts and timings for comparison.
5. The local Cycles build could not use its default denoiser. The supplied scene leaves it disabled. Four short test renders succeeded. Full-quality Cycles rendering uses 96 samples by default, so it may retain visible noise.
6. A fresh extraction reproduced the timeline and effects, then failed at the renderer import until the two GL bindings were installed. The replay now includes both matching wheels and setup instructions.

## What reached the screen

The release has 4,320 H.264 pictures at 24 fps. All presentation times are on the 24 Hz grid. Each reel and the release decoded without errors. All five reels matched the joined film at 160 × 90 grayscale. Both members of every frame pair were compared to the raw reference for that exposure. Mean absolute error averaged 1.983 levels on an 8-bit scale. The largest individual frame mean was 2.133 against a limit of 4. A wrong neighboring reference at each of 16 selected cuts exceeded that limit. The maximum within-pair mean difference was 0.152 against a limit of 1.5. See **audit/release.csv** and **audit/decode.log**.

The stereo AAC track and the picture both declare 180.000 seconds starting at zero. The AAC decoder also returned 512 padding samples beyond the declared track end. Over the intended duration, stereo cosine similarity to the uncompressed print master was 0.999708. At all five shutter transients the best tested offset was zero samples among offsets from −20 to +20 samples. Loudness measured −16.7 LUFS integrated. See **audit/sound.log**.

The Blender handoff reopened with 64 nodes, 273,652 triangles and 56 timeline markers. **set/check.py** compares 585 channels to the exported pose arrays, including both frames of each hold for animated channels. The maximum difference was under 0.000004 in stored channel units. The five inserts hold the original 3D tableaux. The movie’s paper, typography and sound are added outside Blender.

## Boundaries of the evidence

The coarse check detects major errors but can miss a small artifact, a swap between similar holds or local interpenetration. The toys are articulated overlapping meshes. Winding and stepping are authored illusions with no simulated contact forces. Shot boards, selected close-ups and audio excerpts were reviewed. No claim is made that every mesh is collision-free or that every viewer will infer the same story. The clean replay test regenerated a representative 69-exposure sequence and the set. It did not render a second complete movie from scratch.


## Player and album

Headless Chromium 158 loaded the H.264 master, reported 180 seconds, sought to 12 positions and played the final seconds to completion. It reported zero embedded text tracks. The optional Watch.html player therefore supplies WebVTT separately. The browser loaded all 54 cues and activated the correct whistle caption at 15.16 seconds. The album passed checks for image loads, links and horizontal overflow at widths of 390 and 1,280 pixels. See **audit/browser.log** and **audit/captions.log**. Browser playback on other devices was not tested.
