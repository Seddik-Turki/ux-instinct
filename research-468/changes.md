### Check wheel modifiers separately

On a focused inspection surface, compare an ordinary wheel event with Ctrl+wheel and Command+wheel. Unless the brief assigns a specific binding, ignore modified events before canceling browser defaults or changing the camera. Preserve browser magnification and pinch gestures. Also check the page outside the viewer. Do not assume browser zoom actually occurred merely because an event was left alone. Test with physical devices when possible.

Keep an active object drag separate. If the page moves under the pointer, recompute the grip or cancel cleanly. Verify this even if the camera handler correctly ignores the wheel during manipulation.
