from pathlib import Path
exec(Path('separate.py').read_text().replace("lab=root/'lab'","def edit(p,name):return fields(p,name)[0]\nlab=root/'lab'").replace("f'split-","f'before-"))
