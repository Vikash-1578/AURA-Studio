"""CPU smoke tests. No Blender server is activated."""
import sys
import os
from pathlib import Path
if __name__=="__main__":
    if sys.argv[1]=="mcp":
        os.environ["DISABLE_TELEMETRY"]="1"
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]/".aura-local/tools/blender-mcp/src"))
        import blender_mcp.server as server
        print(server.mcp.name)
    else:
        import physika as pk
        path=Path(sys.argv[1])
        scene=pk.Scene()
        scene.box("floor",size=(6,6,.2),static=True)
        scene.sphere("ball",radius=.2,position=(0,0,2))
        take=scene.bake(str(path),frames=36,threads=2)
        print(str(take.inspect())[:450])
