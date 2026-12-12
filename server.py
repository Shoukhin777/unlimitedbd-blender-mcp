# Created and owned by Shoukhin.
import argparse
from typing import Any
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
import anyio
import core
def make_server(creator=None):
    mcp=MCPServer("unlimitedbd-blender-mcp",version="0.1.0",instructions="Validate bounded synthetic scene specs. File creation exists only if explicitly enabled by the operator. No arbitrary commands, Python scripts, imports, client paths or GPU selection.")
    read=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)
    write=ToolAnnotations(readOnlyHint=False,destructiveHint=False,idempotentHint=False,openWorldHint=False)
    @mcp.tool(annotations=read,structured_output=True)
    def validate_scene(spec:dict[str,Any])->dict[str,Any]:
        """Validate a primitive-object scene without creating any files."""
        return core.run(spec)
    @mcp.tool(annotations=read,structured_output=True)
    def capabilities()->dict[str,Any]:
        """Report whether local creation was explicitly enabled."""
        return {"creation_enabled":creator is not None,"max_objects":32,"max_dimension":512,"rendering_enabled":False}
    if creator is not None:
        lock=anyio.Semaphore(1)
        @mcp.tool(annotations=write,structured_output=True)
        async def create_scene(spec:dict[str,Any])->dict[str,Any]:
            """Generate a new synthetic .blend file in the operator-selected local output directory."""
            try:
                async with lock:return await anyio.to_thread.run_sync(creator.create,spec)
            except Exception:raise ValueError("scene creation refused or failed") from None
    return mcp
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--allow-create",action="store_true");p.add_argument("--blender");p.add_argument("--output-root");a=p.parse_args()
    if a.allow_create:
        if not a.blender or not a.output_root:p.error("explicit Blender executable and output root required")
        try:creator=core.SceneCreator(a.blender,a.output_root)
        except (OSError,ValueError):p.error("invalid operator configuration")
    else:
        if a.blender or a.output_root:p.error("creation must be explicitly enabled")
        creator=None
    make_server(creator).run(transport="stdio")
