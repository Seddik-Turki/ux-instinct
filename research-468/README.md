# UX Instinct 2.18.23 candidate

Local only. Archive SHA-256 aa4606396a9e58117d40d58873a5098124f2560b5463bb47c2a9bc868403399f. Based on 2.18.22. No global installation or new model score. The Beamroom study used frozen 2.18.21.

[Wheel and drag evidence](http://127.0.0.1:48731/466/Review) showed an app could correctly wait for viewer focus yet cancel Ctrl+wheel. This candidate asks for unmodified wheel input. Explicit user bindings still take priority. commands.md separates actual browser magnification from observation of default cancellation. It retains the scroll and resize checks from the preceding candidate and expands the scroll reminder to the older pivot wording. No visual additions required.

Run pack.py, python -m unittest discover -s release, stress.py, regress.py, integration.py UX-Instinct-v2.18.23-candidate.zip, activation.py and inline.py. 245 unit tests passed, including preservation of explicit bindings. All eight combined cases retained the checked cues within 1450 characters. Of 119 historical inline prompts, 21 changed. Integration passed 13 briefs and four exclusions. A temporary installation exercised four general prompts and twelve inline variants. The three unmodified orbit briefs returned 1449 characters each. Keyword exclusions can still miss paraphrases and a full context can omit a reminder.
