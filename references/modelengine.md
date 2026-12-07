# ModelEngine Integration Notes

ModelEngine is a versioned Minecraft plugin ecosystem. Treat its model, animation, configuration, and resource-pack requirements as version-specific.

Before creating deliverables:
1. Ask for the exact ModelEngine version.
2. Consult the official documentation for that version.
3. Confirm the supported Blockbench export workflow.
4. Confirm naming, bone, animation, and folder conventions.
5. Confirm how the resource pack is generated and delivered.
6. Keep source `.bbmodel` separate from generated plugin files.
7. Validate using the plugin's documented workflow and, when possible, test on a server.

Do not invent configuration keys, file paths, animation controller syntax, or compatibility claims. If documentation is unavailable, state what remains unverified.
