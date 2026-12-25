# A canvas that changes position without resizing

[Four interactive pairs](http://127.0.0.1:48731/254/Review) · [Local fix](http://127.0.0.1:48731/255/Review) · [Measurements](results.csv)

The 52 pixel shift is an injected test condition. The live apps remain unchanged. In the recordings the entire page moves down while the pointer stays at the same screen position. All 16 comparisons matched the start, preview, trusted gesture and canvas dimensions of the corresponding stationary trial. We judge continuity by preserving the piece's last world position.

| Large displacement | Without | With 2.17.57 |
|---|---:|---:|
| Release without moving | 0/4 | 4/4 |
| Move two more pixels then release | 4/4 | 4/4 |

The assisted versions moved between 2.51 and 3.89 metres on release alone. Undo could recover the position in all four assisted versions. Undo also faithfully replayed unintended jumps. This outcome is separate from study 253 where the actual canvas size changed and all four assisted apps cancelled the gesture. A layout shift alone can happen without a resize event. One reasonable alternative interaction is to prioritize strict pointer contact. The chosen criterion favors preserving an edit in the absence of user movement.

Run shift.py after study 253, then report.py, gallery.py and compare.py. verify.py compared 448 rows and 192 captures across phone and desktop. ballot_test.py checked Submit in isolation. These are repeated interactions with the same eight apps, with separate ballots.
