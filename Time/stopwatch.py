# stopwatch.py
"""
Stopwatch module. Import-only module.
Usage:
    from stopwatch import Stopwatch
    sw = Stopwatch()
    sw.start()
    ...
    print(sw.elapsed())
    sw.stop()
"""

import time


class Stopwatch:
    """A stopwatch with pause and reset support."""

    def __init__(self):
        self._start_time = None
        self._elapsed = 0.0
        self._running = False

    def start(self):
        """Start or resume the stopwatch."""
        if not self._running:
            self._start_time = time.perf_counter()
            self._running = True

    def stop(self):
        """Stop the stopwatch (pause)."""
        if self._running:
            self._elapsed += time.perf_counter() - self._start_time
            self._running = False

    def reset(self):
        """Reset the elapsed time to zero."""
        self._start_time = None
        self._elapsed = 0.0
        self._running = False

    def elapsed(self):
        """Return the elapsed time in seconds."""
        if self._running:
            return self._elapsed + (time.perf_counter() - self._start_time)
        return self._elapsed

    def elapsed_str(self):
        """Return the time in HH:MM:SS.mmm format."""
        total = self.elapsed()
        h = int(total // 3600)
        m = int((total % 3600) // 60)
        s = int(total % 60)
        ms = int((total - int(total)) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"

    @property
    def running(self):
        return self._running

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *args):
        self.stop()