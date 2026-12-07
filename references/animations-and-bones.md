# Rigging and Animation Engineering

## Rig design

Build the hierarchy around anatomy and intended movement. A bone should exist because it needs independent transform control, not merely because a cube exists.

Example:

```text
root
└── body
    ├── head
    │   └── jaw
    ├── left_arm
    ├── right_arm
    ├── left_leg
    ├── right_leg
    └── tail
```

This is illustrative, not a universal rig.

## Pivots

Place pivots at joints: shoulder, elbow, wrist, hip, knee, ankle, neck, jaw hinge, tail base, and wing roots as appropriate. Test rotation early; incorrect pivots are expensive to repair after animation.

## Channels

Use rotation for joint motion, position for translation such as bobbing or recoil, and scale only when supported and visually justified. Avoid zero/negative scale unless the target explicitly supports the intended result.

## Keyframe workflow

1. Define the action and duration.
2. Create readable key poses.
3. Add breakdowns and in-betweens.
4. Set interpolation supported by the target.
5. Add secondary motion.
6. Inspect loops and transitions.
7. Test in the target runtime.

## Animation quality

Watch for foot sliding, clipping, axis flips, unexpected scale, transform drift, snapping, and exposed untextured surfaces. Check both the start/end boundary and repeated playback.

## Runtime caveat

Blockbench preview behavior, exported animation data, and runtime playback are separate concerns. Verify target-specific channels, interpolation, naming, and controller behavior from the exact version's documentation.
