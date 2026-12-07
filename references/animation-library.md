# Animation Set Design

Choose only states appropriate to the asset and target runtime.

## Common states

- `idle`: breathing, balance shifts, small head or tail movement
- `walk`: deliberate locomotion cycle
- `run`: faster, more forceful gait; do not merely speed up walk
- `attack`: preparation, strike, impact, recovery
- `hurt`: short readable reaction
- `death`: controlled collapse or stylized defeat
- `jump`: crouch/anticipation, launch, airborne pose
- `fall`: airborne motion distinct from jump launch
- `land`: impact and recovery
- `fly`: wing cycle and body stabilization
- `glide`: reduced wing movement and aerodynamic pose
- `takeoff`: transition from ground to air
- `look`: controlled head or body orientation

## Creature notes

- **Dragon:** coordinate torso, neck, head, wings, tail, and legs; avoid synchronized robotic motion.
- **Wolf:** use quadruped gait, head stabilization, tail response, and weight shifts.
- **Bird:** coordinate wings, body pitch, tail, and leg tuck.
- **Insect:** establish a consistent leg-pair pattern and antenna response.
- **Boss:** prioritize readable telegraphs, clear attack silhouettes, and recovery windows.

## Naming and documentation

Use stable, descriptive names. Document duration, loop intent, target format, and any runtime controller assumptions. Do not imply that naming alone activates an animation in-game.
