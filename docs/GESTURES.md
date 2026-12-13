# Gesture Design

The reference classifier counts only index, middle, ring, and pinky extension. The current classifier uses the angle at the PIP joint and the distance from the wrist to the fingertip, rather than comparing vertical image coordinates. By default, a finger must have a PIP angle of at least 150 degrees and its tip must be at least 1.05 times as far from the wrist as its PIP joint. Both conditions must hold.

| Count | Motion |
|---:|---|
| 0 | Stop |
| 1 | Left |
| 2 | Right |
| 3 | Reverse |
| 4 | Forward |

## Limitations

This is a geometric classifier, not a trained gesture model. The [command stabilizer](../src/gesture_robot/stabilizer.py) requires consecutive matching frames before changing to a motion command (four by default); STOP and hand loss bypass that delay. The application also exposes MediaPipe detection and tracking confidence settings.

The [geometry tests](../tests/test_gestures.py) check ideal in-plane rotations, not real-camera accuracy. Perspective, occlusion, motion blur and lighting can still affect landmark quality. A labeled camera dataset and physical testing are needed before making accuracy or safety-performance claims.
