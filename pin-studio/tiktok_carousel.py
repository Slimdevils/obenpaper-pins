"""TikTok photo carousels — 1080×1920 JPEG slides (TikTok refuses PNG).

A carousel is NOT a product slideshow (Luc: ad-style doesn't work). It is a
useful "how I do it" post where the real pages are the proof. Facts come from
the subject's catalogue entry only. Posted as a draft through the photo
endpoint (MEDIA_UPLOAD, images pulled from obenpaper.com — verified prefix).

    python pin-studio/tiktok_carousel.py well-read-tbr [--outdir DIR]
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tiktok_story import CREAM, INK, MUTED, H, W, badge, books, font, hexrgb, text_block  # noqa: E402

STUDIO = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(STUDIO)


def page(img, path, y, width=840):
    pg = Image.open(path).convert("RGB")
    h = int(pg.height * width / pg.width)
    pg = pg.resize((width, h))
    frame = Image.new("RGBA", (width + 36, h + 36), (40, 34, 31, 255))
    frame.paste(pg, (18, 18))
    img.alpha_composite(frame, (494 - frame.width // 2, y))  # centred on the safe zone (x 48–940)
    return y + frame.height


def step(img, n, title, sub, acc):
    d = ImageDraw.Draw(img)
    d.ellipse((90, 330, 180, 420), fill=acc + (255,))  # inside the safe zone (y ≥ 320)
    d.text((135, 375), str(n), font=font("bold", 52), fill=(255, 255, 255, 255), anchor="mm")
    text_block(img, title, "serif", 78, INK, 520)
    text_block(img, sub, "sans", 44, MUTED, 655, maxw=820)


CAROUSELS = {
    "well-read-tbr": dict(
        product="Well Read", tag="reading journal", accent="#A94E28",
        slides=[
            ("hook", "how I'm finally reading my TBR pile next year", "a system, not a resolution"),
            ("step", 1, "Get the pile onto paper", "Every unread book you own, in one list.", "04.jpg"),
            ("step", 2, "One spine per book", "Fifty spines. Colour one each time you finish.", "03.jpg"),
            ("step", 3, "Goals, not streaks", "Goals for the year, on one page.", "02.jpg"),
            ("step", 4, "Log it lightly", "One line per book. That's it.", "06.jpg"),
            ("end",),
        ],
        end=["tablet: 17 linked spreads", "print: A4 + US Letter"]),
    # 15 Nov 2026 — Thursday 19/26 Nov slot. Facts: catalogue "well-dreamt" only.
    # The light moonstone accent is too pale for text on cream: the dark shade is used.
    "well-dreamt-remember": dict(
        product="Well Dreamt", tag="dream journal", accent="#8A6890", previews="well-dreamt", hook_art="moon",
        slides=[
            ("hook", "how I finally remember my dreams", "write it before it fades"),
            ("step", 1, "Before your phone", "A morning entry: what you remember, people, places, feelings.", "05.jpg"),
            ("step", 2, "Draw what won't fit", "Some dreams are easier to sketch than to describe.", "06.jpg"),
            ("step", 3, "Keep the fragments", "Only a bit left? Write the bit. It still counts.", "07.jpg"),
            ("step", 4, "Your own symbol index", "No dream dictionary: your symbols mean what they mean to you.", "03.jpg"),
            ("end",),
        ],
        end=["undated, 21 pages", "tablet + A4 + US Letter"]),
    # 6 Dec 2026 — Thursday 10 Dec slot. Pairs with the Backlog tool video (5 Dec,
    # best video so far). Facts: catalogue "gaming-tracker" only; previews = PDF journal.
    "gaming-backlog": dict(
        product="Gaming Tracker", tag="game log & backlog", accent="#5A4FCF", previews="gaming-tracker",
        slides=[
            ("hook", "how I'm actually clearing my gaming backlog", "no guilt, just a system"),
            ("step", 1, "One list for the pile", "Everything waiting for you, why you want it, and a priority.", "08.jpg"),
            ("step", 2, "Can't choose? Roll for it", "Number the backlog, roll a die, play what comes up.", "09.jpg"),
            ("step", 3, "One game at a time", "Now playing: progress, hours, and what's up next.", "04.jpg"),
            ("step", 4, "Log it when it's beaten", "Title, platform, hours, your rating and a tick.", "05.jpg"),
            ("end",),
        ],
        end=["30-page journal + 13-tab spreadsheet", "undated · tablet + A4 + US Letter"],
        end_title="Gaming Tracker by Obenpaper", no_badge=True),
    # 14 Dec 2026 — Thursday 17 Dec slot. Facts: catalogue "clear-head" only
    # (dump, sort, act; dump by life area; sort page; 20 pages; tablet + A4 + US Letter).
    "clear-head-dump": dict(
        product="Clear Head", tag="brain dump journal", accent="#A24FB8", previews="clear-head", hook_art="notes",
        slides=[
            ("hook", "how I empty my head when it's too full", "dump, sort, act"),
            ("step", 1, "Dump it all out", "Everything on your mind, in any order. Don't organise it yet.", "04.jpg"),
            ("step", 2, "Stuck? Go area by area", "Work, home, people, money, health, ideas. One corner at a time.", "06.jpg"),
            ("step", 3, "Give every line a home", "Do now, do soon, schedule, ask, keep as an idea, or let it go.", "07.jpg"),
            ("step", 4, "Then act on the few", "Pull the real next steps onto your list. The rest can wait.", "02.jpg"),
            ("end",),
        ],
        end=["a brain dump journal, 20 pages", "tablet + A4 + US Letter"],
        end_title="Clear Head by Obenpaper", no_badge=True),
    # 20 Dec 2026 — New Year carousel (Thu 24 Dec already holds the 18:00 advent post,
    # slot to be chosen by Luc). Facts: catalogue "habit-tracker" only (undated, habit
    # foundations, monthly grid, "consistency beats intensity", 18 pages, tablet + A4 + US Letter);
    # step wording from its "How to use this tracker" page.
    "habit-tracker-january": dict(
        product="Habit Tracker", tag="habit tracker", accent="#1F6E62", previews="habit-tracker", hook_art="grid",
        slides=[
            ("hook", "how I'm keeping my habits past January", "a system, not a resolution"),
            ("step", 1, "Three to six, not twelve", "Fewer is better: the handful you can actually keep.", "03.jpg"),
            ("step", 2, "Write down why", "Each habit, the reason it matters, and the days you'll do it.", "04.jpg"),
            ("step", 3, "One square a day", "Fill it in when you do it. Aim for the longest chain.", "05.jpg"),
            ("step", 4, "Review, don't judge", "A missed day isn't failure, it's data. Adjust and keep going.", "02.jpg"),
            ("end",),
        ],
        end=["undated: reuse it any month, any year", "18 pages · tablet + A4 + US Letter"],
        end_title="Habit Tracker by Obenpaper", no_badge=True),
}


def render(key, outdir):
    c = CAROUSELS[key]
    acc = hexrgb(c["accent"])
    prev = os.path.join(STUDIO, "previews", c.get("previews") or (key.split("-tbr")[0] if key.startswith("well-read") else key), "tablet")
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for i, s in enumerate(c["slides"], 1):
        img = Image.new("RGBA", (W, H), CREAM + (255,))
        if s[0] == "hook":
            text_block(img, s[1], "italic", 104, INK, 560)
            text_block(img, s[2], "hand", 76, acc, 860)
            if c.get("hook_art") == "moon":
                d = ImageDraw.Draw(img)
                d.ellipse((400, 1000, 680, 1280), fill=acc + (255,))
                d.ellipse((470, 960, 750, 1240), fill=CREAM + (255,))
                for sx, sy, r in ((720, 1040, 9), (770, 1110, 6), (690, 1180, 5)):
                    d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=acc + (255,))
            elif c.get("hook_art") == "notes":
                import random
                rnd = random.Random(7)
                for k in range(7):
                    note = Image.new("RGBA", (300, 210), (255, 255, 255, 255))
                    nd = ImageDraw.Draw(note)
                    nd.rectangle((0, 0, 299, 209), outline=acc + (255,), width=4)
                    for ly in range(50, 200, 34):
                        nd.line((24, ly, 24 + rnd.randint(150, 250), ly), fill=(180, 170, 160, 255), width=5)
                    note = note.rotate(rnd.uniform(-24, 24), expand=True, resample=Image.BICUBIC)
                    img.alpha_composite(note, (494 - note.width // 2 + rnd.randint(-170, 170), 1160 + rnd.randint(-30, 100) - note.height // 2))
            elif c.get("hook_art") == "grid":
                d = ImageDraw.Draw(img)
                cols, rows, sz, gap = 7, 4, 84, 14
                x0 = 494 - (cols * sz + (cols - 1) * gap) // 2
                filled = 19  # a chain with one gap, to match "a missed day is data"
                for k in range(cols * rows):
                    r, cc = divmod(k, cols)
                    box = (x0 + cc * (sz + gap), 1000 + r * (sz + gap), x0 + cc * (sz + gap) + sz, 1000 + r * (sz + gap) + sz)
                    on = k < filled and k != 11
                    d.rounded_rectangle(box, radius=14, fill=(acc + (255,)) if on else (255, 255, 255, 255), outline=acc + (255,), width=4)
            else:
                books(img, 390, 1420, 11, acc, seed=2)
            text_block(img, "swipe for the system", "bold", 48, MUTED, 1500)
        elif s[0] == "step":
            step(img, s[1], s[2], s[3], acc)
            page(img, os.path.join(prev, s[4]), 760)
        else:
            text_block(img, "the whole system lives in one journal", "italic", 76, INK, 520)
            page(img, os.path.join(prev, "01.jpg"), 660, width=760)
            text_block(img, c.get("end_title") or f"{c['product']} · by Obenpaper", "bold", 52, INK, 1330, maxw=900)
            text_block(img, c["end"][0], "sans", 40, MUTED, 1400)
            text_block(img, c["end"][1], "sans", 40, MUTED, 1450)
            text_block(img, "search ObenPaper on Etsy", "bold", 50, acc, 1525)
        if not c.get("no_badge"):  # badge sits above y 320, outside the safe zone
            badge(img, c["product"], c["tag"], acc)
        p = os.path.join(outdir, f"{key}-{i:02d}.jpg")
        img.convert("RGB").save(p, quality=84)
        paths.append(p)
    return paths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("key", choices=list(CAROUSELS))
    ap.add_argument("--outdir", default=os.path.join(ROOT, "tiktok", "review"))
    a = ap.parse_args()
    print("\n".join(render(a.key, a.outdir)))


if __name__ == "__main__":
    main()
