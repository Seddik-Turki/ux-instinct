# Object lists in spatial editors

Two adjacent revisions have different evidence. The Bayline comparison uses 2.17.16. Version 2.17.17 keeps exactly the same inline text for Bayline and Soundcheck and changes when that text appears. It has routing evidence only.

The 18 development prompts in rows.json scored 9/18 on 2.17.15, 10/18 on 2.17.16 and 18/18 on 2.17.17. They check whether the instruction to use existing object names appears. In a second set of 18 variations on a showroom, 2.17.16 scored 11/18 and the first patch scored 16/18. It incorrectly treated paint selection and sales data as object lists. After adjustment the same examples scored 18/18. See holdout.json for original outcomes and recheck.json for regressions. All cases are synthetic English prompts. No claim about unrestricted language or new model behavior.

The first patch also broke a negative speaker example. The final version uses movement near position language instead of recognizing speakers unconditionally. It passed 108 unit tests, 334 historical routing checks, 13 installation prompts and 4 exclusions. Installation used a disposable project. No live configuration changed.

Build with python build.py in the original research workspace. The candidate contains its tests. Run python -m unittest discover from its extracted root. For blind interaction testing open the local review hub before reading individual app results.
