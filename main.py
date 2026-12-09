#!/usr/bin/env python3
"""Entry for make.fun bounty: Scene-Locked: The Milo Animation Formula"""
import os

TEXT = "MILO SCENE-LOCK FORMULA — 'The Rain Lantern'\nLOCK CARD (paste verbatim, every scene): 'Milo, a small orange tabby, amber eyes, red scarf, paper lantern; watercolour storybook, 16:9, 24fps, seed 7717, ref milo_lock.png.'\nCHARACTER: same lock card + seed + ref in every prompt; never redescribe Milo; scarf stays red, eyes stay amber.\nSOUND: rain bed throughout; music-box motif 60 BPM; lantern hum 432Hz from scene 2; Milo's meow, one voice (milo_soft_02).\nQUALITY: warm lantern gold vs cool blue rain; soft rim light; slow push-in only; no text, no watermark.\nWORKFLOW: 1) prompt from template, change ACTION only 2) 3 takes, keep the one matching lock card 3) lay sound 4) frame-match vs previous scene.\nTOOLCHAIN: Kling/Runway (seed+ref), 5s/scene, 1080p; DaVinci + Audacity; H.264.\nSCENES: 1) Milo under a shop awning, rain, lantern dark. 2) Lantern lights gold; rain turns to sparks. 3) Milo crosses the bridge, glow leads. 4) Milo shares the lantern with two kittens; hum + music box swell."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
