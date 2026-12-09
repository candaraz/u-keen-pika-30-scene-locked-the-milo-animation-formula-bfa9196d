import os

ENTRY = (
    "MILO SCENE-LOCK: paste verbatim, change only [ACTION].\n"
    "CHARACTER: 'Milo, small orange tabby cat, cream muzzle/chest/paws, 3 dark forehead "
    "stripes, round amber eyes, pink nose, teal scarf, head:body 1:2, 2D storybook, ink outline' + character sheet, seed 4217, IP-Adapter 0.85, ControlNet 0.6. "
    "Negative: extra limbs, collar change, realistic fur, text.\n"
    "SOUND: rain bed -18dB, Rain Lantern hum 220Hz -24dB, felt-piano C-E-G motif each "
    "scene, same Milo chirp sample, no dialogue.\n"
    "TOOLS: Midjourney v6 --cref sheet --cw 100 --ar 16:9 --style raw; Runway Gen-4 "
    "image-to-video 5s/scene, camera motion 3, seed 4217; Topaz 2x; Premiere 24fps, "
    "teal-orange LUT 35%, grain 8%, glow bloom 12%.\n"
    "SCENES: 1) 0-5s rainy street wide, Milo under awning, lantern dark. 2) 5-10s paw "
    "close-up touches Rain Lantern, hum starts. 3) 10-15s glow spreads, rain turns gold, "
    "tracking shot. 4) 15-20s Milo carries lantern home, pull-back, motif resolves.\n"
    "QC: regenerate same seed if stripes/scarf/eyes/proportions drift."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
