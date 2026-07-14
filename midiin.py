# -*- coding: utf-8 -*-
"""MIDI input via pygame.midi. Works with ANY MIDI controller.
pygame.midi is NOT thread-safe -> every pygame.midi call goes through LOCK,
shared with padlight (the light show) so input + LED output never race."""
import threading
import pygame.midi as pm

NOTE_ON, NOTE_OFF, CC, PITCH, OTHER = "note_on", "note_off", "cc", "pitch", "other"

# One global lock for ALL pygame.midi access across the whole app.
LOCK = threading.RLock()
_inited = False

def _ensure_init():
    global _inited
    with LOCK:
        if not _inited:
            pm.init()
            _inited = True

def list_inputs():
    _ensure_init()
    out = []
    with LOCK:
        for i in range(pm.get_count()):
            interf, name, is_in, is_out, opened = pm.get_device_info(i)
            if is_in:
                out.append((i, name.decode(errors="replace")))
    return out

def find_input(substr):
    substr = (substr or "").lower()
    for i, name in list_inputs():
        if substr and substr in name.lower():
            return i
    return None

class MidiInput:
    def __init__(self, index):
        _ensure_init()
        self.index = index
        with LOCK:
            self.dev = pm.Input(index)

    def poll(self):
        evs = []
        with LOCK:
            if not self.dev.poll():
                return evs
            packets = self.dev.read(64)
        for packet in packets:
            data, _ts = packet
            status, d1, d2, _d3 = data
            typ = status & 0xF0
            ch = status & 0x0F
            if typ == 0x90:
                kind = NOTE_OFF if d2 == 0 else NOTE_ON
                evs.append(dict(type=kind, ch=ch, d1=d1, d2=d2, raw=data))
            elif typ == 0x80:
                evs.append(dict(type=NOTE_OFF, ch=ch, d1=d1, d2=d2, raw=data))
            elif typ == 0xB0:
                evs.append(dict(type=CC, ch=ch, d1=d1, d2=d2, raw=data))
            elif typ == 0xE0:
                evs.append(dict(type=PITCH, ch=ch, d1=d1, d2=d2, raw=data))
            else:
                evs.append(dict(type=OTHER, ch=ch, d1=d1, d2=d2, raw=data))
        return evs

    def close(self):
        with LOCK:
            try:
                self.dev.close()
            except Exception:
                pass


def binding_id(ev):
    t = ev["type"]
    if t in (NOTE_ON, NOTE_OFF):
        return f"n{ev['ch']}:{ev['d1']}"
    if t == CC:
        return f"c{ev['ch']}:{ev['d1']}"
    if t == PITCH:
        return f"pitch{ev['ch']}"
    return f"o{ev['ch']}:{ev['d1']}"
