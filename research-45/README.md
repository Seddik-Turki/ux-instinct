# Round 45 · Boundary tests

Candidate 2.13.4 passed 59 unit tests. The additional 16 regression cases cover prose and unrelated editing tools. It also passes the prior suites. It has not been installed.

The 24 new cases in fresh.json were defined after packaging. They test two decisions at once. Should proposed edits activate review history? Should an input control activate autocomplete? A pass requires both decisions to be correct. Other selected topics are recorded but do not count in this small comparison.

| Candidate | Correct on 24 new cases |
| --- | ---: |
| 2.13.2 | 16 |
| 2.13.3 | 18 |
| 2.13.4 | 19 |

The five residual misses are a translation workflow, suggested search queries while typing, a map editor, a 3D furniture layout and negation of a second feature in a list. The router still overweights the generic noun editor. These results are evidence for better scope handling. They do not show that the apps behave better.

Run python bench.py with sibling releases 42, 44 and 45. Run python build.py --package for the archive and standard routing regressions. See bench.json for all topic lists.
