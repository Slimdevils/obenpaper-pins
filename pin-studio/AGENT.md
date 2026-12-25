# Weekly pin agent — procedure

Claude runs this every week, unattended, as a scheduled task (Luc's decision,
1 Oct 2026: *Claude makes the pins and posts them, with no action from Luc*).
The hourly GitHub Actions workflow then publishes each pin on its date.

Your job in one run: **keep the queue filled 14 days ahead** with new,
on-brand pins — copy written by you, tiles rendered here and checked by eye.

## 0. Ground rules (standing — never bend them)

- **Organic only.** Never propose or create anything paid.
- **Only subjects in `catalogue.json`**, and **only the facts listed there.**
  Rephrase a fact; never add one (no invented page counts, features, prices,
  outcomes, numbers or claims). If a pin needs a fact that is not there, write
  a different pin.
- **Links, boards and guardrail lines are never written by you** — `studio.py
  add` fills them from the catalogue. A product with no board, or not in the
  catalogue, is not pinned.
- **`macro-split` is never pinned. In Tune FR is not pinned** until its listing
  is live (it is not in the catalogue).
- **Guardrails:** In Check is wellness, never treatment/therapy/cure. In Tune
  is awareness only, never contraception/fertility/conception; "ovulation"
  never in a title. Tools: no targets, no sleep-cycle language, no money
  advice. The validator lints every pin, but write clean copy in the first place.
- **No urgency, no seasons as deadlines** (release calendars were retired).
  Season may inspire an angle, never a "last chance".
- **English copy.** Calm, plain, specific — the Obenpaper voice: say what the
  page does, not how amazing it is. No exclamation marks, no emoji, no hashtags.

## 1. Set up

```bash
git clone --depth 1 https://github.com/slimdevils/obenpaper-pins && cd obenpaper-pins
pip install -r pinterest-api/requirements.txt
npm ci --prefix pin-studio/video        # for video pins; needs Node 18+
```

If Node is not available, make image pins only and say so in the report.

If the Obenpaper project-context md is available to you (the Obenpaper Project
on claude.ai), read it first: if it shows a product went live, was retired or
changed name since `catalogue.json` was written, **do not pin that product**
and say so in your run summary — the catalogue is updated in a session with
Luc, not by this run.

## 2. See what is needed

```bash
python pin-studio/studio.py status    # history: what ran when, which pages are used
python pin-studio/studio.py slots     # the dates to fill
```

No slots → nothing to do. Stop and report "queue already full".

Also read `pinterest-api/posted_ids.json` and the workflow's latest runs if you
can: if pins are **not** being posted (the publisher is not configured yet, or
runs fail), still fill the queue, and report the problem in one line.

## 2b. Cadence and Etsy links (audit, 8 Nov 2026)

- `slots` now offers **two times a day** (12:00 and 19:00 Zurich) for the next
  7 days, and fills gaps around pins already queued. Fill every slot.
  The validator allows up to 3 pins a day, at least 4 h apart.
- Etsy needs outside clicks to rank. For subjects that have an `etsy_link` in
  `catalogue.json`, send **about half** of their pins to Etsy by adding
  `"link_to": "etsy"` to the draft; the rest keep the store link. Website
  boards never link to Etsy (enforced). Etsy URLs come only from the `etsy`
  block of `confirmed_links.json`.
- Favour product pins over site/tool pins: products carry the sales.
- **18 Nov → 14 Dec 2026 (audit, 9 Nov 2026, proposal 5):** the 19:00 slot of
  every day already holds a motion-promo **video** pin (the product's Etsy
  listing video, re-cut 1000×1500 without price), linked to its Etsy listing.
  `slots` will offer only the 12:00 slots: fill them with **image** pins
  (never a video — it would sit next to a promo), and link them to the
  **store**, not Etsy — that day's promo already sends its click to Etsy.

## 2c. Five priority products (Luc, 25 Dec 2026 → 24 Jan 2027)

- Five products come first: `manga-reading-journal`, `well-dressed`,
  `in-order`, `well-spent`, `digital-planner`. In each run, give each of them
  one pin about every 7 days (the 6-day rule still holds) before filling the
  other slots. For these five only, this overrides "every subject comes round
  before any subject runs a third time".
- Link these pins to **Etsy** (`"link_to": "etsy"`), where their results are read.
- Each one shows the product being used on **one specific problem**, not a list
  of features: several outfits from the same clothes; what a finished review
  page looks like; sales minus expenses to the real profit; what an extra
  repayment changes; opening January 2027 and jumping to a week. Use a filled-in
  page (`filled-*.jpg` in the previews) where one exists and is unused.
- Well Spent and In Order keep the finance guardrail: no advice, no promised date.
- Keep the rest of the catalogue in the remaining slots.

## 3. Plan the batch

One pin per slot. Choose subjects so that:

- **products and site pages alternate** roughly — about 3 product pins for
  every 2 site/tool pins; products carry the sales, site pages carry reach;
- no subject repeats within 6 days (enforced) and **every subject comes round
  before any subject runs a third time**;
- the same board is not used three slots running when another fits.

For each pin pick a **new angle**: a different page, a different reader need
(e.g. Student Planner → exams week, the timetable, the grade tracker). Look
at the subject's preview pages (`pin-studio/previews/<product>/print|tablet/`)
with the Read tool and pick pages that show the angle. `status` lists the
pages already used — never reuse a page combination.

## 4. Write each draft

Write a `batch.json` (outside the repo or deleted afterwards) — a list of:

```json
{
  "subject": "student-planner",
  "scheduled_at": "<a date from slots>",
  "title": "Keyword-first, natural, ≤ 100 chars — what a buyer would search",
  "description": "2–3 sentences, ≤ 500 chars. 1) what it is + format. 2) the page or feature the tile shows. 3) optional soft line: 'Instant download.'",
  "alt_text": "Plain description of what the tile shows, ≤ 500 chars.",
  "tile": {
    "layout": "pages | tablet | type",
    "kicker": "PRODUCT NAME · short label",
    "headline": "3–7 words, the on-image hook — must fit on 2 lines",
    "subline": "short supporting line, often the formats",
    "pages": ["print/03.jpg", "print/06.jpg"]
  }
}
```

- `pages`: 1–2 **print** pages, fanned. `tablet`: exactly 1 **tablet** page in a
  tablet frame. `type`: site pages and tools (no product imagery) — also set
  `card_title`, `card_text` and optionally `badge`; keep the headline and the
  card title different.
- `video` (products only): **3–5 pages of one edition**, in the order they
  should play — e.g. `["tablet/01.jpg", "tablet/03.jpg", "tablet/05.jpg",
  "tablet/06.jpg"]`. It becomes an 11–13 s flip-through: the same kicker,
  headline and subline as a tile, tablet pages sliding in a tablet frame or
  print pages changing on a sheet, the obenpaper footer. Open on the cover or
  the page that shows the angle, then the pages that prove the headline.
  **About one product pin in three should be a video**, never two videos in
  a row, and never a video for a site page or tool (they have no pages).
  Same copy rules; the alt text describes what the video shows.
- `promo` (products only, since 8 Nov 2026): the product's **motion promo** —
  the same 6-scene video as its Etsy listing video (hook, cover reveal, pages,
  the differentiator, formats, cover + name), rendered 1000×1500, silent, about
  15 s, **without price or "shop now"**. The tile is just `{"layout": "promo"}`:
  all on-screen text comes from `pin-studio/promo/<subject>.json` and is linted.
  Only subjects with a config (`studio.py status` lists them), **once per
  product, ever** (enforced). When a promo is available and not yet pinned,
  prefer it for that product's next video slot. It counts as a video: never
  next to another video pin. Needs ffmpeg, not Node. You never write or edit a
  promo config in this run — they are made in a session with Luc.
- `clip` (since 15 Nov 2026, Luc): a ready-made 1000×1500 MP4 in
  `pin-studio/clips/` (the Remotion tool animations, with their baked-in
  sound) posted as is: `{"layout": "clip", "file": "<name>.mp4"}`. Its cover
  is the clip's last frame. Unlike `video`, a clip may be a **tool** pin. It
  still counts as a video: never next to another video pin. Clips are made in
  a session with Luc; this run only queues a clip that is already in
  `clips/` and not yet pinned.
- Title ≠ headline: the title is the search phrase, the headline is the hook.
- Pinterest reads the on-image text: the headline should contain the subject's
  core keyword where it reads naturally.

## 5. Add, look, fix

```bash
python pin-studio/studio.py add batch.json
```

It fills links/boards, renders `pins/<id>.png`, and validates the whole queue;
on any error it writes nothing — fix the drafts and run again.

**Then open every new tile with the Read tool and look at it.** Check: text not
cramped or cut, pages clearly visible and relevant to the headline, nothing
misleading. To fix one, edit its `tile` in `pinterest-api/pins_export.json`
and run `python pin-studio/render_tile.py --pin <id>`.

For a **video pin**, the PNG is its cover: look at it, then look at three
moments of the video too:

```bash
python pin-studio/video_spec.py frames pins/<id>.mp4     # prints three PNG paths to open
```

Check that each page is the one you meant and that nothing is cut off. For a
promo, use `frames pins/<id>.mp4 1 5 9 13` (four scenes) and check the cover
shows no price.

## 6. Ship

```bash
python -m unittest discover -s pinterest-api/tests
python pinterest-api/validate_queue.py
git add pinterest-api/pins_export.json pins/   # .png tiles and covers, .mp4 videos
git commit -m "Queue pins <first date> → <last date>"
git pull --rebase origin main && git push origin HEAD:main
```

The push runs the checks on GitHub; the hourly workflow publishes each pin on
its date. Never post a pin directly yourself, never edit `posted_ids.json`, and
never touch `pinterest-api/state/`.

## 7. Report

End with a short summary in French (Luc's language): the pins added (date ·
subject · headline), anything skipped and why, and any problem seen with
publishing. Nothing else is needed from Luc unless a run says the token expired.
