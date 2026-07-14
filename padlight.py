# -*- coding: utf-8 -*-
"""MiniLab 3 pad RGB control via Arturia-mode SysEx.
Format (confirmed working):  F0 00 20 6B 7F 42 02 01 16 <0x04+pad> R G B F7
  0x04..0x0B = temporary colors for pads 1-8 (realtime, non-persistent).
Values R/G/B are 0..127."""
import pygame.midi as pm
from midiin import LOCK, _ensure_init

HDR  = [0xF0, 0x00, 0x20, 0x6B, 0x7F, 0x42]
MODE = [0x02, 0x01, 0x16]   # Arturia mode
BASE = 0x04                 # temporary pad colors, pad 0..7

def _clip(v): return 0 if v < 0 else (127 if v > 127 else int(v))

class Pads:
    def __init__(self):
        _ensure_init()
        self.out = None
        idx = self._find()
        if idx is not None:
            with LOCK:
                self.out = pm.Output(idx)

    @staticmethod
    def _find():
        with LOCK:
            n = pm.get_count()
            for want_exact in (True, False):
                for i in range(n):
                    _i, name, is_in, is_out, _o = pm.get_device_info(i)
                    nm = name.decode(errors="replace").lower()
                    if not is_out:
                        continue
                    if want_exact and nm == "minilab3 midi":
                        return i
                    if not want_exact and "minilab" in nm and "thru" not in nm:
                        return i
        return None

    @property
    def ok(self):
        return self.out is not None

    def set(self, i, r, g, b):
        if self.out is None or not (0 <= i < 8):
            return
        with LOCK:
            try:
                self.out.write_sys_ex(0, HDR + MODE + [BASE + i, _clip(r), _clip(g), _clip(b), 0xF7])
            except Exception:
                pass

    def set_all(self, cols):
        for i, (r, g, b) in enumerate(cols[:8]):
            self.set(i, r, g, b)

    def clear(self):
        for i in range(8):
            self.set(i, 0, 0, 0)

    def close(self):
        if self.out is not None:
            try:
                self.clear()
                with LOCK:
                    self.out.close()
            except Exception:
                pass
            self.out = None


if __name__ == "__main__":
    import time, colorsys
    p = Pads()
    print("pads found:", p.ok)
    # bright rainbow sweep to confirm vividness
    for t in range(60):
        cols = []
        for i in range(8):
            h = ((i / 8.0) + t * 0.02) % 1.0
            r, g, b = colorsys.hsv_to_rgb(h, 1, 1)
            cols.append((r * 127, g * 127, min(127, b * 127 * 1.3)))  # boost blue
        p.set_all(cols)
        time.sleep(0.05)
    p.close()
    print("done (pads cleared)")
