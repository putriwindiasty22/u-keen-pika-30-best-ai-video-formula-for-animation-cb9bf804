#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
"""
import os

ENTRY = """THE MILO FORMULA: one character, one sound, one look.

TEMPLATE: "Pixar-style 3D, [CHAR], [ACTION], [SETTING], warm light, 9:16, 24fps, seed 424242" - fill brackets.

CHARACTER LOCK: Milo="orange tabby, big green eyes, blue knitted scarf". milo_ref.png once (Midjourney v7, --ar 9:16 --seed 424242); same ref+seed every Pika 2.2 scene. Reject scarf/eye drift.

SOUND LOCK: one voice per character. Milo=ElevenLabs "Milo-Warm" (0.45/0.80). Rain -18dB, piano 72BPM C major -24dB, chimes. Mix in DaVinci to -14 LUFS.

QUALITY LOCK: 1080x1920, 24fps, 5600K light, moves <=2s, motion brush 3/10, no whip pans.

WORKFLOW: 1) lock sheet/ref/seed; 2) storyboard; 3) 5s clips; 4) voice+SFX+music; 5) LUT "Warm Lantern", H.264.

SCENES: 1) Milo walks in rain, lantern unlit, piano only. 2) Lantern glows gold, rain turns to sparkles, chimes. 3) Milo shares light under one umbrella.

CARRY-OVER: same ref, seed, voices, LUT, mix each scene; check scarf, eyes, light, motif at each boundary."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
