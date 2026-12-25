from pathlib import Path
import sys,importlib.util,csv
def load(path):
 spec=importlib.util.spec_from_file_location('guide',path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod



