# -*- coding: utf-8 -*-
"""Interactive MIDI-learn: press a key/pad on the controller, then type the PC
key to bind to it. Saves to config.json. Run:  python learn.py"""
import time, sys
import midiin, engine

NOTES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def note_name(cid):
    if cid.startswith("n"):
        _ch, n = cid[1:].split(":"); n = int(n)
        return f"{NOTES[n%12]}{n//12 - 1}"
    return cid

def wait_press(inp):
    """Block until a NOTE_ON (key/pad) or CC>=64, return its id (+ human name)."""
    while True:
        for ev in inp.poll():
            if ev["type"] == midiin.NOTE_ON and ev["d2"] > 0:
                cid = midiin.binding_id(ev)
                return cid
            if ev["type"] == midiin.CC and ev["d2"] >= 64:
                return midiin.binding_id(ev)
        time.sleep(0.003)

def main():
    cfg = "config.json"
    m = engine.Mapper().load_file(cfg)
    idx = midiin.find_input(m.device) or midiin.find_input("Minilab3")
    if idx is None:
        print("MIDI device not found. Plug in the controller."); return
    name = dict(midiin.list_inputs()).get(idx)
    inp = midiin.MidiInput(idx)
    print(f"Learning on '{name}'. {len(m.bindings)} existing binding(s).")
    print("Press a key/pad on the controller, then type the PC key.")
    print("PC key examples: g | space | left | shift+a | ctrl+shift+g")
    print("Add ' tap' for a quick tap (default is hold).  Empty = skip.  Ctrl+C = save & exit.\n")
    try:
        while True:
            cid = wait_press(inp)
            # drain the note-off / extra events
            time.sleep(0.15); inp.poll()
            cur = m.bindings.get(cid)
            cur_s = f"  (now: {cur['key']} [{cur['mode']}])" if cur else ""
            ans = input(f"  {note_name(cid):5} [{cid}] ->{cur_s}  PC key: ").strip()
            if not ans:
                print("    skipped"); continue
            if ans.lower() in ("del", "delete", "-", "unbind"):
                m.unbind(cid); print("    unbound"); continue
            mode = "hold"
            if ans.lower().endswith(" tap"):
                mode = "tap"; ans = ans[:-4].strip()
            try:
                engine.K.parse(ans)  # validate key names
                for k in engine.K.parse(ans):
                    engine.K._key(k)
            except Exception as e:
                print(f"    invalid key: {e}"); continue
            m.bind(cid, ans, mode=mode)
            print(f"    bound {note_name(cid)} -> {ans} [{mode}]")
    except KeyboardInterrupt:
        pass
    finally:
        inp.close()
        m.save_file(cfg)
        print(f"\nSaved {len(m.bindings)} binding(s) to {cfg}.")
        print("Play with:  python run.py run")

if __name__ == "__main__":
    main()
