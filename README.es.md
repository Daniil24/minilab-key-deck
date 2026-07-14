<div align="center">

<img src="docs/es/banner.png" alt="MiniLab Key Deck" width="100%">

<h1>MiniLab&nbsp;Key&nbsp;Deck</h1>

**Juega a juegos de ritmo (Fortnite Festival y más) con teclas y pads MIDI — con show de luces en vivo.**

<br>

[![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=flat-square&logo=windows&logoColor=white)](../../releases/latest)
[![Versión](https://img.shields.io/github/v/release/Daniil24/minilab-key-deck?style=flat-square&color=7c5cff&label=versión)](../../releases/latest)
[![Descargas](https://img.shields.io/github/downloads/Daniil24/minilab-key-deck/total?style=flat-square&color=22c55e&label=descargas)](../../releases)
[![Estrellas](https://img.shields.io/github/stars/Daniil24/minilab-key-deck?style=flat-square&color=f0dc00)](../../stargazers)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)](#-compilar-desde-el-código)
[![Telegram](https://img.shields.io/badge/Telegram-@universemusicrecords-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/universemusicrecords)
[![© All rights reserved](https://img.shields.io/badge/©-All%20rights%20reserved-171225?style=flat-square)](#-autor-y-derechos)

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [Deutsch](README.de.md) · 🌍 **Español** · [Français](README.fr.md)

`Arturia MiniLab 3` · `MIDI to keyboard` · `Fortnite Festival` · `osu!` · `Clone Hero` · `rhythm games` · `MIDI controller` · `pad light show` · `key mapper`

<br>

### [⬇️&nbsp;&nbsp;Descargar MiniLabKeyDeck.exe&nbsp;&nbsp;→](../../releases/latest)

<br>

<img src="docs/es/ui.png" alt="Interfaz de MiniLab Key Deck" width="720">

</div>

---

## ✨ Qué es

**MiniLab Key Deck** convierte un controlador MIDI (ante todo el **Arturia MiniLab 3**, pero sirve **cualquier** MIDI) en un teclado para **juegos de ritmo**. Pulsar una tecla/pad en el controlador → una pulsación de tecla en el PC. Además — un **show de luces en vivo** en los pads RGB del MiniLab, que reacciona al audio de tu ordenador.

- 🎹 Juega a **Fortnite Festival**, **osu!**, **Clone Hero** y más con teclas y pads.
- 💡 Los pads **brillan con la música** (el bajo acelera el arcoíris, los hi-hats destellan en blanco).
- 📦 Un **`.exe`**, todo dentro. Sin suscripción, sin nube, funciona sin conexión.

---

## 🚀 Inicio rápido

1. Descarga **[`MiniLabKeyDeck.exe`](../../releases/latest)** — sin instalación.
2. Conecta tu MiniLab (o cualquier controlador MIDI) por USB.
3. Abre la app → elige un perfil de juego → pulsa **«Iniciar mapeo»** → juega.

> 💡 Si el juego no registra las pulsaciones — ejecuta **el juego y la app como administrador** (necesario para juegos con anti-cheat).

---

## 🎛 Funciones

| | Función | Descripción |
|---|---|---|
| 🎯 | **Mapear cualquier tecla** | Cada tecla/pad tiene su propia tecla del teclado (o combo `shift+a`). Modos **Mantener** (para notas largas) y **Toque** (pulsación rápida). |
| 🎓 | **MIDI-Learn** | Pulsa un control del dispositivo → asigna una tecla. Funciona con cualquier controlador MIDI. |
| 🎚 | **Zonas de velocidad** | Una nota envía **teclas distintas según la fuerza**: suave → una, fuerte (sobre el umbral) → otra. |
| 🎛 | **Perillas, faders, pitch/mod** | Asígnalos a la **rueda del ratón**, el **volumen del sistema** o **teclas por dirección** (arriba/abajo). |
| 🎹 | **Indicador de octava** | Muestra la **octava activa** del MiniLab en vivo: resalta las teclas activas, desplaza el piano, muestra el rango. |
| 💡 | **Show de luces en pads** | Los pads RGB reaccionan al audio del PC: un arcoíris en movimiento, un impulso con el bajo, destellos blancos en los hi-hats. |
| 🗂 | **Perfiles y preajustes** | Disposiciones listas: **Fortnite Festival (4/5 carriles)**, **osu! mania (4K)**, **osu! (Z-X)**, **Clone Hero**. Cambio al instante, perfiles propios sin límite. |
| 🖥 | **Bandeja + atajo global** | Se minimiza a la bandeja (el MIDI sigue). **Ctrl+Alt+M** activa/desactiva el mapeo desde cualquier lugar, incluso en el juego. |
| 🌍 | **6 idiomas** | Русский, English, Українська, Deutsch, Español, Français — interfaz y tutorial. |
| 💾 | **Guardado seguro** | Cada cambio se escribe de forma atómica — los datos sobreviven a un fallo/corte de luz. |
| 🎬 | **Animaciones** | Inicio suave y animación de cierre. Tutorial de 13 pasos al primer arranque. |

---

## 🎹 Dispositivos compatibles

- **Arturia MiniLab 3** — soporte completo: 25 teclas, 8 pads RGB (show de luces), perillas/faders, pitch/mod, indicador de octava.
- **Cualquier controlador MIDI** — teclas, pads y controles CC se mapean con MIDI-Learn. El piano de la app cubre **todo el rango** (también para 88 teclas).

> El show de luces en pads está implementado para el MiniLab 3 (Arturia SysEx). El mapeo de teclas funciona con cualquier dispositivo MIDI.

---

## 🧩 Cómo asignar

**Teclas y pads:** haz clic en un pad/tecla en pantalla (o **MIDI-Learn** → pulsa un control del dispositivo) → pulsa la tecla que usa el juego → elige **Mantener/Toque** → Guardar.

**Zonas de velocidad:** en la ventana de asignación activa «Distintas teclas según la fuerza», fija la segunda tecla y el umbral.

**Perillas/faders/pitch:** **MIDI-Learn** → gira el control → elige la acción: **Teclas** (arriba/abajo), **Rueda del ratón** o **Volumen**.

**Ejemplo (Fortnite Festival, 5 carriles):**

| Control | → Tecla |
|---|---|
| Teclas/pads 1–5 | `D` `F` `J` `K` `L` |
| Pad de overdrive | `Space` |

---

## 💡 Show de luces

Pulsa **«Show de luces en pads»** — los 8 pads RGB cobran vida con el audio del PC:
- 🌈 un arcoíris que recorre los pads,
- 💥 un impulso con el **golpe de bajo**,
- ⚪ destellos blancos en los **hi-hats**,
- 🔈 ajuste automático a tu volumen.

Funciona **a la vez** que el mapeo — juegas y los pads brillan.

---

## 🛠 Compilar desde el código

```bash
python -m venv .venv
.venv\Scripts\pip install numpy soundcard pygame pywebview pystray pillow pyinstaller

.venv\Scripts\pyinstaller --onefile --windowed --name "MiniLab Key Deck" --icon app_icon.ico ^
  --add-data "web;web" ^
  --collect-all pygame --collect-all soundcard --collect-all webview ^
  --collect-all clr_loader --collect-all pystray ^
  --hidden-import webview.platforms.winforms --hidden-import clr app.py
```

### ⚙️ Notas técnicas
- Motor — **Python**; interfaz — **HTML/CSS/JS en Edge WebView2** vía `pywebview`. Todo en un proceso.
- Entrada MIDI — `pygame.midi`; salida a pads — **Arturia SysEx** (`F0 00 20 6B 7F 42 02 01 16 …`).
- Inyección de teclas — **scancode SendInput** (los juegos/anti-cheat ven un teclado real), rueda/volumen vía mouse/media SendInput.
- Captura de audio — loopback WASAPI (`soundcard`) + FFT/onset (`numpy`). Bandeja — `pystray`. Atajo global — `RegisterHotKey`.
- Perfiles/ajustes se guardan en `%APPDATA%\MiniLab Key Deck` (escritura atómica).

---

## 💜 Apoyar el proyecto

El proyecto es gratis. Si te ha servido, puedes apoyar al autor con cripto — **TON (Toncoin)**:

```
UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB
```

[**💎 Enviar TON →**](https://app.tonkeeper.com/transfer/UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB)

---

## 👤 Autor y derechos

**Autor:** Daniil Oskin · **Universe Music Records**

© Todos los derechos reservados. La modificación, alteración y distribución del programa — **solo con acuerdo del autor-desarrollador**.

- ✈️ Telegram: **[@universemusicrecords](https://t.me/universemusicrecords)**
- ✉️ Email: **doskin50@gmail.com**

<div align="center">

<br>

**¿Te gustó? Deja una ⭐ — ayuda a que otros encuentren el proyecto.**

<br>

<sub>MiniLab Key Deck © Universe Music Records · Arturia y MiniLab son marcas de Arturia. Fortnite — Epic Games. Este proyecto no está afiliado a Arturia ni a Epic Games.</sub>

</div>
