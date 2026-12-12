# Created and owned by Shoukhin.
import unittest,json,tempfile,copy
from pathlib import Path
from unittest.mock import patch
import core
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_validation(self):self.assertEqual(core.run(E)["object_count"],2)
    def test_invalid_kind(self):
        d=copy.deepcopy(E);d["objects"][0]["kind"]="script"
        self.assertRaises(ValueError,core.run,d)
    def test_paths(self):self.assertRaises(ValueError,core.run,dict(E,output="other"))
    def test_invalid_exe(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"other";p.touch();self.assertRaises(ValueError,core.SceneCreator,p,t)
    def test_invalid_root(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"blender";p.touch();self.assertRaises(OSError,core.SceneCreator,p,Path(t)/"absent")
    def test_creation_policy(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"blender";p.touch();c=core.SceneCreator(p,t)
            with patch("core.subprocess.run") as q:
                def emit(args,**kwargs):
                    out=Path(args[-1]);self.assertEqual(out.parent,Path(t).resolve());self.assertIn("--disable-autoexec",args);self.assertEqual(kwargs["timeout"],90)
                    out.mkdir();(out/"scene.blend").write_bytes(b"x"*32)
                q.side_effect=emit
                result=c.create(E);self.assertTrue(result["created"]);self.assertTrue(result["job_id"].startswith("scene-"));self.assertEqual(result["file"],"scene.blend")
    def test_no_output(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"blender";p.touch();c=core.SceneCreator(p,t)
            with patch("core.subprocess.run"):self.assertRaises(ValueError,c.create,E)
    def test_invalid_before_exec(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"blender";p.touch();c=core.SceneCreator(p,t)
            with patch("core.subprocess.run") as q:
                self.assertRaises(ValueError,c.create,dict(E,width=999));q.assert_not_called()
