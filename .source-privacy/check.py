#!/usr/bin/env python3
import runpy,sys
from pathlib import Path
sys.argv=[sys.argv[0],"audit"]
runpy.run_path(str(Path(__file__).with_name("privacy.py")),run_name="__main__")
