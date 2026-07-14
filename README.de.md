<div align="center">

<img src="docs/de/banner.png" alt="MiniLab Key Deck" width="100%">

<h1>MiniLab&nbsp;Key&nbsp;Deck</h1>

**Spiele Rhythmusspiele (Fortnite Festival u. a.) auf MIDI-Tasten und -Pads — mit Live-Lightshow.**

<br>

[![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=flat-square&logo=windows&logoColor=white)](../../releases/latest)
[![Release](https://img.shields.io/github/v/release/Daniil24/minilab-key-deck?style=flat-square&color=7c5cff&label=release)](../../releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Daniil24/minilab-key-deck/total?style=flat-square&color=22c55e&label=downloads)](../../releases)
[![Sterne](https://img.shields.io/github/stars/Daniil24/minilab-key-deck?style=flat-square&color=f0dc00)](../../stargazers)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)](#-aus-dem-quellcode-bauen)
[![Telegram](https://img.shields.io/badge/Telegram-@universemusicrecords-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/universemusicrecords)
[![© All rights reserved](https://img.shields.io/badge/©-All%20rights%20reserved-171225?style=flat-square)](#-autor--rechte)

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · 🌍 **Deutsch** · [Español](README.es.md) · [Français](README.fr.md)

`Arturia MiniLab 3` · `MIDI to keyboard` · `Fortnite Festival` · `osu!` · `Clone Hero` · `rhythm games` · `MIDI controller` · `pad light show` · `key mapper`

<br>

### [⬇️&nbsp;&nbsp;MiniLabKeyDeck.exe herunterladen&nbsp;&nbsp;→](../../releases/latest)

<br>

<img src="docs/de/ui.png" alt="MiniLab-Key-Deck-Oberfläche" width="720">

</div>

---

## ✨ Was es ist

**MiniLab Key Deck** macht aus einem MIDI-Controller (in erster Linie dem **Arturia MiniLab 3**, aber **jedes** MIDI geht) eine Tastatur für **Rhythmusspiele**. Ein Tasten-/Pad-Druck am Controller → ein Tastendruck am PC. Dazu — eine **Live-Lightshow** auf den RGB-Pads des MiniLab, die auf den Sound deines Computers reagiert.

- 🎹 Spiele **Fortnite Festival**, **osu!**, **Clone Hero** u. a. mit Tasten und Pads.
- 💡 Die Pads **schimmern zur Musik** (Bass beschleunigt den Regenbogen, Hi-Hats blitzen weiß).
- 📦 Eine **`.exe`**, alles drin. Kein Abo, keine Cloud, läuft offline.

---

## 🚀 Schnellstart

1. Lade **[`MiniLabKeyDeck.exe`](../../releases/latest)** — keine Installation nötig.
2. Schließe dein MiniLab (oder einen anderen MIDI-Controller) per USB an.
3. Öffne die App → wähle ein Spielprofil → drück **„Mapping starten“** → spiel.

> 💡 Wenn das Spiel keine Eingaben registriert — starte **Spiel und App als Administrator** (nötig für Anti-Cheat-Spiele).

---

## 🎛 Funktionen

| | Funktion | Beschreibung |
|---|---|---|
| 🎯 | **Jede Taste belegen** | Jede Taste/jedes Pad bekommt eine eigene Tastaturtaste (oder Combo `shift+a`). Modi **Halten** (für lange Noten) und **Tippen** (kurzer Druck). |
| 🎓 | **MIDI-Learn** | Bedienelement am Gerät drücken → Taste zuweisen. Funktioniert mit jedem MIDI-Controller. |
| 🎚 | **Velocity-Zonen** | Eine Note sendet **je nach Anschlagstärke verschiedene Tasten**: leicht → eine, hart (über der Schwelle) → eine andere. |
| 🎛 | **Regler, Fader, Pitch/Mod** | Auf **Mausrad**, **Systemlautstärke** oder **Richtungstasten** (hoch/runter) legen. |
| 🎹 | **Oktav-Anzeige** | Zeigt die **aktive MiniLab-Oktave** live: hebt die aktiven Tasten hervor, scrollt das Klavier, zeigt den Bereich. |
| 💡 | **Pad-Lightshow** | RGB-Pads reagieren auf deinen PC-Sound: laufender Regenbogen, Schub beim Bass, weiße Blitze bei den Hi-Hats. |
| 🗂 | **Profile & Presets** | Fertige Layouts: **Fortnite Festival (4/5 Spuren)**, **osu! mania (4K)**, **osu! (Z-X)**, **Clone Hero**. Sofort umschalten, unbegrenzt eigene Profile. |
| 🖥 | **Tray + globaler Hotkey** | Minimiert in den Infobereich (MIDI läuft weiter). **Ctrl+Alt+M** schaltet das Mapping überall um, auch im Spiel. |
| 🌍 | **6 Sprachen** | Русский, English, Українська, Deutsch, Español, Français — Oberfläche und Tutorial. |
| 💾 | **Sicheres Speichern** | Jede Änderung wird atomar geschrieben — Daten überleben Absturz/Stromausfall. |
| 🎬 | **Animationen** | Sanfter Start und Schließ-Animation. 13-Schritt-Tutorial beim ersten Start. |

---

## 🎹 Unterstützte Geräte

- **Arturia MiniLab 3** — volle Unterstützung: 25 Tasten, 8 RGB-Pads (Lightshow), Regler/Fader, Pitch/Mod, Oktav-Anzeige.
- **Jeder MIDI-Controller** — Tasten, Pads und CC-Elemente werden per MIDI-Learn belegt. Das Klavier in der App deckt den **gesamten Bereich** ab (auch für 88 Tasten).

> Die Pad-Lightshow ist für das MiniLab 3 umgesetzt (Arturia SysEx). Das Tasten-Mapping funktioniert mit jedem MIDI-Gerät.

---

## 🧩 Belegen

**Tasten und Pads:** klicke ein Pad/eine Taste am Bildschirm (oder **MIDI-Learn** → Bedienelement am Gerät drücken) → drücke die im Spiel genutzte Taste → wähle **Halten/Tippen** → Speichern.

**Velocity-Zonen:** im Zuweisungsfenster „Verschiedene Tasten je nach Anschlagstärke“ aktivieren, zweite Taste und Schwelle festlegen.

**Regler/Fader/Pitch:** **MIDI-Learn** → Regler bewegen → Aktion wählen: **Tasten** (hoch/runter), **Mausrad** oder **Lautstärke**.

**Beispiel (Fortnite Festival, 5 Spuren):**

| Element | → Taste |
|---|---|
| Tasten/Pads 1–5 | `D` `F` `J` `K` `L` |
| Overdrive-Pad | `Space` |

---

## 💡 Lightshow

Drück **„Pad-Lightshow“** — die 8 RGB-Pads erwachen zu deinem PC-Sound:
- 🌈 ein Regenbogen, der über die Pads läuft,
- 💥 ein Schub beim **Bass-Schlag**,
- ⚪ weiße Blitze bei den **Hi-Hats**,
- 🔈 automatische Anpassung an deine Lautstärke.

Läuft **gleichzeitig** mit dem Mapping — du spielst und die Pads schimmern.

---

## 🛠 Aus dem Quellcode bauen

```bash
python -m venv .venv
.venv\Scripts\pip install numpy soundcard pygame pywebview pystray pillow pyinstaller

.venv\Scripts\pyinstaller --onefile --windowed --name "MiniLab Key Deck" --icon app_icon.ico ^
  --add-data "web;web" ^
  --collect-all pygame --collect-all soundcard --collect-all webview ^
  --collect-all clr_loader --collect-all pystray ^
  --hidden-import webview.platforms.winforms --hidden-import clr app.py
```

### ⚙️ Technische Hinweise
- Engine — **Python**; Oberfläche — **HTML/CSS/JS in Edge WebView2** über `pywebview`. Alles in einem Prozess.
- MIDI-Eingang — `pygame.midi`; Pad-Ausgang — **Arturia SysEx** (`F0 00 20 6B 7F 42 02 01 16 …`).
- Tasten-Injektion — **Scancode SendInput** (Spiele/Anti-Cheat sehen eine echte Tastatur), Rad/Lautstärke via Mouse/Media SendInput.
- Audio-Aufnahme — WASAPI-Loopback (`soundcard`) + FFT/Onset (`numpy`). Tray — `pystray`. Globaler Hotkey — `RegisterHotKey`.
- Profile/Einstellungen liegen in `%APPDATA%\MiniLab Key Deck` (atomares Schreiben).

---

## 💜 Projekt unterstützen

Das Projekt ist kostenlos. Wenn es dir geholfen hat, kannst du den Autor mit Krypto unterstützen — **TON (Toncoin)**:

```
UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB
```

[**💎 TON senden →**](https://app.tonkeeper.com/transfer/UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB)

---

## 👤 Autor & Rechte

**Autor:** Daniil Oskin · **Universe Music Records**

© Alle Rechte vorbehalten. Überarbeitung, Änderung und Verbreitung des Programms — **nur in Absprache mit dem Autor-Entwickler**.

- ✈️ Telegram: **[@universemusicrecords](https://t.me/universemusicrecords)**
- ✉️ E-Mail: **doskin50@gmail.com**

<div align="center">

<br>

**Gefällt es dir? Gib einen ⭐ — das hilft anderen, das Projekt zu finden.**

<br>

<sub>MiniLab Key Deck © Universe Music Records · Arturia und MiniLab sind Marken von Arturia. Fortnite — Epic Games. Dieses Projekt ist nicht mit Arturia oder Epic Games verbunden.</sub>

</div>
