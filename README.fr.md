<div align="center">

<img src="docs/fr/banner.png" alt="MiniLab Key Deck" width="100%">

<h1>MiniLab&nbsp;Key&nbsp;Deck</h1>

**Joue à des jeux de rythme (Fortnite Festival, etc.) sur des touches et pads MIDI — avec un light show en direct.**

<br>

[![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=flat-square&logo=windows&logoColor=white)](../../releases/latest)
[![Version](https://img.shields.io/github/v/release/Daniil24/minilab-key-deck?style=flat-square&color=7c5cff&label=version)](../../releases/latest)
[![Téléchargements](https://img.shields.io/github/downloads/Daniil24/minilab-key-deck/total?style=flat-square&color=22c55e&label=téléchargements)](../../releases)
[![Étoiles](https://img.shields.io/github/stars/Daniil24/minilab-key-deck?style=flat-square&color=f0dc00)](../../stargazers)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)](#-compiler-depuis-les-sources)
[![Telegram](https://img.shields.io/badge/Telegram-@universemusicrecords-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/universemusicrecords)
[![© All rights reserved](https://img.shields.io/badge/©-All%20rights%20reserved-171225?style=flat-square)](#-auteur--droits)

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [Deutsch](README.de.md) · [Español](README.es.md) · 🌍 **Français**

`Arturia MiniLab 3` · `MIDI to keyboard` · `Fortnite Festival` · `osu!` · `Clone Hero` · `rhythm games` · `MIDI controller` · `pad light show` · `key mapper`

<br>

### [⬇️&nbsp;&nbsp;Télécharger MiniLabKeyDeck.exe&nbsp;&nbsp;→](../../releases/latest)

<br>

<img src="docs/fr/ui.png" alt="Interface de MiniLab Key Deck" width="720">

</div>

---

## ✨ Qu'est-ce que c'est

**MiniLab Key Deck** transforme un contrôleur MIDI (avant tout l'**Arturia MiniLab 3**, mais **n'importe quel** MIDI convient) en clavier pour **jeux de rythme**. Un appui sur une touche/un pad du contrôleur → un appui sur une touche du PC. En plus — un **light show en direct** sur les pads RGB du MiniLab, qui réagit au son de ton ordinateur.

- 🎹 Joue à **Fortnite Festival**, **osu!**, **Clone Hero** et plus avec les touches et les pads.
- 💡 Les pads **scintillent avec la musique** (la basse accélère l'arc-en-ciel, les charlestons flashent en blanc).
- 📦 Un seul **`.exe`**, tout à l'intérieur. Sans abonnement, sans cloud, fonctionne hors ligne.

---

## 🚀 Démarrage rapide

1. Télécharge **[`MiniLabKeyDeck.exe`](../../releases/latest)** — aucune installation.
2. Branche ton MiniLab (ou tout contrôleur MIDI) en USB.
3. Ouvre l'appli → choisis un profil de jeu → appuie sur **« Démarrer le mapping »** → joue.

> 💡 Si le jeu n'enregistre pas les appuis — lance **le jeu et l'appli en administrateur** (nécessaire pour les jeux avec anti-triche).

---

## 🎛 Fonctionnalités

| | Fonction | Description |
|---|---|---|
| 🎯 | **Assigner n'importe quelle touche** | Chaque touche/pad reçoit sa propre touche clavier (ou combo `shift+a`). Modes **Maintenir** (pour notes longues) et **Tap** (appui rapide). |
| 🎓 | **MIDI-Learn** | Appuie sur un contrôle de l'appareil → assigne une touche. Fonctionne avec tout contrôleur MIDI. |
| 🎚 | **Zones de vélocité** | Une note envoie **des touches différentes selon la force** : doux → une, fort (au-dessus du seuil) → une autre. |
| 🎛 | **Potentiomètres, faders, pitch/mod** | Assigne-les à la **molette**, au **volume système** ou à des **touches selon le sens** (haut/bas). |
| 🎹 | **Indicateur d'octave** | Affiche l'**octave active** du MiniLab en direct : met en évidence les touches actives, fait défiler le piano, indique la plage. |
| 💡 | **Light show sur les pads** | Les pads RGB réagissent au son du PC : un arc-en-ciel qui court, une accélération sur la basse, des flashs blancs sur les charlestons. |
| 🗂 | **Profils et préréglages** | Dispositions prêtes : **Fortnite Festival (4/5 lignes)**, **osu! mania (4K)**, **osu! (Z-X)**, **Clone Hero**. Changement instantané, profils perso illimités. |
| 🖥 | **Barre d'état + raccourci global** | Se réduit dans la barre d'état (le MIDI continue). **Ctrl+Alt+M** active/désactive le mapping de partout, même en jeu. |
| 🌍 | **6 langues** | Русский, English, Українська, Deutsch, Español, Français — interface et tutoriel. |
| 💾 | **Sauvegarde fiable** | Chaque changement est écrit de façon atomique — les données survivent à un crash/coupure. |
| 🎬 | **Animations** | Démarrage fluide et animation de fermeture. Tutoriel en 13 étapes au premier lancement. |

---

## 🎹 Appareils pris en charge

- **Arturia MiniLab 3** — support complet : 25 touches, 8 pads RGB (light show), potentiomètres/faders, pitch/mod, indicateur d'octave.
- **Tout contrôleur MIDI** — touches, pads et contrôles CC s'assignent via MIDI-Learn. Le piano de l'appli couvre **toute la plage** (aussi pour 88 touches).

> Le light show sur les pads est implémenté pour le MiniLab 3 (Arturia SysEx). Le mapping des touches fonctionne avec tout appareil MIDI.

---

## 🧩 Comment assigner

**Touches et pads :** clique un pad/une touche à l'écran (ou **MIDI-Learn** → appuie sur un contrôle de l'appareil) → appuie sur la touche utilisée dans le jeu → choisis **Maintenir/Tap** → Enregistrer.

**Zones de vélocité :** dans la fenêtre d'assignation, active « Touches différentes selon la force », règle la deuxième touche et le seuil.

**Potentiomètres/faders/pitch :** **MIDI-Learn** → tourne le contrôle → choisis l'action : **Touches** (haut/bas), **Molette** ou **Volume**.

**Exemple (Fortnite Festival, 5 lignes) :**

| Contrôle | → Touche |
|---|---|
| Touches/pads 1–5 | `D` `F` `J` `K` `L` |
| Pad d'overdrive | `Space` |

---

## 💡 Light show

Appuie sur **« Light show sur les pads »** — les 8 pads RGB s'animent au son du PC :
- 🌈 un arc-en-ciel qui parcourt les pads,
- 💥 une accélération sur le **coup de basse**,
- ⚪ des flashs blancs sur les **charlestons**,
- 🔈 réglage automatique selon ton volume.

Fonctionne **en même temps** que le mapping — tu joues et les pads scintillent.

---

## 🛠 Compiler depuis les sources

```bash
python -m venv .venv
.venv\Scripts\pip install numpy soundcard pygame pywebview pystray pillow pyinstaller

.venv\Scripts\pyinstaller --onefile --windowed --name "MiniLab Key Deck" --icon app_icon.ico ^
  --add-data "web;web" ^
  --collect-all pygame --collect-all soundcard --collect-all webview ^
  --collect-all clr_loader --collect-all pystray ^
  --hidden-import webview.platforms.winforms --hidden-import clr app.py
```

### ⚙️ Notes techniques
- Moteur — **Python** ; interface — **HTML/CSS/JS dans Edge WebView2** via `pywebview`. Le tout dans un seul processus.
- Entrée MIDI — `pygame.midi` ; sortie vers les pads — **Arturia SysEx** (`F0 00 20 6B 7F 42 02 01 16 …`).
- Injection de touches — **scancode SendInput** (jeux/anti-triche voient un vrai clavier), molette/volume via mouse/media SendInput.
- Capture audio — loopback WASAPI (`soundcard`) + FFT/onset (`numpy`). Barre d'état — `pystray`. Raccourci global — `RegisterHotKey`.
- Profils/réglages stockés dans `%APPDATA%\MiniLab Key Deck` (écriture atomique).

---

## 💜 Soutenir le projet

Le projet est gratuit. S'il t'a aidé, tu peux soutenir l'auteur en crypto — **TON (Toncoin)** :

```
UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB
```

[**💎 Envoyer du TON →**](https://app.tonkeeper.com/transfer/UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB)

---

## 👤 Auteur & droits

**Auteur :** Daniil Oskin · **Universe Music Records**

© Tous droits réservés. La refonte, la modification et la distribution du programme — **uniquement en accord avec l'auteur-développeur**.

- ✈️ Telegram : **[@universemusicrecords](https://t.me/universemusicrecords)**
- ✉️ E-mail : **doskin50@gmail.com**

<div align="center">

<br>

**Ça te plaît ? Laisse une ⭐ — ça aide les autres à trouver le projet.**

<br>

<sub>MiniLab Key Deck © Universe Music Records · Arturia et MiniLab sont des marques d'Arturia. Fortnite — Epic Games. Ce projet n'est pas affilié à Arturia ni à Epic Games.</sub>

</div>
