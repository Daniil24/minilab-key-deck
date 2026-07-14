# -*- coding: utf-8 -*-
"""Audio-reactive light show on the 8 MiniLab 3 pads.
Flowing rainbow + bass-hit speed surge + random white hi-hat sparkles.

IMPORTANT: pygame.midi cannot REOPEN a device after close ("Invalid device
ID"), so we open the pad output + audio ONCE (on first activation) and keep
them for the whole run; while inactive we just clear the pads (port stays open).
"""
import time, colorsys, warnings, random
import numpy as np
import soundcard as sc
from padlight import Pads

warnings.filterwarnings("ignore")
SR = 48000
BLOCK = 1024
NB = 8

def loopback_mic():
    try:
        return sc.get_microphone(sc.default_speaker().name, include_loopback=True)
    except Exception:
        ms = [m for m in sc.all_microphones(include_loopback=True) if m.isloopback]
        return ms[0] if ms else None

_edges = np.logspace(np.log10(40), np.log10(16000), NB + 1)
def band_bins(sr, n):
    freqs = np.fft.rfftfreq(n, 1.0 / sr)
    out = []
    for k in range(NB):
        sel = np.where((freqs >= _edges[k]) & (freqs < _edges[k + 1]))[0]
        out.append(sel if len(sel) else np.array([np.argmin(np.abs(freqs - _edges[k]))]))
    return out

def run(active=lambda: True, stop=lambda: False, gain=1.0):
    # stay idle (port free) until the light show is first switched on
    while not stop() and not active():
        time.sleep(0.1)
    if stop():
        return
    # open the pad output ONCE and keep it
    pads = Pads()
    tries = 0
    while not pads.ok and not stop() and tries < 25:
        time.sleep(0.2); pads = Pads(); tries += 1
    if not pads.ok:
        return
    mic = loopback_mic()
    if mic is None:
        pads.close(); return

    bins = band_bins(SR, BLOCK)
    win = np.hanning(BLOCK)
    lvl = np.zeros(NB)
    peak = 1e-3
    bass_avg = high_avg = 1e-3
    prev_high = 0.0
    phase = beat_env = speed_env = 0.0
    white = np.zeros(NB)
    last_beat = last_hat = 0.0
    last_sent = [None] * 8
    t_prev = time.time()
    cleared = False

    try:
        with mic.recorder(samplerate=SR, channels=2, blocksize=BLOCK) as rec:
            while not stop():
                data = rec.record(numframes=BLOCK)
                if data is None or len(data) < BLOCK:
                    continue
                if not active():                      # paused: clear once, keep port
                    if not cleared:
                        pads.clear(); last_sent = [None] * 8; cleared = True
                    continue
                cleared = False

                now = time.time()
                dt = min(0.1, now - t_prev); t_prev = now
                mono = data.mean(axis=1) if data.ndim > 1 else data
                spec = np.abs(np.fft.rfft(mono * win))
                raw = np.array([np.sqrt(float(np.mean(spec[b])) + 1e-9) for b in bins]) * gain
                for i in range(NB):
                    a = 0.7 if raw[i] > lvl[i] else 0.22
                    lvl[i] += (raw[i] - lvl[i]) * a

                overall = float(lvl.mean())
                peak = max(overall, peak * 0.997, 1e-3)
                energy = min(1.0, overall / peak)

                # BASS hit -> speed surge + brightness pulse
                bass = float(lvl[0] + lvl[1])
                bass_avg = bass_avg * 0.93 + bass * 0.07
                if bass > bass_avg * 1.28 and bass > peak * 0.10 and now - last_beat > 0.12:
                    speed_env = 1.0; beat_env = 1.0; last_beat = now

                # HI-HAT flux -> 2 random pads flash white
                high = float(lvl[5] + lvl[6] + lvl[7])
                high_avg = high_avg * 0.88 + high * 0.12
                flux = high - prev_high; prev_high = high
                if flux > 0 and high > high_avg * 1.25 and high > peak * 0.05 and now - last_hat > 0.05:
                    for i in random.sample(range(NB), 2):
                        white[i] = 1.0
                    last_hat = now

                speed_env = max(0.0, speed_env - dt * 3.0)
                beat_env = max(0.0, beat_env - dt * 4.0)
                white = np.maximum(0.0, white - dt * 3.2)
                phase = (phase + (0.08 + 1.5 * speed_env) * dt) % 1.0

                cols = []
                for i in range(NB):
                    w = float(white[i])
                    if w > 0.15:
                        val = 0.55 + 0.45 * w
                        r = g = b = 127 * val
                    else:
                        h = (phase + i * 0.12) % 1.0
                        v = min(1.0, 0.40 + 0.30 * energy + 0.30 * beat_env)
                        r, g, b = colorsys.hsv_to_rgb(h, 1.0, v)
                        r, g, b = r * 127, g * 127, min(127, b * 127 * 1.5)
                    cols.append((r, g, b))

                for i, (r, g, b) in enumerate(cols):
                    key = (int(r) >> 2, int(g) >> 2, int(b) >> 2)
                    if last_sent[i] != key:
                        pads.set(i, r, g, b)
                        last_sent[i] = key
    except Exception:
        pass
    finally:
        pads.close()


if __name__ == "__main__":
    run(active=lambda: True)
