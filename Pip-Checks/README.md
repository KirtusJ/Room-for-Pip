# Room for Pip • Additional QA

Use an extracted copy of Room-for-Pip-Replay.zip on the tested Linux x86-64 environment. Put the folder Pip-Checks in its top directory, then run from the replay root.

```sh
bash replay.sh verify
bash Pip-Checks/run.sh
```

The launcher uses the bundled Humboldt. It creates work/blocking.hb and work/blocking-tests.py. It reads the original negative and builds altered copies in memory and temporary directories. It leaves the original checker and film intact. Use standard Python without optimization so assertions are active.

For the optional wing geometry probe, install the replay renderer dependencies and run `bash Pip-Checks/run.sh geometry`. This regenerates work/set.npz and requires EGL. For the four principal presses it prints the world bounds of the wing and button, then the gap along x, the number of wing vertices inside the conservative cap, the deepest such vertex along x and the radial offset of the wing extremity. Numbers use scene units.

## Scope

blocking.hum extends qa/exam.hum. It checks arrival positions against the earlier marks, Pip's orientation at the third shutter, his position at two instants and the four intended wing angles. It assumes these exact exposure numbers, joint IDs, units and rotation conventions. A recut needs new anchors. It cannot confirm visibility, contact, occlusion or acting between anchors.

challenge.py compares the original Humboldt examiner, the Python continuity check and this additional examiner. Zero means accepted. The nudge control moves Pip 0.05 units. The upright fault changes roll while keeping the original pivot compensation. The gone fault changes one root position at the fourth shutter. The stay fault keeps both royal roots on their marks after 145 seconds. No press removes the wing angle on all four manual presses. The original continuity check already catches no press.

Logs are from the review. timing.py is optional and uses the bundled Humboldt. From the replay root first create work/five. The timing test writes test.hb and test.eh there. The swaps log records a separate sensitivity experiment using the production reference files. Each line gives the minimum reference difference (strictly greater than), eligible pairs and pairs missed. Those production reference files are outside the replay kit.

The lens control aims the camera away for the whole fourth print. All three checks accept this known failure. The test records that limitation explicitly.
