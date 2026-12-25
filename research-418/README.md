# UX Instinct 2.18.9 candidate

Study 416 isolated two reasons why Redo failed after a restored edition was undone. Focus was lost in one build. Another had no route back to the restored text. The compact draft in study 417 covered local typing and undo. This revision adds an explicit immediate Redo check with focus retained and asks for the object to fit clear of labels across desktop, split and phone widths.

The change applies when a 3D rotation task includes recoverable writing. It preserves the native field history instruction. A restore changes both texts and requires its own history boundary. Test Ctrl+Z followed immediately by Ctrl+Shift+Z from each field, confirm no pose or chat change and check that typing after the restore undoes first.

The ZIP is an experimental package. SHA-256 is 643cdbd5e79ef07975c43b6507260fa112c1b75844ec9cce8ec765c8b9e16195. Run patch.py, stress.py, pack.py and regress.py from this directory. Run python -m unittest discover inside release, then integration.py with the ZIP path from here.

225 tests passed. A temporary installation passed 13 positive prompts and four exclusions. One of 110 earlier prompts changed relative to 2.18.7. The eight combinations of offline queueing, replies and attachments all retain the writing history checks at 1,331 to 1,438 characters. Four had dropped the instruction in 2.18.7. Those are routing checks. They cannot establish app quality or Redo success.
