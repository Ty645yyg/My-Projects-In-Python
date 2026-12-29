# timer.py
"""
Countdown timer module. Import-only module.
Usage:
    from timer import Timer
    t = Timer(10)
    t.start()
    while not t.finished:
        print(t.remaining_str())
        time.sleep(1)
"""

import time
import threading


class Timer:
    """A countdown timer with pause, reset, and callback support."""

    def __init__(self, seconds, on_finish=None):
        if seconds < 0:
            raise ValueError("seconds must be >= 0")
        self._total = float(seconds)
        self._remaining = float(seconds)
        self._start_time = None
        self._running = False
        self._finished = False
        self._lock = threading.Lock()
        self._on_finish = on_finish
        self._thread = None

    def start(self):
        """Start or resume the countdown."""
        with self._lock:
            if self._running or self._finished:
                return
            self._start_time = time.perf_counter()
            self._running = True
            self._thread = threading.Thread(target=self._run, daemon=True)
            self._thread.start()

    def _run(self):
        with self._lock:
            target = self._start_time + self._remaining
        while True:
            with self._lock:
                if not self._running:
                    return
                now = time.perf_counter()
                if now >= target:
                    self._remaining = 0.0
                    self._running = False
                    self._finished = True
                    cb = self._on_finish
                    break
            time.sleep(0.01)
        if cb:
            cb()

    def pause(self):
        """Pause the countdown."""
        with self._lock:
            if self._running:
                self._remaining -= time.perf_counter() - self._start_time
                if self._remaining < 0:
                    self._remaining = 0.0
                self._running = False

    def reset(self, seconds=None):
        """Reset the timer, optionally setting a new duration."""
        with self._lock:
            if seconds is not None:
                self._total = float(seconds)
            self._remaining = self._total
            self._running = False
            self._finished = False

    def remaining(self):
        """Return the remaining time in seconds."""
        with self._lock:
            if self._running:
                r = self._remaining - (time.perf_counter() - self._start_time)
                return max(0.0, r)
            return self._remaining

    def remaining_str(self):
        """Return the remaining time in MM:SS.mmm format."""
        total = self.remaining()
        m = int(total // 60)
        s = int(total % 60)
        ms = int((total - int(total)) * 1000)
        return f"{m:02d}:{s:02d}.{ms:03d}"

    @property
    def finished(self):
        with self._lock:
            return self._finished

    @property
    def running(self):
        with self._lock:
            return self._running

    def wait(self):
        """Block until the timer finishes."""
        while not self.finished:
            time.sleep(0.01)