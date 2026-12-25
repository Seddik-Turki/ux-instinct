from pathlib import Path
s=Path('../research-348/gallery.py').read_text(encoding='utf8')
s=s.replace('variant-brief-send.html','five.html').replace("['brief','send']","['brief','send','undo','redo','reset']").replace('render(get(orig))','render(get(Path("two.html")))').replace('Editor diagnostic','Toolbar diagnostic').replace('two icon IDs','three additional icon IDs').replace('348','351')
s=s[:s.index('Type a sentence')]+'In top view, rotate the blue leaf. Try the toolbar buttons for Undo, Redo and Reset camera. Compare with Ctrl+Z after dragging.'+s[s.index("button.')]" )+7:]
Path('gallery.py').write_text(s,encoding='utf8')
exec(s)
