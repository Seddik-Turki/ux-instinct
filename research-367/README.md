# Foldline · hitting the door stop

[Interactive repair comparison](http://127.0.0.1:48731/367/Review)

The original clamps the angle after each individual movement and loses the portion of a gesture beyond the stop. When the pointer retraces that movement the door reopens too far. The local edit retains the requested angle for the duration of the drag and limits only the visible door pose. It resets with the next gesture.

After orbiting, each path starts at 28°. Three paths move beyond closed and come back. The original ends at 48°, 36° and 57°. With the repair each ends at 28°. Two paths without crossing the limit return to 28° in both versions. Neighbors stayed still. These measurements test endpoint accuracy. Resistance at a mechanical limit can feel different, which the blind comparison leaves for human judgment.

limit.py runs five native trajectories per version in independent contexts. review.py checks original bytes and the exact patch before building. live.py reproduced 48° versus 28° in standalone tabs and matched eight replay photos. The two sides passed native fullscreen at both tested widths. The ballot test uses temporary storage and a single pair. No model generation or benchmark score is added.

## Replication

second.py and third.py repeated the same five movements on the remaining two assisted builds that missed the return test. verify_paths.py checks all 15 original and repaired paths, endpoint angles, neighbors and errors. Across nine over-travel gestures, original endpoint errors ranged from 5° to 69°. All nine finished at their starting angles after repair. All six ordinary gestures passed before and after. This is a targeted intervention on known misses. It is not a new model benchmark.
