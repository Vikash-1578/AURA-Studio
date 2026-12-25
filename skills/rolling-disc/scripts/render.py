from pathlib import Path
import subprocess, sys
root=Path(__file__).resolve().parents[3]
if __name__=="__main__":
    if len(sys.argv)!=2: raise SystemExit("Supply a new MP4 path")
    subprocess.run([sys.executable,str(root/"aura.py"),"render",str(Path(__file__).resolve().parents[1]/"examples/scene.json"),sys.argv[1]],check=True)
