# Animation Principles for Minecraft Assets

Adapt classic animation principles to Minecraft's low-poly silhouettes and limited geometry.

## Core principles

- **Anticipation:** prepare the viewer for an action.
- **Timing and spacing:** communicate weight, speed, and intent.
- **Follow-through:** let appendages continue after the main body stops.
- **Overlapping action:** body parts do not all start and stop together.
- **Arcs:** organic motion often follows curved paths.
- **Secondary action:** support the main action without competing with it.
- **Staging:** make the pose and action readable.
- **Exaggeration:** clarify motion without destroying the character's proportions.

## Action structure

For an attack or large movement, consider:
1. Preparation
2. Anticipation
3. Main action
4. Impact
5. Follow-through
6. Recovery

Not every action needs every stage. Keep the action readable and appropriately timed.

## Creature-specific motion

A quadruped, bird, dragon, insect, aquatic creature, and humanoid require different gait logic. Research the anatomy and intended locomotion rather than reusing a humanoid cycle.

## Loop design

A loop should return to a compatible pose and transform state. Inspect rotational continuity, position drift, scale drift, and secondary motion at the loop boundary.
