# Texture and UV Mapping

## Planning

Before painting, define:
- Asset silhouette and viewing distance
- Material regions
- Texture dimensions
- Palette and lighting direction
- Atlas layout
- UV orientation and padding needs
- Whether the target supports transparency, emissive layers, or animated textures

Do not assume the same UV conventions across Blockbench formats or export targets.

## UV workflow

1. Identify the target format and its UV rules.
2. Unwrap or arrange faces using the correct Blockbench workflow.
3. Use a generated template where possible.
4. Check every visible face in the 3D viewport.
5. Inspect seams, mirrored islands, stretching, overlap, and unused atlas space.
6. Recheck surfaces exposed by moving parts.
7. Export and inspect the texture at native resolution.

## Common defects

- **Stretching:** inconsistent texel density or unsuitable island shape.
- **Bleeding:** neighboring atlas pixels appear at edges; consider padding appropriate to the renderer.
- **Wrong face:** UV island points to an unintended region.
- **Mirroring:** directional markings appear reversed.
- **Seam:** pattern or shading does not continue across adjoining faces.
- **Hidden-face gap:** animation exposes an unpainted surface.

## Pixel-art discipline

Use deliberate pixel clusters, limited palettes, controlled hue shifts, and clear value grouping. Avoid accidental antialiasing and random noise. Important features must remain readable at the intended in-game scale.

## Validation

A PNG that opens successfully may still be mapped incorrectly. Inspect the texture on the model and in all important animated poses. Static scripts can verify dimensions and file readability, not visual correctness.
