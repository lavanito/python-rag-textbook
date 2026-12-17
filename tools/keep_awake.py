"""Keep a Windows laptop from going to sleep while a long run is on.

Used by tools/run_plain_rag.py and tools/run_long_context.py. Windows is asked
not to sleep for as long as the program runs; no setting of the laptop is
changed, and the request ends with the program. Closing the lid, or choosing
Sleep, still puts the laptop to sleep. On other systems nothing is done.
"""

import sys

ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001


def keep_awake():
    """Ask Windows not to sleep until this program ends. Returns True where the request was accepted."""
    if sys.platform != "win32":
        return False
    import ctypes
    return bool(ctypes.windll.kernel32.SetThreadExecutionState(ctypes.c_uint(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)))
