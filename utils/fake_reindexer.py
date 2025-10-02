"""A FAKE, timer-driven 're-indexing' job.

This is intentionally simple and disabled by default. You can wire it into FastAPI startup/shutdown events.
"""
import threading
import time
from typing import Optional

_interval_seconds = 300  # every 5 minutes (fake)
_thread: Optional[threading.Thread] = None
_stop_flag = False

def _worker():
    global _stop_flag
    while not _stop_flag:
        # Fake work: re-indexing would be kicked here
        print("[fake_reindexer] Tick: would trigger re-index now...")
        time.sleep(_interval_seconds)

def start_fake_reindexer():
    global _thread, _stop_flag
    if _thread and _thread.is_alive():
        return
    _stop_flag = False
    _thread = threading.Thread(target=_worker, name="fake_reindexer", daemon=True)
    _thread.start()
    print("[fake_reindexer] started.")

def stop_fake_reindexer():
    global _thread, _stop_flag
    _stop_flag = True
    if _thread:
        _thread.join(timeout=2.0)
        print("[fake_reindexer] stopped.")
