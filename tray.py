# -*- coding: utf-8 -*-
"""System-tray icon for MiniLab Key Deck (pystray, win32 backend)."""
import colorsys
import pystray
from pystray import Menu, MenuItem
from PIL import Image, ImageDraw


def icon_image(size=64):
    img = Image.new("RGBA", (size, size), (13, 13, 21, 255))
    d = ImageDraw.Draw(img)
    hues = [0.0, 0.10, 0.30, 0.55, 0.75, 0.92, 0.15, 0.45, 0.65]
    pad = max(4, size // 10)
    gap = max(3, size // 16)
    cell = (size - 2 * pad - 2 * gap) // 3
    k = 0
    for r in range(3):
        for c in range(3):
            x = pad + c * (cell + gap)
            y = pad + r * (cell + gap)
            rr, gg, bb = colorsys.hsv_to_rgb(hues[k], 0.95, 1.0); k += 1
            d.rounded_rectangle([x, y, x + cell, y + cell], radius=max(2, cell // 5),
                                fill=(int(rr * 255), int(gg * 255), int(bb * 255), 255))
    return img


def make_tray(app, on_show, on_quit, s):
    def map_text(item):
        return ("■  " + s.get("stop", "Stop")) if app.mapping_enabled else ("▶  " + s.get("start", "Start"))

    def toggle_map(icon, item):
        app.mapping_enabled = not app.mapping_enabled
        if not app.mapping_enabled:
            try: app.mapper.release_all()
            except Exception: pass

    def toggle_lights(icon, item):
        app.lights_on = not app.lights_on
        try: app._save_settings()
        except Exception: pass

    menu = Menu(
        MenuItem(s.get("title", "MiniLab Key Deck"), on_show, default=True),
        Menu.SEPARATOR,
        MenuItem(map_text, toggle_map),
        MenuItem(s.get("lights", "Light show"), toggle_lights, checked=lambda i: app.lights_on),
        Menu.SEPARATOR,
        MenuItem(s.get("tray_show", "Show window"), on_show),
        MenuItem(s.get("tray_quit", "Quit"), on_quit),
    )
    return pystray.Icon("minilab_key_deck", icon_image(), s.get("title", "MiniLab Key Deck"), menu)
