# UnlimitedBD Blender MCP

Created and owned by Shoukhin.

A local MCP bridge for bounded JSON scene validation and explicitly enabled Blender background scene creation.

## Setup

Use a dedicated Python virtual environment and install the pinned SDK with python -m pip install -r requirements.txt. Configure a trusted local stdio MCP client to launch python server.py. The default mode offers validation and capabilities only. Use the example.json fixture as the spec argument for validate_scene. For optional actual scene creation, launch with --allow-create --blender PATH_TO_TRUSTED_BLENDER --output-root DEDICATED_EXISTING_DIRECTORY. This enables the create_scene tool; each accepted request creates a unique directory. Only authorized local clients should access the creation-enabled process. No server listener is started.

## Tools

- validate_scene: bounded primitive scene spec
- capabilities: reports enabled functionality
- create_scene: optional, explicitly enabled scene file generation

## Tests

Run python -m unittest -v. Full protocol tests require the pinned SDK; Blender itself is needed only for live scene generation. The scene builder is reused from the original UnlimitedBD Blender Scene Builder; Blender is a separate GPL-licensed application and is not bundled.

## Limits

Local stdio only. Read-only by default. Optional creation requires a trusted local Blender executable and dedicated operator-chosen directory. No arbitrary commands, Python, asset import, rendering, network services or GPU selection. Generated .blend files are local; failed jobs may leave an incomplete directory for operator inspection. Not an isolation sandbox or a hosted ChatGPT/Claude connector.

## Discovery

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

#Blender #Mcp #ModelContextProtocol #3d #SceneBuilder #AiAgents #Python #Automation #OpenSource #UnlimitedbdLabs

MIT license. See LICENSE. The MCP SDK and Blender retain their own licenses.
