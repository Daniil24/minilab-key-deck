# -*- coding: utf-8 -*-
"""
Windows scancode key injection via SendInput.

Games that use DirectInput / RawInput (and anti-cheats) usually ignore
virtual-key events (the `keyboard` module). Sending SCANCODES with SendInput
is seen by the OS as a real keyboard, so it works in games too.

Public API:
    press(key)        # key down (and hold)
    release(key)      # key up
    tap(key, ms=40)   # down + up
    parse(spec)       # "ctrl+shift+g" -> list of key names
Key names: a-z, 0-9, f1-f12, space, enter, esc, tab, backspace,
    up/down/left/right, shift, ctrl, alt, win, and more (see SC).
"""
import ctypes
from ctypes import wintypes
import time

# ---- SendInput plumbing ----
INPUT_KEYBOARD = 1
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_SCANCODE = 0x0008

ULONG_PTR = ctypes.wintypes.WPARAM

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", wintypes.WORD), ("wScan", wintypes.WORD),
                ("dwFlags", wintypes.DWORD), ("time", wintypes.DWORD),
                ("dwExtraInfo", ULONG_PTR)]

class MOUSEINPUT(ctypes.Structure):
    # included so the union is the correct size (INPUT must be 40 bytes on x64)
    _fields_ = [("dx", wintypes.LONG), ("dy", wintypes.LONG),
                ("mouseData", wintypes.DWORD), ("dwFlags", wintypes.DWORD),
                ("time", wintypes.DWORD), ("dwExtraInfo", ULONG_PTR)]

class _INPUTunion(ctypes.Union):
    _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]

class INPUT(ctypes.Structure):
    _fields_ = [("type", wintypes.DWORD), ("u", _INPUTunion)]

_SendInput = ctypes.windll.user32.SendInput
_SendInput.argtypes = (wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int)
_SendInput.restype = wintypes.UINT

# ---- scancode table (Set 1). value = (scancode, extended?) ----
SC = {
    "a":(0x1E,0),"b":(0x30,0),"c":(0x2E,0),"d":(0x20,0),"e":(0x12,0),"f":(0x21,0),
    "g":(0x22,0),"h":(0x23,0),"i":(0x17,0),"j":(0x24,0),"k":(0x25,0),"l":(0x26,0),
    "m":(0x32,0),"n":(0x31,0),"o":(0x18,0),"p":(0x19,0),"q":(0x10,0),"r":(0x13,0),
    "s":(0x1F,0),"t":(0x14,0),"u":(0x16,0),"v":(0x2F,0),"w":(0x11,0),"x":(0x2D,0),
    "y":(0x15,0),"z":(0x2C,0),
    "1":(0x02,0),"2":(0x03,0),"3":(0x04,0),"4":(0x05,0),"5":(0x06,0),"6":(0x07,0),
    "7":(0x08,0),"8":(0x09,0),"9":(0x0A,0),"0":(0x0B,0),
    "-":(0x0C,0),"=":(0x0D,0),"[":(0x1A,0),"]":(0x1B,0),";":(0x27,0),"'":(0x28,0),
    "`":(0x29,0),"\\":(0x2B,0),",":(0x33,0),".":(0x34,0),"/":(0x35,0),
    "space":(0x39,0),"enter":(0x1C,0),"esc":(0x01,0),"tab":(0x0F,0),
    "backspace":(0x0E,0),"capslock":(0x3A,0),
    "shift":(0x2A,0),"lshift":(0x2A,0),"rshift":(0x36,0),
    "ctrl":(0x1D,0),"lctrl":(0x1D,0),"rctrl":(0x1D,1),
    "alt":(0x38,0),"lalt":(0x38,0),"ralt":(0x38,1),
    "win":(0x5B,1),"lwin":(0x5B,1),"rwin":(0x5C,1),
    "f1":(0x3B,0),"f2":(0x3C,0),"f3":(0x3D,0),"f4":(0x3E,0),"f5":(0x3F,0),"f6":(0x40,0),
    "f7":(0x41,0),"f8":(0x42,0),"f9":(0x43,0),"f10":(0x44,0),"f11":(0x57,0),"f12":(0x58,0),
    "up":(0x48,1),"down":(0x50,1),"left":(0x4B,1),"right":(0x4D,1),
    "ins":(0x52,1),"del":(0x53,1),"home":(0x47,1),"end":(0x4F,1),
    "pageup":(0x49,1),"pagedown":(0x51,1),
}
ALIASES = {"return":"enter","escape":"esc","del":"del","control":"ctrl",
           "space bar":"space","spacebar":"space","pgup":"pageup","pgdn":"pagedown"}

def _norm(name):
    n = name.strip().lower()
    return ALIASES.get(n, n)

def parse(spec):
    """'ctrl+shift+g' -> ['ctrl','shift','g']  (single key -> ['g'])"""
    if not spec:
        return []
    parts = [p for p in spec.replace(" ", "").split("+") if p]
    return [_norm(p) for p in parts]

def _send(scan, extended, up):
    flags = KEYEVENTF_SCANCODE | (KEYEVENTF_EXTENDEDKEY if extended else 0) | (KEYEVENTF_KEYUP if up else 0)
    inp = INPUT(type=INPUT_KEYBOARD,
                u=_INPUTunion(ki=KEYBDINPUT(wVk=0, wScan=scan, dwFlags=flags, time=0, dwExtraInfo=0)))
    return _SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))

def _key(name):
    n = _norm(name)
    if n not in SC:
        raise KeyError(f"unknown key: {name!r}")
    return SC[n]

def press(name):
    sc, ext = _key(name); return _send(sc, ext, up=False)

def release(name):
    sc, ext = _key(name); return _send(sc, ext, up=True)

def tap(name, ms=40):
    press(name); time.sleep(ms/1000.0); release(name)

def press_combo(spec):
    """press all keys in a combo (modifiers first, in order)."""
    for k in parse(spec):
        press(k)

def release_combo(spec):
    for k in reversed(parse(spec)):
        release(k)

def tap_combo(spec, ms=40):
    press_combo(spec); time.sleep(ms/1000.0); release_combo(spec)


# ---- mouse wheel + media/volume (for knobs/faders/pitch) ----
INPUT_MOUSE = 0
MOUSEEVENTF_WHEEL = 0x0800
VK_VOLUME_DOWN, VK_VOLUME_UP, VK_VOLUME_MUTE = 0xAE, 0xAF, 0xAD

def mouse_wheel(direction, clicks=1):
    data = (120 if direction > 0 else -120) * clicks
    mi = MOUSEINPUT(dx=0, dy=0, mouseData=data & 0xFFFFFFFF,
                    dwFlags=MOUSEEVENTF_WHEEL, time=0, dwExtraInfo=0)
    inp = INPUT(type=INPUT_MOUSE, u=_INPUTunion(mi=mi))
    return _SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))

def _vk(vk, up):
    flags = KEYEVENTF_KEYUP if up else 0
    inp = INPUT(type=INPUT_KEYBOARD,
                u=_INPUTunion(ki=KEYBDINPUT(wVk=vk, wScan=0, dwFlags=flags, time=0, dwExtraInfo=0)))
    return _SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))

def vk_tap(vk):
    _vk(vk, False); _vk(vk, True)

def volume(direction):
    vk_tap(VK_VOLUME_UP if direction > 0 else VK_VOLUME_DOWN)
