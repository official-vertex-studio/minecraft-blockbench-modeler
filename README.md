# Minecraft Blockbench Modeler

**A Claude Skill for Minecraft 3D modeling, texturing, UV mapping, rigging, animation, and asset integration.**

Minecraft Blockbench Modeler helps Claude approach Minecraft assets as both a technical artist and a format-aware developer. It focuses on editable source projects, intentional pixel-art textures, clean rigs, readable animation, and honest validation.

## Features

- Blockbench and `.bbmodel` project workflows
- Minecraft-oriented geometry and asset design
- Pixel-art texture direction and material definition
- UV mapping, atlas planning, seam and distortion checks
- Bone hierarchy, pivots, keyframes, and animation principles
- Creature animation sets and secondary motion
- Version-aware guidance for ModelEngine, Oraxen, and ItemsAdder
- Lightweight static validation scripts
- Evaluation prompts for repeatable skill testing

## Installation

### Claude.ai

1. Download this repository as a ZIP using **Code → Download ZIP**.
2. In Claude, open **Customize → Skills** (the exact menu may vary by product version).
3. Choose the option to upload a Skill.
4. Upload the ZIP containing `SKILL.md` at its root.
5. Enable the Skill.

### Claude Code — personal installation

Clone the repository into Claude Code's personal Skills directory:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/YOUR-USERNAME/minecraft-blockbench-modeler.git \
  ~/.claude/skills/minecraft-blockbench-modeler
```

Restart or reopen Claude Code if the Skill is not detected.

### Claude Code — project installation

For a project-specific Skill, place or clone this folder under:

```text
your-project/.claude/skills/minecraft-blockbench-modeler/
```

## Repository structure

```text
.
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── references/
├── scripts/
└── evals/
```

## Recommended workflow

1. Tell Claude the Minecraft edition/version and target plugin/version.
2. Provide reference images or a clear visual brief.
3. Ask for the editable `.bbmodel` source and textures.
4. Specify required animation states and expected runtime.
5. Ask Claude to run static validators.
6. Open the source in Blockbench and inspect the model, UVs, and animations.
7. Test the exported asset in the actual Minecraft/plugin environment.

## Important compatibility note

A `.bbmodel` project is an editable Blockbench project, not a universal Minecraft runtime format. Java vanilla, Bedrock, resource-pack models, ModelEngine, Oraxen, and ItemsAdder can require different export formats, folder layouts, metadata, and animation systems. Always select and verify the exact target.

## Validation scripts

Run from the repository root:

```bash
python3 scripts/validate_bbmodel.py path/to/model.bbmodel
python3 scripts/validate_texture.py path/to/texture.png
python3 scripts/validate_animations.py path/to/model.bbmodel
```

These are conservative static checks. They do not replace opening the project in Blockbench or testing it in-game.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please include reproducible examples and identify the Minecraft/plugin version when reporting compatibility issues.

## License

MIT. See [LICENSE](LICENSE).
