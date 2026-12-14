#!/usr/bin/env python3
"""Lock-Look: writes one reusable AI video character-consistency formula.

The formula is held as named sections so each rule stays checkable:
bible (identity anchors), shot template, continuity lock, voice-first
sound, finish, and a troubleshooting ladder. Output is deterministic.
"""
import os

SECTIONS = {
    "title": "LOCK-LOOK:Nia",
    "bible": (
        "1 BIBLE,never edit:front/side/3-4/back,6 expr,4 poses,hands."
        "Paste:'Nia 8,3.5-head,round face,amber eyes,L-cheek mole,"
        "black bob+red clip,teal hoodie,cream shorts,red shoes,flat cel'"
        "#0F766E/#FFF7E0/#DC2626;ref_*.png."
    ),
    "shot": (
        "2 SHOT:[anchor]+[action+expression]+[place+3 props]+"
        "[35mm eye-level,move]+[light dir/temp]+style."
        "Neg:new face/outfit,hair change,extra fingers,morph,text."
        "3-5s,1 action."
    ),
    "lock": (
        "3 LOCK:same model/seed;refs face.8/body.6,"
        "LoRA/adapter.7 if offered;wardrobe/prop/BG fixed;"
        "board>keyframes>img2vid;last=next first,match eyeline/direction."
        "Gate 1/mid/last:mole,clip,palette,proportions or reject."
    ),
    "voice": (
        "4 VOICE FIRST:1 profile(girl8,bright,lisp,150wpm),"
        "same TTS+seed,<=12 words,.3s pauses;animate to audio,"
        "visemes,check p/b/m.Ambience-24dB,music-18dB ducked,"
        "SFX visible action,-14LUFS."
    ),
    "finish": (
        "5 FINISH:edit>deflicker>inpaint hands/eyes>"
        "2x upscale last>24fps>grade.1080x1920 H.264 AAC192k."
    ),
    "fix": (
        "FIX drift>ref up,motion down;swap>anchor+neg;"
        "lip>shorten,audio+-2f;flicker>seed-lock/deflicker."
    ),
}

ORDER = ["title", "bible", "shot", "lock", "voice", "finish", "fix"]


def formula():
    return "\n".join(SECTIONS[name] for name in ORDER) + "\n"


def main():
    text = formula()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
