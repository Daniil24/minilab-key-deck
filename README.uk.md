<div align="center">

<img src="docs/uk/banner.png" alt="MiniLab Key Deck" width="100%">

<h1>MiniLab&nbsp;Key&nbsp;Deck</h1>

**Грай у ритм-ігри (Fortnite Festival та ін.) на MIDI-клавішах і педах — з живою світломузикою.**

<br>

[![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=flat-square&logo=windows&logoColor=white)](../../releases/latest)
[![Реліз](https://img.shields.io/github/v/release/Daniil24/minilab-key-deck?style=flat-square&color=7c5cff&label=реліз)](../../releases/latest)
[![Завантаження](https://img.shields.io/github/downloads/Daniil24/minilab-key-deck/total?style=flat-square&color=22c55e&label=завантажень)](../../releases)
[![Зірки](https://img.shields.io/github/stars/Daniil24/minilab-key-deck?style=flat-square&color=f0dc00)](../../stargazers)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)](#-збірка-з-вихідників)
[![Telegram](https://img.shields.io/badge/Telegram-@universemusicrecords-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/universemusicrecords)
[![© All rights reserved](https://img.shields.io/badge/©-All%20rights%20reserved-171225?style=flat-square)](#-автор-і-права)

[Русский](README.md) · [English](README.en.md) · 🌍 **Українська** · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md)

`Arturia MiniLab 3` · `MIDI to keyboard` · `Fortnite Festival` · `osu!` · `Clone Hero` · `rhythm games` · `MIDI controller` · `pad light show` · `key mapper`

<br>

### [⬇️&nbsp;&nbsp;Завантажити MiniLabKeyDeck.exe&nbsp;&nbsp;→](../../releases/latest)

<br>

<img src="docs/uk/ui.png" alt="Інтерфейс MiniLab Key Deck" width="720">

</div>

---

## ✨ Що це

**MiniLab Key Deck** перетворює MIDI-контролер (насамперед **Arturia MiniLab 3**, але підійде **будь-який** MIDI) на клавіатуру для **ритм-ігор**. Натискання клавіші/педа на контролері → натискання клавіші на ПК. Плюс — **жива світломузика** на RGB-педах MiniLab, що реагує на звук із комп'ютера.

- 🎹 Грай у **Fortnite Festival**, **osu!**, **Clone Hero** та ін. клавішами й педами.
- 💡 Педи **переливаються під музику** (бас розганяє райдугу, хай-хети спалахують білим).
- 📦 Один **`.exe`**, усе всередині. Без підписки, без хмари, працює офлайн.

---

## 🚀 Швидкий старт

1. Завантаж **[`MiniLabKeyDeck.exe`](../../releases/latest)** — встановлення не потрібне.
2. Підключи MiniLab (або інший MIDI-контролер) через USB.
3. Відкрий застосунок → обери профіль гри → натисни **«Запустити маппінг»** → грай.

> 💡 Якщо у грі натискання не проходять — запусти **гру та застосунок від імені адміністратора** (потрібно для ігор з анти-читом).

---

## 🎛 Можливості

| | Функція | Опис |
|---|---|---|
| 🎯 | **Маппінг будь-якої клавіші** | Кожній клавіші/педу — своя кнопка на клавіатурі (або комбо `shift+a`). Режими **Hold** (тримається для довгих нот) і **Tap** (швидкий тик). |
| 🎓 | **MIDI-Learn** | Натиснув контрол на пристрої → призначив клавішу. Працює з будь-яким MIDI-контролером. |
| 🎚 | **Velocity-зони** | Одна нота шле **різні клавіші за силою натискання**: слабко → одна, сильно (вище порогу) → інша. |
| 🎛 | **Крутилки, фейдери, pitch/mod** | Признач на **колесо миші**, **системну гучність** або **клавіші за напрямком** (вправо/вліво). |
| 🎹 | **Індикатор октави** | Показує **активну октаву** MiniLab у реальному часі: підсвічує активні клавіші, прокручує піаніно, мітка діапазону. |
| 💡 | **Світломузика на педах** | RGB-педи реагують на звук із ПК: бігуча райдуга, розгін на басу, білі спалахи на хай-хетах. |
| 🗂 | **Профілі та пресети** | Готові розкладки: **Fortnite Festival (4/5 ліній)**, **osu! mania (4K)**, **osu! (Z-X)**, **Clone Hero**. Миттєве перемикання, свої профілі — без обмежень. |
| 🖥 | **Трей + глобальний хоткей** | Згортається в трей (MIDI працює фоном). **Ctrl+Alt+M** — увімк/вимк маппінг звідусіль, навіть у грі. |
| 🌍 | **6 мов** | Русский, English, Українська, Deutsch, Español, Français — інтерфейс і навчання. |
| 💾 | **Надійне збереження** | Усі зміни пишуться атомарно — дані не втрачаються при краші/вимкненні ПК. |
| 🎬 | **Анімації** | Плавний запуск та анімація закриття. Навчання з 13 кроків при першому запуску. |

---

## 🎹 Підтримувані пристрої

- **Arturia MiniLab 3** — повна підтримка: 25 клавіш, 8 RGB-педів (світломузика), крутилки/фейдери, pitch/mod, індикатор октави.
- **Будь-який MIDI-контролер** — клавіші, педи, CC-контроли маппляться через MIDI-Learn. Піаніно в застосунку покриває **весь діапазон** (годиться і для 88-клавішних).

> Світломузика на педах реалізована для MiniLab 3 (Arturia SysEx). Маппінг клавіш працює з будь-яким MIDI-пристроєм.

---

## 🧩 Як призначати

**Клавіші та педи:** клікни пед/клавішу на екрані (або **MIDI-Learn** → натисни контрол на пристрої) → натисни клавішу, що використовується у грі → обери **Hold/Tap** → Збережи.

**Velocity-зони:** у вікні призначення увімкни «Різні клавіші за силою натискання», задай другу клавішу й поріг.

**Крутилки/фейдери/pitch:** **MIDI-Learn** → покрути контрол → обери дію: **Клавіші** (вгору/вниз), **Колесо миші** або **Гучність**.

**Приклад (Fortnite Festival, 5 ліній):**

| Контрол | → Клавіша |
|---|---|
| Клавіші/педи 1–5 | `D` `F` `J` `K` `L` |
| Пед овердрайву | `Space` |

---

## 💡 Світломузика

Натисни **«Світломузика на педах»** — 8 RGB-педів оживають під звук із ПК:
- 🌈 бігуча райдуга по педах,
- 💥 розгін райдуги на **бас-удар**,
- ⚪ білі спалахи на **хай-хети**,
- 🔈 авто-підстроювання під гучність.

Працює **одночасно** з маппінгом — граєш і педи переливаються.

---

## 🛠 Збірка з вихідників

```bash
python -m venv .venv
.venv\Scripts\pip install numpy soundcard pygame pywebview pystray pillow pyinstaller

.venv\Scripts\pyinstaller --onefile --windowed --name "MiniLab Key Deck" --icon app_icon.ico ^
  --add-data "web;web" ^
  --collect-all pygame --collect-all soundcard --collect-all webview ^
  --collect-all clr_loader --collect-all pystray ^
  --hidden-import webview.platforms.winforms --hidden-import clr app.py
```

### ⚙️ Як влаштовано
- Рушій — **Python**; інтерфейс — **HTML/CSS/JS в Edge WebView2** через `pywebview`. Усе в одному процесі.
- Ввід MIDI — `pygame.midi`; вивід на педи — **Arturia SysEx** (`F0 00 20 6B 7F 42 02 01 16 …`).
- Впорскування клавіш — **scancode SendInput** (ігри/анти-чит бачать справжню клавіатуру), колесо/гучність — mouse/media SendInput.
- Захоплення звуку — WASAPI loopback (`soundcard`) + FFT/onset (`numpy`). Трей — `pystray`. Глобальний хоткей — `RegisterHotKey`.
- Профілі/налаштування зберігаються в `%APPDATA%\MiniLab Key Deck` (атомарний запис).

---

## 💜 Підтримати проєкт

Проєкт безкоштовний. Якщо він тобі допоміг — можна підтримати автора криптою **TON (Toncoin)**:

```
UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB
```

[**💎 Надіслати TON →**](https://app.tonkeeper.com/transfer/UQAK1sIJqPVn9ND8JTOEUlrBFyAiVU0j6IiiXczTM7YmX4CB)

---

## 👤 Автор і права

**Автор:** Оськін Даниїл Андрійович · **Universe Music Records**

© Усі права захищені. Переробка, зміна та поширення програми — **лише за погодженням з автором-розробником**.

- ✈️ Telegram: **[@universemusicrecords](https://t.me/universemusicrecords)**
- ✉️ Email: **doskin50@gmail.com**

<div align="center">

<br>

**Сподобалось? Постав ⭐ — це допомагає іншим знайти проєкт.**

<br>

<sub>MiniLab Key Deck © Universe Music Records · Arturia і MiniLab — торговельні марки Arturia. Fortnite — Epic Games. Проєкт не афілійований з Arturia чи Epic Games.</sub>

</div>
