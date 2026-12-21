from .bionic import translate_syscall
from .surfaceflinger import SurfaceFlinger


class AndroidEnvironment:
"""A highly questionable Android environment."""

def __init__(self):
self.flinger = SurfaceFlinger()
self.futex_impl = translate_syscall("SYS_futex")