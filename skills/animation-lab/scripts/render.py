"""Render a new Tide package using AURA's regular command."""
import subprocess
from pathlib import Path
import sys

if __name__=="__main__":
    root = Path(__file__).resolve().parents[3]
    subprocess.run([sys.executable,str(root/"aura.py"),"animation-lab",*sys.argv[1:]],check=True)
