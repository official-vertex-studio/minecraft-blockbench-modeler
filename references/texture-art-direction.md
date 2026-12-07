# Texture Art Direction

## Visual hierarchy

Build the texture in passes:
1. Base color blocks
2. Large material forms
3. Main shadows and highlights
4. Material-specific patterns
5. Wear, damage, seams, and accents
6. Final cleanup at native resolution

## Palette design

For each material, establish a base, shadow, deep shadow, highlight, and accent. Use hue and saturation shifts intentionally instead of only changing brightness.

## Pixel clusters

- Group pixels into purposeful shapes.
- Avoid isolated noise pixels unless they communicate a material detail.
- Keep edge patterns consistent with the geometry.
- Use contrast to direct attention toward the face, silhouette, or functional feature.
- Check the asset at actual gameplay scale.

## Lighting

Choose a consistent lighting convention for painted shading. Do not paint strong highlights on every face. Distinguish painted shading from actual runtime lighting.

## Texture review checklist

- Does the material read correctly?
- Are important details visible at native size?
- Are there accidental transparent pixels?
- Are edges crisp where intended?
- Are there visible seams?
- Does the palette work against likely game backgrounds?
- Does animation reveal unfinished areas?
