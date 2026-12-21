import time


class SurfaceFlinger:
"""Composites Android layers at a cinematic 0.4 FPS."""

def composite_frame(self, frame_id: int) -> str:
time.sleep(0.1)

return (
f"Frame #{frame_id} composited "
"via pure Python nested loops"
)