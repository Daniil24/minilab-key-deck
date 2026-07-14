<div align="center">

<img src="docs/en/banner.png" alt="MiniLab Key Deck" width="100%">

<h1>MiniLab&nbsp;Key&nbsp;Deck</h1>

**Play rhythm games (Fortnite Festival & more) with MIDI keys and pads — plus a live pad light show.**

<br>

[![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=flat-square&logo=windows&logoColor=white)](../../releases/latest)
[![Release](https://img.shields.io/github/v/release/Daniil24/minilab-key-deck?style=flat-square&color=7c5cff&label=release)](../../releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Daniil24/minilab-key-deck/total?style=flat-square&color=22c55e&label=downloads)](../../releases)
[![Stars](https://img.shields.io/github/stars/Daniil24/minilab-key-deck?style=flat-square&color=f0dc00)](../../stargazers)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)](#-build-from-source)
[![Telegram](https://img.shields.io/badge/Telegram-@universemusicrecords-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/universemusicrecords)
[![© All rights reserved](https://img.shields.io/badge/©-All%20rights%20reserved-171225?style=flat-square)](#-author--rights)

[Русский](README.md) · 🌍 **English** · [Українська](README.uk.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md)

`Arturia MiniLab 3` · `MIDI to keyboard` · `Fortnite Festival` · `osu!` · `Clone Hero` · `rhythm games` · `MIDI controller` · `pad light show` · `key mapper`

<br>

### [⬇️&nbsp;&nbsp;Download MiniLabKeyDeck.exe&nbsp;&nbsp;→](../../releases/latest)

<br>

<img src="docs/en/ui.png" alt="MiniLab Key Deck interface" width="720">

</div>

---

## ✨ What it is

**MiniLab Key Deck** turns a MIDI controller (the **Arturia MiniLab 3** first and foremost, but **any** MIDI works) into a keyboard for **rhythm games**. A key/pad press on the controller → a keypress on the PC. Plus — a **live light show** on the MiniLab RGB pads, reacting to your computer's audio.

- 🎹 Play **Fortnite Festival**, **osu!**, **Clone Hero** and more with keys and pads.
- 💡 The pads **shimmer to the music** (bass speeds up the rainbow, hi-hats flash white).
- 📦 One **`.exe`**, everything inside. No subscription, no cloud, works offline.

---

## 🚀 Quick start

1. Download **[`MiniLabKeyDeck.exe`](../../releases/latest)** — no installation needed.
2. Plug your MiniLab (or any MIDI controller) in via USB.
3. Open the app → pick a game profile → hit **"Start mapping"** → play.

> 💡 If the game doesn't register presses — run **both the game and the app as administrator** (needed for anti-cheat games).

---

## 🎛 Features

| | Feature | Description |
|---|---|---|
| 🎯 | **Map any key** | Each key/pad gets its own keyboard key (or a combo like `shift+a`). **Hold** (held for long notes) and **Tap** (quick press) modes. |
| 🎓 | **MIDI-Learn** | Press a control on the device → assign a key. Works with any MIDI controller. |
| 🎚 | **Velocity zones** | One note sends **different keys by how hard you hit it**: soft → one, hard (above the threshold) → another. |
| 🎛 | **Knobs, faders, pitch/mod** | Assign them to the **mouse wheel**, **system volume**, or **direction keys** (up/down). |
| 🎹 | **Octave indicator** | Shows the **active MiniLab octave** live: highlights the active keys, scrolls the piano, shows the range. |
| 💡 | **Pad light show** | RGB pads react to your PC audio: a running rainbow, a surge on the bass, white flashes on the hi-hats. |
| 🗂 | **Profiles & presets** | Ready-made layouts: **Fortnite Festival (4/5 lanes)**, **osu! mania (4K)**, **osu! (Z-X)**, **Clone Hero**. Instant switching, unlimited custom profiles. |
| 🖥 | **Tray + global hotkey** | Minimizes to the tray (MIDI keeps working). **Ctrl+Alt+M** toggles mapping from anywhere, even in-game. |
| 🌍 | **6 languages** | Русский, English, Українська, Deutsch, Español, Français — UI and tutorial. |
| 💾 | **Durable saving** | Every change is written atomically — data survives a crash / power loss. |
| 🎬 | **Animations** | Smooth start and closing animation. A 13-step tutorial on first launch. |

---

## 🎹 Supported devices

- **Arturia MiniLab 3** — full support: 25 keys, 8 RGB pads (light show), knobs/faders, pitch/mod, octave indicator.
- **Any MIDI controller** — keys, pads and CC controls map via MIDI-Learn. The in-app piano covers the **whole range** (good for 88-key too).

> The pad light show is implemented for the MiniLab 3 (Arturia SysEx). Key mapping works with any MIDI device.

---

## 🧩 How to assign

**Keys and pads:** click a pad/key on screen (or **MIDI-Learn** → press a control on the device) → press the key used in the game → choose **Hold/Tap** → Save.

**Velocity zones:** in the assign window, enable "Different keys by press force", set the second key and the threshold.

**Knobs/faders/pitch:** **MIDI-Learn** → turn the control → choose the action: **Keys** (up/down), **Mouse wheel** or **Volume**.

**Example (Fortnite Festival, 5 lanes):**

| Control | → Key |
|---|---|
| Keys/pads 1–5 | `D` `F` `J` `K` `L` |
| Overdrive pad | `Space` |

---

## 💡 Light show

Hit **"Pad light show"** — the 8 RGB pads come alive to your PC audio:
- 🌈 a rainbow running across the pads,
- 💥 a speed surge on the **bass hit**,
- ⚪ white flashes on the **hi-hats**,
- 🔈 auto-gain to your volume.

Runs **at the same time** as mapping — you play and the pads shimmer.

---

## 🛠 Build from source

```bash
python -m venv .venv
.venv\Scripts\pip install numpy soundcard pygame pywebview pystray pillow pyinstaller

.venv\Scripts\pyinstaller --onefile --windowed --name "MiniLab Key Deck" --icon app_icon.ico ^
  --add-data "web;web" ^
  --collect-all pygame --collect-all soundcard --collect-all webview ^
  --collect-all clr_loader --collect-all pystray ^
  --hidden-import webview.platforms.winforms --hidden-import clr app.py
```

### ⚙️ Tech notes
- Engine — **Python**; UI — **HTML/CSS/JS in Edge WebView2** via `pywebview`. All in one process.
- MIDI input — `pygame.midi`; pad output — **Arturia SysEx** (`F0 00 20 6B 7F 42 02 01 16 …`).
- Key injection — **scancode SendInput** (games/anti-cheat see a real keyboard), wheel/volume via mouse/media SendInput.
- Audio capture — WASAPI loopback (`soundcard`) + FFT/onset (`numpy`). Tray — `pystray`. Global hotkey — `RegisterHotKey`.
- Profiles/settings are stored in `%APPDATA%\MiniLab Key Deck` (atomic writes).

---

## 💜 Support

This project is free. If it helped you, you can support the author with crypto — **TON (Toncoin)**:

```
UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB
```

[**💎 Send TON →**](https://app.tonkeeper.com/transfer/UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB)

---

## 👤 Author & rights

**Author:** Daniil Oskin · **Universe Music Records**

© All rights reserved. Reworking, modifying and distributing the program — **only by arrangement with the author-developer**.

- ✈️ Telegram: **[@universemusicrecords](https://t.me/universemusicrecords)**
- ✉️ Email: **doskin50@gmail.com**

<div align="center">

<br>

**Liked it? Drop a ⭐ — it helps others find the project.**

<br>

<sub>MiniLab Key Deck © Universe Music Records · Arturia and MiniLab are trademarks of Arturia. Fortnite — Epic Games. This project is not affiliated with Arturia or Epic Games.</sub>

</div>
