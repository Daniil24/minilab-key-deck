# -*- coding: utf-8 -*-
"""CLI for the MIDI->keyboard mapper.

  python run.py list                  list MIDI inputs
  python run.py monitor [device]      print incoming MIDI (learn note numbers)
  python run.py run [config.json]     run the mapper (Ctrl+C to stop)
"""
import sys, time
import midiin, engine

DEFAULT_DEVICE = "Minilab3 MIDI"

def cmd_list():
    print("MIDI inputs:")
    for i, name in midiin.list_inputs():
        print(f"  [{i}] {name}")

def _pick(device):
    idx = midiin.find_input(device or DEFAULT_DEVICE)
    if idx is None:
        # fall back to first input that isn't a THRU/loopback
        for i, name in midiin.list_inputs():
            if "thru" not in name.lower():
                return i, name
    if idx is None:
        raise SystemExit("No MIDI input found. Connect a controller.")
    return idx, dict(midiin.list_inputs()).get(idx, str(idx))

def cmd_monitor(device=None):
    idx, name = _pick(device)
    print(f"Monitoring '{name}'  (Ctrl+C to stop). Press keys/pads/knobs...")
    inp = midiin.MidiInput(idx)
    try:
        while True:
            for ev in inp.poll():
                cid = midiin.binding_id(ev)
                print(f"  {ev['type']:9} id={cid:10} ch={ev['ch']:2} d1={ev['d1']:3} d2={ev['d2']:3}")
            time.sleep(0.002)
    except KeyboardInterrupt:
        pass
    finally:
        inp.close()

def cmd_run(config="config.json"):
    m = engine.Mapper().load_file(config)
    idx, name = _pick(m.device)
    print(f"Running mapper on '{name}' with {len(m.bindings)} binding(s). Ctrl+C to stop.")
    inp = midiin.MidiInput(idx)
    try:
        while True:
            for ev in inp.poll():
                m.handle(ev)
            time.sleep(0.001)
    except KeyboardInterrupt:
        pass
    finally:
        m.release_all()
        inp.close()
        print("\nStopped, all keys released.")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    {"list": lambda: cmd_list(),
     "monitor": lambda: cmd_monitor(arg),
     "run": lambda: cmd_run(arg or "config.json")}.get(cmd, cmd_list)()
