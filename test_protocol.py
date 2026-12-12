# Created and owned by Shoukhin.
import unittest,sys,json
from pathlib import Path
try:from mcp import Client,StdioServerParameters
except ImportError:Client=None
P=Path(__file__).parent;E=json.loads((P/"example.json").read_text())
def params():return StdioServerParameters(command=sys.executable,args=["-B",str(P/"server.py")],cwd=str(P))
@unittest.skipIf(Client is None,"MCP SDK unavailable")
class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_discovery(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.list_tools();self.assertEqual({x.name for x in r.tools},{"validate_scene","capabilities"});self.assertTrue(all(t.annotations.read_only_hint for t in r.tools))
    async def test_validate(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.call_tool("validate_scene",{"spec":E});self.assertFalse(r.is_error);self.assertEqual(r.structured_content["object_count"],2)
    async def test_default_read_only(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.call_tool("capabilities",{});self.assertFalse(r.is_error);self.assertFalse(r.structured_content["creation_enabled"])
    async def test_creation_denied(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.call_tool("create_scene",{"spec":E});self.assertTrue(r.is_error)
    async def test_invalid_scene(self):
        async with Client(params(),read_timeout_seconds=10) as c:
            r=await c.call_tool("validate_scene",{"spec":dict(E,objects=[])});self.assertTrue(r.is_error)
