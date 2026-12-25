# Round 46 · Review boundaries

2.13.5 passed 60 unit tests, including the Round 45 development prompts. It distinguishes editing prose from changing a scene or a price and improves the scope of negation.

The next check varied 24 editor types, three equivalent decision phrases and three autocomplete conditions. This makes 216 related combinations. They share templates and cannot be treated as 216 independent user requests. On this diagnostic matrix the joint routing score was 72 for 2.13.2, 90 for 2.13.4 and 114 for 2.13.5. The latest candidate correctly decided whether to include review history on 171 rows and whether to include autocomplete on 144.

The misses repeat two mistakes. The word editor can describe a non-text tool. Also, a direct request to omit autocomplete should override the presence of the keyword. These are now development examples.

Run python matrix.py 42 45 46 to reproduce the matrix and python build.py --package to build from the preceding archive.
