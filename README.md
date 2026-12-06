# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/putriwindiasty22/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/putriwindiasty22/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the [make.fun bounty "Best AI Video Formula for Animation — Lock Character, Sound & Quality"](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

Referral code: `j9d1a2d9`

## What it is

A compact, repeatable formula for AI animation video — the "Milo Formula" — that locks one character, one sound, and one look across every scene, applied scene by scene to the example story *Milo the Orange Cat and the Rain Lantern*.

- **Character lock:** character sheet + fixed seed `424242` + reference image `milo_ref.png` carried into every scene.
- **Sound lock:** one ElevenLabs voice per character, stated SFX levels, and a piano music plan mixed to −14 LUFS.
- **Quality lock:** 1080×1920, 24fps, one Pixar-style 3D look, 5600K light, and capped motion settings.

Tool chain: Midjourney v7 (reference image) → Pika 2.2 (scene clips) → ElevenLabs (voices) → DaVinci Resolve (mix, grade, export).

## Run

```sh
python3 main.py
```

Writes the formula text to `/output/entry.txt` (UTF-8, 1–1000 characters).

## License

MIT — see [LICENSE](LICENSE).
