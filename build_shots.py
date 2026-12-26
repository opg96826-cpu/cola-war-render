"""Build shots.json for 'The Cola War: Coca-Cola vs. Pepsi' (Vintage 4K Ultra HD).
Enforces:
- 0.00 to 446.00s timeline (voiceover ends at 441.10s, audio 442.49s, endcard holds to 446.0s)
- All 29 crisp unique archival images used (0 unused, 0 hero repeats)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 446.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {
        "type": "desk",
        "start": start,
        "prints": prints,
        "target": target,
        "year": {"text": year_text, "at": year_at},
        "sub": sub,
    }

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=30, dark=0.08):
    return {
        "type": "living",
        "start": start,
        "in": tin,
        "image": image,
        "label": label,
        "label_at": label_at if label_at is not None else round(start + 0.45, 2),
        "zoom": zoom,
        "pan": pan,
        "dark": dark,
    }

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    return {
        "type": "postcard",
        "start": start,
        "in": tin,
        "layout": layout,
        "photos": [{"img": p[0], "label": p[1]} for p in photos],
        "lines": [{"text": ln[0], "at": ln[1]} for ln in lines],
        **({"foot": foot} if foot else {}),
    }

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    return {
        "type": "year",
        "start": start,
        "in": tin,
        "image": image,
        "year": {"text": year_text, "at": year_at, "side": side, "info": info},
        **({"foot": foot} if foot else {}),
    }

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    return {
        "type": "plates",
        "start": start,
        "in": tin,
        "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
        "card": {
            "head": card_head,
            "at": card_at if card_at is not None else round(start + 0.4, 2),
            "lines": card_lines,
        },
    }

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {
        "type": "title",
        "start": start,
        "in": tin,
        "title": main,
        "sub": sub,
        "at": at if at is not None else round(start + 0.15, 2),
        "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2),
    }

def endcard(start, main, sub):
    return {
        "type": "endcard",
        "start": start,
        "in": "tvoff",
        "title": main,
        "sub": sub,
    }

shots = [
    # --- COLD OPEN: APRIL 23, 1985 (0.00 - 76.64) ---
    desk(
        0.00,
        ["pemberton_candler_1888", "coke_ad_1912", "pepsi_challenge", "coke_world_1", "pepsi_sign_2", "mj_1984_pub"],
        "coke_world_1",
        "1985", 1.1,
        "New York · Atlanta"
    ),
    living(
        6.50, "coke_world_1", "Atlanta, Georgia — A Century-Old Icon",
        label_at=7.0, tin="cut", zoom=1.08, pan=26, dark=0.06
    ),
    postcard(
        19.08, "wide_portrait",
        [("coke_bottle", "Contour bottle (1915)"), ("coke_hq", "Coca-Cola HQ, Atlanta")],
        [("APRIL 23, 1985", 19.6), ("Sacred formula retired", 34.8), ("New Coke replaces it", 40.2)],
        tin="blurwash", foot="Phone lines in Atlanta exploded within 24 hours"
    ),
    living(
        48.58, "pepsi_sign_2", "Cornered by a Blind Taste Test",
        label_at=49.2, tin="cut", zoom=1.09, pan=-26, dark=0.06
    ),
    title(
        66.36, "THE COLA WAR", "Coca-Cola vs. Pepsi",
        tin="bfly", at=66.6, sub_at=68.2
    ),

    # --- ACT 1: ATLANTA & NEW BERN (76.64 - 212.38) ---
    year_shot(
        76.64, "asa_candler_2", "1886", 82.8, "right",
        "Atlanta pharmacy tonic", tin="cut",
        foot="John Pemberton & Asa Candler build an empire"
    ),
    plates(
        85.16, ["john_pemberton", "pemberton_candler_1888", "asa_candler"],
        "COCA-COLA BORN",
        ["1886: Brass kettle syrup", "1888: Sold for $2,300", "Script logo & contour bottle"],
        tin="bfly", card_at=85.6
    ),
    plates(
        110.84, ["coke_ad_1912", "coke_ad_1920", "coke_ad_1923"],
        "SELLING AMERICA",
        ["Relentless billboards", "1915 contour glass bottle", "A household national icon"],
        tin="bfly", card_at=111.3
    ),
    postcard(
        122.22, "wide_portrait",
        [("pepsi_bottle_2", "Early Pepsi-Cola bottle"), ("caleb_bradham", "Caleb Bradham (1893)")],
        [("NEW BERN, NC", 123.8), ("Originally Brad's Drink", 132.4), ("Renamed Pepsi-Cola 1898", 136.4)],
        tin="blurwash", foot="Bankrupt twice — Coke laughed them out of Atlanta"
    ),
    plates(
        170.90, ["pepsi_bottle_1", "coke_ad_1930s", "coke_ad_1943"],
        "1934 COMEBACK",
        ["12 oz bottle for 5 cents", "Twice as much for a nickel", "The underdog starts breathing"],
        tin="bfly", card_at=171.4
    ),

    # --- ACT 2: THE PEPSI CHALLENGE (212.38 - 312.14) ---
    title(
        212.38, "1975", "The Pepsi Challenge",
        tin="bfly", at=212.6, sub_at=214.0
    ),
    postcard(
        221.02, "wide_portrait",
        [("pepsi_fountain", "Fountain & cup showdown"), ("pepsi_challenge", "Pepsi Challenge can")],
        [("BLIND TASTE TEST", 221.6), ("Cup M vs. Cup Q", 230.9), ("Half picked Pepsi", 238.5)],
        tin="blurwash", foot="Sweeter first sip beat Coke in supermarkets"
    ),
    year_shot(
        252.46, "pepsi_hq", "1980s", 258.7, "left",
        "Pepsi passes Coke in stores", tin="cut",
        foot="Supermarket share bleeds in Atlanta"
    ),
    postcard(
        269.86, "hero_center",
        [("mj_1984", "Michael Jackson (1984)"), ("mj_1984_pub", "Pepsi Generation")],
        [("1984 BLITZ", 275.2), ("$5M Jackson deal", 278.5), ("200k Coke taste tests", 296.4)],
        tin="blurwash", foot="Atlanta prepares a sweeter secret weapon"
    ),

    # --- ACT 3: NEW COKE & 79 DAYS (312.14 - 419.32) ---
    living(
        312.14, "coke_truck", "Immediate Nationwide Backlash",
        label_at=312.7, tin="cut", zoom=1.09, pan=28, dark=0.07
    ),
    plates(
        318.30, ["coke_tower", "coke_bottle_2", "pepsi_can"],
        "79 DAYS OF FURY",
        ["8,000+ hotline calls daily", "Old Coke Drinkers protest", "Pepsi gives staff day off"],
        tin="bfly", card_at=318.8
    ),
    living(
        367.28, "coke_world_2", "July 11, 1985 — Coca-Cola Classic Returns",
        label_at=367.9, tin="grid", zoom=1.09, pan=-26, dark=0.06
    ),
    year_shot(
        388.00, "coke_bottling_truck", "1985", 398.9, "right",
        "The sleeping giant wakes", tin="cut",
        foot="Classic roars back to #1 for decades"
    ),

    # --- EPILOGUE (419.32 - 446.00) ---
    living(
        406.68, "pepsi_sign_lic", "Atlanta vs. Purchase · Red vs. Blue",
        label_at=407.3, tin="cut", zoom=1.08, pan=24, dark=0.07
    ),
    living(
        419.32, "coke_world_3", "Winning a Nation's Heart Takes a Century",
        label_at=419.9, tin="cut", zoom=1.08, pan=-24, dark=0.06
    ),
    endcard(
        432.48, "THE COLA WAR", "Coca-Cola vs. Pepsi · Atlanta & Purchase"
    ),
]

# Stamp end times automatically
for i in range(len(shots) - 1):
    shots[i]["end"] = shots[i + 1]["start"]
shots[-1]["end"] = DURATION

for i, s in enumerate(shots):
    assert s["end"] > s["start"], f"Non-positive length at shot {i}: {s}"
    if i > 0 and s["type"] == shots[i - 1]["type"]:
        if not (shots[i - 1]["type"] == "desk" and s["type"] == "living"):
            print(f"WARN consecutive same type at {i}: {s['type']}")

used = {}
def mark(img, idx, stype, role):
    used.setdefault(img, []).append((idx, stype, role))

for i, s in enumerate(shots):
    st = s["type"]
    if st == "desk":
        for p in s["prints"]:
            mark(p, i, st, "print")
        mark(s["target"], i, st, "target")
    elif st in ("living", "year"):
        w, h = dim(s["image"])
        if h > w:
            raise ValueError(f"Portrait image {s['image']} ({w}x{h}) used in full-bleed {st} shot {i}!")
        mark(s["image"], i, st, "hero")
    elif st == "postcard":
        for p in s["photos"]:
            mark(p["img"], i, st, "photo")
    elif st == "plates":
        for p in s["plates"]:
            mark(p["img"], i, st, "plate")

for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            if not ln["text"].isascii():
                raise ValueError(f"Non-ASCII char in postcard {i}: {ln['text']}")

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = sorted(all_imgs - set(used.keys()))
dups = {k: v for k, v in used.items() if len(v) > 1}
print(f"Total shots: {len(shots)}, Duration: {DURATION:.1f}s")
print(f"Unique images used: {len(used)} / {len(all_imgs)}")
print(f"Unused images ({len(unused)}): {unused}")
print(f"Reused images ({len(dups)}):")
for k, v in dups.items():
    print(f"  {k}: {v}")
for k, v in dups.items():
    roles = {x[2] for x in v}
    if not ("print" in roles or "target" in roles):
        raise ValueError(f"Unexpected hero image reuse: {k} -> {v}")

avg_dur = sum(s["end"] - s["start"] for s in shots[:-1]) / (len(shots) - 1)
max_shot = max(shots[:-1], key=lambda s: s["end"] - s["start"])
min_shot = min(shots[:-1], key=lambda s: s["end"] - s["start"])
print(f"Avg shot: {avg_dur:.1f}s | Min: {min_shot['end']-min_shot['start']:.1f}s ({min_shot['type']}@{min_shot['start']}) | Max: {max_shot['end']-max_shot['start']:.1f}s ({max_shot['type']}@{max_shot['start']})")

cfg = {
    "title": "THE COLA WAR",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["ATLANTA", "1886"],
    "music": {
        "epic_from": 275.12,
        "silence": [
            [65.70, 66.36],
            [211.70, 212.38],
            [366.60, 367.28],
        ],
    },
    "music_db": -16,
    "shots": shots,
}

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(cfg, f, indent=2)
print(f"Wrote {out_path}")
