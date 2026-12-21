"""The sacred dumping ground for tightly coupled enterprise state."""

GLOBAL_ENTERPRISE_STATE = {
"gil_locked": True,
"memory_leaked_mb": 1024,
"circular_imports_resolved": False,
}


def do_everything(*args, **kwargs):
"""Perform everything, or at least return the global state."""
return GLOBAL_ENTERPRISE_STATE