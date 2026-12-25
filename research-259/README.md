# Inventory noun placement

This intermediate 2.17.59 build starts from the frozen 2.17.58 release. The Footlights hook recognized dragging and missed keyboard movement because the scene noun came before inventory. Moving that check closer to the noun brought all 16 intended variants into scope with zero activations on 40 exclusions. The 165 unit tests passed.

On a second set of 24 prompts it found 4 of 12 intended cases and 4 of 12 negative cases. The earlier version found 2 of 12 and 1 of 12 respectively. Shop coordinates, a locked exhibit and an instruction for a separate display exposed weaknesses. This candidate remains uninstalled and is superseded by study 260. See cases.py and challenge.py for the exact prompts.
