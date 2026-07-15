# -*- coding: utf-8 -*-
"""MiniLab Key Deck — GUI app.
Maps any MIDI controller (Arturia MiniLab 3 first-class) to keyboard keys for
rhythm games (Fortnite Festival etc.), with an always-on audio-reactive light
show on the MiniLab pads. Web UI (pywebview) + Python engine, one process."""
import os, sys, json, time, threading, traceback

# Kill WebView2 black-bar/smear compositing artifacts (software render is fine for this UI)
os.environ["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = (
    "--disable-gpu --disable-gpu-compositing "
    "--disable-features=msWebView2EnableDraggableRegions")

import webview
import midiin, engine
import keyinject as K
import padshow
from i18n import STRINGS, LANGS

VERSION = "1.1"
GITHUB_REPO = "Daniil24/minilab-key-deck"
TON_ADDRESS = "UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB"
TON_LINK = "https://app.tonkeeper.com/transfer/" + TON_ADDRESS

# RES = read-only app resources (web/); DATA = user data (profiles/, settings) that
# must persist across versions. When bundled by PyInstaller they live in different places.
_FROZEN = getattr(sys, "frozen", False)
RES = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
if _FROZEN:
    DATA = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "MiniLab Key Deck")
else:
    DATA = os.path.dirname(os.path.abspath(__file__))
os.makedirs(DATA, exist_ok=True)

BASE = RES    # web UI lives with the resources
PROFILES_DIR = os.path.join(DATA, "profiles")
SETTINGS = os.path.join(DATA, "settings.json")
os.makedirs(PROFILES_DIR, exist_ok=True)

WIN = None    # webview window (module global; not on the JS-api object)
TRAY = None   # pystray icon

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
def note_name(cid):
    if cid.startswith("n"):
        _c, n = cid[1:].split(":"); n = int(n)
        return f"{NOTES[n % 12]}{n // 12 - 1}"
    if cid.startswith("c"):
        return "CC " + cid[1:].split(":")[1]
    return cid


# ready-made game layouts (MiniLab keys 60/62/64/65/67/69 + pads 36-43)
def _lanes(keys, pads, extra=None):
    d = {}
    kn = [60, 62, 64, 65, 67, 69]
    pn = [36, 37, 38, 39, 40, 41]
    for i, (k, m) in enumerate(keys):
        d[f"n0:{kn[i]}"] = (k, m)
    for i, (k, m) in enumerate(pads):
        d[f"n9:{pn[i]}"] = (k, m)
    if extra:
        d.update(extra)
    return d

PRESETS = {
    "Fortnite Festival (5 линий)": _lanes(
        [("d","hold"),("f","hold"),("j","hold"),("k","hold"),("l","hold"),("space","tap")],
        [("d","hold"),("f","hold"),("j","hold"),("k","hold"),("l","hold")],
        {"n9:43": ("space","tap")}),
    "Fortnite Festival (4 линии)": _lanes(
        [("d","hold"),("f","hold"),("j","hold"),("k","hold"),("space","tap")],
        [("d","hold"),("f","hold"),("j","hold"),("k","hold")],
        {"n9:43": ("space","tap")}),
    "osu! mania (4K)": _lanes(
        [("d","hold"),("f","hold"),("j","hold"),("k","hold")],
        [("d","hold"),("f","hold"),("j","hold"),("k","hold")]),
    "osu! (Z-X)": {"n0:60":("z","tap"),"n0:62":("x","tap"),"n9:36":("z","tap"),"n9:37":("x","tap")},
    "osu! mania (7K)": {
        "n0:60":("s","hold"),"n0:62":("d","hold"),"n0:64":("f","hold"),"n0:65":("space","hold"),
        "n0:67":("j","hold"),"n0:69":("k","hold"),"n0:71":("l","hold"),
        "n9:36":("s","hold"),"n9:37":("d","hold"),"n9:38":("f","hold"),"n9:39":("space","hold"),
        "n9:40":("j","hold"),"n9:41":("k","hold"),"n9:42":("l","hold")},
    "Muse Dash (D-F / J-K)": _lanes(
        [("d","hold"),("f","hold"),("j","hold"),("k","hold")],
        [("d","hold"),("f","hold"),("j","hold"),("k","hold")]),
    "Piano Tiles (4K)": _lanes(
        [("d","tap"),("f","tap"),("j","tap"),("k","tap")],
        [("d","tap"),("f","tap"),("j","tap"),("k","tap")]),
    "Geometry Dash (пробел)": {
        "n0:60":("space","tap"),"n0:62":("space","tap"),"n0:64":("space","tap"),
        "n9:36":("space","tap"),"n9:37":("space","tap"),"n9:38":("space","tap")},
    "Clone Hero (5 ладов)": _lanes(
        [("a","hold"),("s","hold"),("d","hold"),("f","hold"),("g","hold"),("space","tap")],
        [("a","hold"),("s","hold"),("d","hold"),("f","hold"),("g","hold")],
        {"n9:43": ("space","tap")}),
}


def _read_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def _write_json(path, data):
    # atomic + durable: write a temp file, fsync, then replace -> survives crash/power loss
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception:
            pass


class App:
    def __init__(self):
        self.settings = _read_json(SETTINGS, {})
        self.lang = self.settings.get("lang", "ru")
        self.device = self.settings.get("device", "Minilab3 MIDI")
        self.active_profile = self.settings.get("active", "")
        self.tutorial_seen = bool(self.settings.get("tutorial_seen"))
        self.mapping_enabled = False
        self.lights_on = False
        self.connected = False
        self.learn_mode = False
        self.learned = None

        self.mapper = engine.Mapper()
        self.mapper.device = self.device
        self._lock = threading.Lock()
        self._active = set()      # cids currently held
        self._hits = {}           # cid -> monotonic ts of last hit
        self.device_list = []     # cached MIDI input names (UI never calls pygame)
        self._oct_base = 60       # low note of the active 25-key window (inferred)
        self._oct_recent = []     # (ts, note) of recent keyboard notes
        self._scan_devices()

        self._seed_profiles()
        self._load_profile(self.active_profile)

        self._stop = False
        self._quit_requested = False
        self._update = None        # {version, url} if a newer release exists
        self._tray_notified = False
        self._min_msg = STRINGS.get(self.lang, STRINGS["ru"]).get("tray_min", "")

    # ---------------- profiles ----------------
    def _seed_profiles(self):
        # drop the old single auto-seed profile (superseded by the ready-made list)
        legacy = os.path.join(PROFILES_DIR, "Fortnite Festival.json")
        if os.path.exists(legacy):
            try: os.remove(legacy)
            except Exception: pass
        # ensure every ready-made game profile exists (don't overwrite user edits)
        for name, tmpl in PRESETS.items():
            p = self._profile_path(name)
            if not os.path.exists(p):
                binds = {cid: {"key": k, "mode": m, "vel_min": 1} for cid, (k, m) in tmpl.items()}
                _write_json(p, {"bindings": binds})
        names = self._profile_names()
        if self.active_profile not in names:
            default = "Fortnite Festival (5 линий)"
            self.active_profile = default if default in names else (names[0] if names else "")

    def _profile_names(self):
        return sorted(os.path.splitext(f)[0] for f in os.listdir(PROFILES_DIR) if f.endswith(".json"))

    @staticmethod
    def _safe_name(name):
        import re
        return re.sub(r'[<>:"/\\|?*]', "-", (name or "").strip()).strip() or "profile"

    def _profile_path(self, name):
        return os.path.join(PROFILES_DIR, self._safe_name(name) + ".json")

    def _load_profile(self, name):
        data = _read_json(self._profile_path(name), {"bindings": {}})
        with self._lock:
            self.mapper.bindings = dict(data.get("bindings", {}))
        self.active_profile = name

    def _save_profile(self):
        _write_json(self._profile_path(self.active_profile), {"bindings": self.mapper.bindings})

    def _save_settings(self):
        _write_json(SETTINGS, {"lang": self.lang, "device": self.device,
                               "active": self.active_profile, "lights": self.lights_on,
                               "tutorial_seen": self.tutorial_seen})

    def set_tutorial_seen(self, v=True):
        self.tutorial_seen = bool(v); self._save_settings(); return True

    def open_url(self, url):
        try:
            import webbrowser; webbrowser.open(url)
        except Exception:
            pass
        return True

    def request_quit(self):
        # show the window and let the UI play the closing animation, then do_exit()
        self._quit_requested = True
        _show_window()
        return True

    def do_exit(self):
        self._stop = True
        try: self.mapper.release_all()
        except Exception: pass
        os._exit(0)

    # ---------------- midi worker ----------------
    HIDE_PORTS = ("thru", "mcu", "hui", "alv", "din")

    def _scan_devices(self):
        try:
            names = [nm for _i, nm in midiin.list_inputs()]
            vis = [n for n in names if not any(h in n.lower() for h in self.HIDE_PORTS)]
            self.device_list = vis or names
            # "connected" = the chosen device is present (does NOT open the port)
            self.connected = any(self.device.lower() in n.lower() or n.lower() in self.device.lower()
                                 for n in self.device_list) if self.device else bool(self.device_list)
        except Exception:
            pass

    @staticmethod
    def _same_dev(a, b):
        a, b = (a or "").lower(), (b or "").lower()
        return bool(a) and bool(b) and (a in b or b in a)

    def _worker(self):
        # pygame.midi CANNOT reopen a closed port -> open the input ONCE (on first
        # need) and keep it open. Port stays free until mapping/learn is first used.
        inp = None
        open_name = None
        last_scan = 0.0
        while not self._stop:
            try:
                if time.time() - last_scan > 1.0:
                    self._scan_devices(); last_scan = time.time()
                # open the input as soon as the app runs (needed for live
                # highlight + octave detection); injection stays gated by mapping.
                if inp is None:
                    want = midiin.find_input(self.device)
                    if want is None:
                        for i, nm in midiin.list_inputs():
                            if not any(h in nm.lower() for h in self.HIDE_PORTS):
                                want = i; break
                    if want is None:
                        time.sleep(0.4); continue
                    inp = midiin.MidiInput(want); open_name = self.device
                elif not self._same_dev(self.device, open_name):
                    # user picked a different controller -> switch (best-effort)
                    w = midiin.find_input(self.device)
                    if w is not None:
                        try:
                            newinp = midiin.MidiInput(w)
                            try: inp.close()
                            except Exception: pass
                            inp = newinp
                        except Exception:
                            pass
                    open_name = self.device
                for ev in inp.poll():
                    self._on_event(ev)
                time.sleep(0.001)
            except Exception:
                time.sleep(0.2)
        if inp:
            try:
                self.mapper.release_all(); inp.close()
            except Exception:
                pass

    def _on_event(self, ev):
        t = ev["type"]; cid = midiin.binding_id(ev)
        now = time.monotonic()
        if t == midiin.NOTE_ON and ev["d2"] > 0:
            with self._lock:
                self._active.add(cid); self._hits[cid] = now
            # infer the active octave window from keyboard (ch0) notes
            if ev["ch"] == 0:
                self._oct_recent.append((now, ev["d1"]))
                self._oct_recent = [(ts, n) for ts, n in self._oct_recent if now - ts < 4.0]
                lo = min(n for _ts, n in self._oct_recent)
                self._oct_base = max(12, min(96, (lo // 12) * 12))
        elif t == midiin.NOTE_OFF or (t == midiin.NOTE_ON and ev["d2"] == 0):
            with self._lock:
                self._active.discard(cid)
        # learn mode: capture the control (note, knob/fader CC, or pitch), don't inject
        if self.learn_mode and ((t == midiin.NOTE_ON and ev["d2"] > 0)
                                or t == midiin.CC or t == midiin.PITCH):
            self.learned = cid; self.learn_mode = False
            return
        if self.mapping_enabled:
            try:
                self.mapper.handle(ev)
            except Exception:
                pass

    # ---------------- light show ----------------
    def _lights_worker(self):
        # one persistent thread; opens/holds the pad output only while lights_on
        padshow.run(active=lambda: self.lights_on, stop=lambda: self._stop)

    @staticmethod
    def _newer(a, b):
        def parse(s):
            out = []
            for part in str(s).split("."):
                num = ""
                for ch in part:
                    if ch.isdigit():
                        num += ch
                    else:
                        break
                out.append(int(num) if num else 0)
            return out
        pa, pb = parse(a), parse(b)
        n = max(len(pa), len(pb)); pa += [0] * (n - len(pa)); pb += [0] * (n - len(pb))
        return pa > pb

    def _check_update(self):
        try:
            import urllib.request
            url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
            req = urllib.request.Request(url, headers={"User-Agent": "MiniLabKeyDeck"})
            with urllib.request.urlopen(req, timeout=8) as r:
                data = json.loads(r.read().decode("utf-8"))
            tag = (data.get("tag_name") or "").lstrip("vV")
            if tag and self._newer(tag, VERSION):
                self._update = {"version": tag,
                                "url": data.get("html_url") or f"https://github.com/{GITHUB_REPO}/releases/latest"}
        except Exception:
            pass

    def _hotkey_worker(self):
        # global hotkey Ctrl+Alt+M toggles mapping, even when unfocused/minimized
        import ctypes
        from ctypes import wintypes
        user32 = ctypes.windll.user32
        MOD_ALT, MOD_CONTROL, WM_HOTKEY, VK_M = 0x0001, 0x0002, 0x0312, 0x4D
        if not user32.RegisterHotKey(None, 1, MOD_CONTROL | MOD_ALT | 0x4000, VK_M):
            return
        msg = wintypes.MSG()
        while not self._stop:
            r = user32.GetMessageW(ctypes.byref(msg), None, 0, 0)
            if r in (0, -1):
                break
            if msg.message == WM_HOTKEY:
                self.mapping_enabled = not self.mapping_enabled
                if not self.mapping_enabled:
                    try: self.mapper.release_all()
                    except Exception: pass

    # ================= JS API =================
    def meta(self):
        return {
            "lang": self.lang, "langs": LANGS, "s": STRINGS.get(self.lang, STRINGS["ru"]),
            "device": self.device, "devices": self.device_list,
            "profiles": self._profile_names(), "active": self.active_profile,
            "bindings": self.mapper.bindings,
            "keys": list(range(12, 121)),         # wide range so any MiniLab octave shift is covered
            "pads": list(range(36, 52)),          # up to 16 pads (MiniLab uses 8, KeyLab 16)
            "running": self.mapping_enabled, "lights": self.lights_on,
            "tutorial_seen": self.tutorial_seen,
            "presets": list(PRESETS.keys()),
            "version": VERSION, "ton_address": TON_ADDRESS, "ton_link": TON_LINK,
        }

    def state(self):
        now = time.monotonic()
        with self._lock:
            active = list(self._active)
            hits = [c for c, ts in self._hits.items() if now - ts < 0.28]
        learned = self.learned
        return {"running": self.mapping_enabled, "lights": self.lights_on,
                "connected": self.connected, "device": self.device,
                "active": active, "hits": hits, "learned": learned,
                "oct_lo": self._oct_base, "oct_hi": self._oct_base + 24,
                "quit": self._quit_requested, "update": self._update}

    def refresh_devices(self):
        self._scan_devices()
        return self.device_list

    def set_device(self, name):
        self.device = name; self.mapper.device = name
        self._save_settings(); return True

    def start_mapping(self):
        self.mapping_enabled = True; return True

    def stop_mapping(self):
        self.mapping_enabled = False; self.mapper.release_all(); return True

    def set_lights(self, on):
        self.lights_on = bool(on)
        self._save_settings(); return self.lights_on

    def learn_start(self):
        self.learned = None; self.learn_mode = True; return True

    def learn_cancel(self):
        self.learn_mode = False; return True

    def learn_poll(self):
        c = self.learned
        if c is not None:
            self.learned = None
            return {"cid": c, "name": note_name(c)}
        return None

    def bind(self, cid, key, mode="hold"):
        key = (key or "").strip().lower()
        try:
            for k in K.parse(key):
                K._key(k)
        except Exception as e:
            return {"ok": False, "err": str(e)}
        self.mapper.bind(cid, key, mode=mode)
        self._save_profile()
        return {"ok": True}

    def set_binding(self, cid, action):
        """Store a full action dict (supports velocity zones)."""
        def valid(key):
            try:
                for k in K.parse(key or ""):
                    K._key(k)
                return bool((key or "").strip())
            except Exception:
                return False
        # continuous control (knob/fader/pitch)
        if action.get("cc"):
            m = action["cc"]
            if m == "keys":
                up, down = (action.get("up", "") or "").strip().lower(), (action.get("down", "") or "").strip().lower()
                if up and not valid(up):
                    return {"ok": False, "err": up}
                if down and not valid(down):
                    return {"ok": False, "err": down}
                action = {"cc": "keys", "up": up, "down": down}
            else:
                action = {"cc": m}
            self.mapper.bindings[cid] = action
            self._save_profile()
            return {"ok": True}
        zones = action.get("zones")
        if zones:
            for z in zones:
                if not valid(z.get("key", "")):
                    return {"ok": False, "err": z.get("key", "")}
            action = {"zones": [{"vmax": int(z.get("vmax", 127)),
                                 "key": z["key"].strip().lower(),
                                 "mode": z.get("mode", "hold")} for z in zones],
                      "vel_min": 1}
        else:
            if not valid(action.get("key", "")):
                return {"ok": False, "err": action.get("key", "")}
            action = {"key": action["key"].strip().lower(),
                      "mode": action.get("mode", "hold"), "vel_min": 1}
        self.mapper.bindings[cid] = action
        self._save_profile()
        return {"ok": True}

    def unbind(self, cid):
        self.mapper.unbind(cid); self._save_profile(); return True

    def profile_switch(self, name):
        self._load_profile(name); self._save_settings()
        return self.mapper.bindings

    def apply_preset(self, name):
        tmpl = PRESETS.get(name)
        if not tmpl:
            return {"ok": False}
        binds = {cid: {"key": k, "mode": m, "vel_min": 1} for cid, (k, m) in tmpl.items()}
        _write_json(self._profile_path(name), {"bindings": binds})
        self._load_profile(name); self._save_settings()
        return {"ok": True, "profiles": self._profile_names(),
                "active": name, "bindings": self.mapper.bindings}

    def profile_new(self, name):
        name = self._safe_name(name)
        if not name: return {"ok": False}
        if name not in self._profile_names():
            _write_json(self._profile_path(name), {"bindings": {}})
        self._load_profile(name); self._save_settings()
        return {"ok": True, "profiles": self._profile_names(), "active": name}

    def profile_delete(self, name):
        try: os.remove(self._profile_path(name))
        except Exception: pass
        names = self._profile_names()
        if not names:
            self._seed_profiles(); names = self._profile_names()
        self._load_profile(names[0]); self._save_settings()
        return {"profiles": names, "active": self.active_profile, "bindings": self.mapper.bindings}

    def set_lang(self, code):
        if code in LANGS:
            self.lang = code; self._save_settings()
        return True

    def bindings(self):
        return self.mapper.bindings

    # ---------------- lifecycle ----------------
    def on_start(self):
        self.lights_on = bool(self.settings.get("lights"))
        threading.Thread(target=self._worker, daemon=True).start()
        threading.Thread(target=self._lights_worker, daemon=True).start()
        threading.Thread(target=self._hotkey_worker, daemon=True).start()
        threading.Thread(target=self._check_update, daemon=True).start()

    def on_closing(self):
        # minimize to tray instead of quitting (if the tray is running)
        if TRAY is not None:
            try: WIN.hide()
            except Exception: pass
            if not self._tray_notified:
                self._tray_notified = True
                try: TRAY.notify(self._min_msg, "MiniLab Key Deck")
                except Exception: pass
            return False
        self._stop = True
        self.lights_on = False
        self.mapping_enabled = False
        try: self.mapper.release_all()
        except Exception: pass
        return True


def _show_window():
    try: WIN.show()
    except Exception: pass


def main():
    global WIN, TRAY
    app = App()
    WIN = webview.create_window(
        "MiniLab Key Deck", url=os.path.join(BASE, "web", "index.html"),
        js_api=app, width=1000, height=780, min_size=(820, 640))
    WIN.events.closing += app.on_closing
    try:
        import tray as traymod
        S = STRINGS.get(app.lang, STRINGS["ru"])
        TRAY = traymod.make_tray(app, on_show=lambda *a: _show_window(),
                                 on_quit=lambda *a: app.request_quit(), s=S)
        TRAY.run_detached()
    except Exception:
        TRAY = None
    webview.start(app.on_start, gui="edgechromium")
    os._exit(0)


if __name__ == "__main__":
    main()
