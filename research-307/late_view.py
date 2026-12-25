from pathlib import Path
exec(Path('camera.py').read_text().replace("sorted(out.glob('*.html'))","[out/'show1-astra-nudge.html']"))
