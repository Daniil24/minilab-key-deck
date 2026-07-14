# -*- coding: utf-8 -*-
"""Mapping engine: MIDI control -> keyboard key(s).

A binding maps a control id (from midiin.binding_id) to an action:
    {"mode": "hold" | "tap", "key": "g"}          # single key
    {"mode": "hold" | "tap", "key": "ctrl+shift+g"}  # combo
    optional: "vel_min": 1   (ignore note-on below this velocity)

- hold: key goes DOWN on note-on and is released on note-off
        (needed for sustained notes, e.g. Fortnite Festival).
- tap:  quick down+up on note-on; note-off ignored (menus / strums).
CC controls act as buttons: value >= 64 = "on" (note-on), < 64 = "off".
"""
import json, os
import keyinject as K
import midiin


class Mapper:
    def __init__(self, config=None):
        self.bindings = {}          # id -> action dict
        self.device = "Minilab3 MIDI"
        self.enabled = True
        self._held = {}             # id -> key spec currently held down
        self._cc_last = {}          # id -> last value (for knob/fader direction)
        self.last_event = None      # for MIDI-learn / UI feedback
        if config:
            self.load_dict(config)

    # ---------- config ----------
    def load_dict(self, cfg):
        self.bindings = dict(cfg.get("bindings", {}))
        self.device = cfg.get("device", self.device)
        self.enabled = cfg.get("enabled", True)

    def to_dict(self):
        return {"device": self.device, "enabled": self.enabled, "bindings": self.bindings}

    def load_file(self, path):
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                self.load_dict(json.load(f))
        return self

    def save_file(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)

    def bind(self, cid, key, mode="hold", vel_min=1):
        self.bindings[cid] = {"key": key, "mode": mode, "vel_min": vel_min}

    def unbind(self, cid):
        self.bindings.pop(cid, None)

    # ---------- runtime ----------
    @staticmethod
    def _resolve(action, vel):
        """Pick (key, mode) for a note-on, honoring velocity zones if present."""
        zones = action.get("zones")
        if zones:
            chosen = None
            for z in sorted(zones, key=lambda x: x.get("vmax", 127)):
                if vel <= z.get("vmax", 127):
                    chosen = z; break
            if chosen is None:
                chosen = max(zones, key=lambda x: x.get("vmax", 127))
            return chosen.get("key", ""), chosen.get("mode", "hold")
        return action.get("key", ""), action.get("mode", "hold")

    def _on(self, cid, action, vel=127):
        key, mode = self._resolve(action, vel)
        if not key:
            return
        if mode == "tap":
            K.tap_combo(key)
        else:
            if cid in self._held:            # safety: release a stuck prior press
                K.release_combo(self._held[cid])
            K.press_combo(key)
            self._held[cid] = key

    def _off(self, cid):
        spec = self._held.pop(cid, None)
        if spec:
            K.release_combo(spec)

    def _continuous(self, cid, action, value):
        """Knob/fader/pitch: turn direction -> wheel / volume / up-down keys."""
        last = self._cc_last.get(cid)
        self._cc_last[cid] = value
        if last is None or value == last:
            return
        d = 1 if value > last else -1
        m = action.get("cc")
        if m == "wheel":
            K.mouse_wheel(d)
        elif m == "volume":
            K.volume(d)
        elif m == "keys":
            key = action.get("up") if d > 0 else action.get("down")
            if key:
                K.tap_combo(key)

    def handle(self, ev):
        """Process one normalized midiin event. Returns the binding id."""
        cid = midiin.binding_id(ev)
        self.last_event = (cid, ev)
        if not self.enabled:
            return cid
        action = self.bindings.get(cid)
        t = ev["type"]

        # translate event into on/off intent
        if t == midiin.NOTE_ON:
            if action is not None and ev["d2"] >= action.get("vel_min", 1):
                self._on(cid, action, ev["d2"])
            return cid
        if t == midiin.NOTE_OFF:
            self._off(cid)
            return cid
        if t == midiin.CC and action is not None:
            if "cc" in action:
                self._continuous(cid, action, ev["d2"])
            elif ev["d2"] >= 64:
                self._on(cid, action, ev["d2"])
            else:
                self._off(cid)
            return cid
        if t == midiin.PITCH and action is not None and "cc" in action:
            self._continuous(cid, action, ev["d1"] | (ev["d2"] << 7))
            return cid
        return cid

    def release_all(self):
        for cid in list(self._held):
            self._off(cid)


def run(mapper, device=None, on_event=None, stop=lambda: False):
    """Blocking run loop. `stop()` -> True to exit. `on_event(cid, ev)` for UI."""
    import time
    dev_name = device or mapper.device
    idx = midiin.find_input(dev_name)
    if idx is None:
        raise RuntimeError(f"MIDI device not found: {dev_name!r}")
    inp = midiin.MidiInput(idx)
    try:
        while not stop():
            for ev in inp.poll():
                cid = mapper.handle(ev)
                if on_event:
                    on_event(cid, ev)
            time.sleep(0.001)
    finally:
        mapper.release_all()
        inp.close()
