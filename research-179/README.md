# Object lists and keyboard movement · 2.17.36

The original Soundcheck feedback highlighted keyboard arrows and overlapping text. This step targets activation when the user describes objects indirectly. Keep arrow navigation in a tree and keep camera changes separate from movement history.

On the 28 related prompts in cases.py, 2.17.35 activated on 4 of 12 intended prompts and 6 of 16 exclusions. This candidate reached 12 of 12 and zero unwanted activations. A separate set in independent.py exposed five misses in twelve cases. Four involved movable items described differently or a competing media topic. One concerned a list of lighting presets. See the next candidate in research-180.

130 unit tests passed. The install and coverage logs record the additional checks. These are routing checks only. To reproduce, keep neighboring folders in place and use build.py followed by cases.py 179 and independent.py.
