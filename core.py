# Created and owned by Shoukhin.
"""Local Blender scene generation with explicit operator opt-in."""
from pathlib import Path
import json,subprocess,uuid,tempfile
from scene_spec import run
class SceneCreator:
    def __init__(self,blender,root):
        self.blender=Path(blender).resolve(strict=True)
        self.root=Path(root).resolve(strict=True)
        if not self.blender.is_file() or self.blender.name.lower() not in ("blender","blender.exe") or not self.root.is_dir():raise ValueError("invalid operator configuration")
    def create(self,spec):
        plan=run(spec)
        job="scene-"+uuid.uuid4().hex
        out=self.root/job
        with tempfile.TemporaryDirectory(prefix="scene-input-") as td:
            cfg=Path(td)/"scene.json"
            cfg.write_text(json.dumps({"width":plan["width"],"height":plan["height"],"objects":plan["objects"]}),encoding="utf-8")
            script=Path(__file__).with_name("blender_scene.py").resolve()
            subprocess.run([str(self.blender),"--background","--factory-startup","--disable-autoexec","--python-exit-code","1","--python",str(script),"--",str(cfg),str(out)],check=True,timeout=90,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        f=out/"scene.blend"
        if not f.is_file() or f.is_symlink() or f.stat().st_size<16:raise ValueError("scene output missing")
        return {"job_id":job,"file":"scene.blend","object_count":plan["object_count"],"created":True}
