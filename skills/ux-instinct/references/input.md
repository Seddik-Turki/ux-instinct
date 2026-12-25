# Input ownership

For an immersive media viewer with a fullscreen control, consider a discoverable F shortcut while the viewing surface itself has focus. Keep the button operable and synchronize its label with actual fullscreen changes, including browser exits. Preserve an editor's existing F for frame selection. Do not infer a shortcut from a decorative image or static page.

Attach to the narrowest focusable owner. A bubbling event from a descendant is not necessarily owned by that surface. Respect handled events, browser modifiers, repeat, composition and editable controls including contenteditable. Keep native text selection, Space, Enter and editing shortcuts intact. Scope character-only shortcuts to focus or provide a way to disable or remap them.

Try an intended action twice to test reversal. Hold the key, type the same letter in search and edit a caption. Confirm an existing binding fires once. For nested overlays, dismiss the topmost layer before the parent and restore focus logically. Prefer the host widget's focus management. For text submission check Enter during composition with an actual input method where available.
