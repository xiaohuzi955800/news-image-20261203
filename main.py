"""News image for 3 December 2026. Pure standard library.
Draws a 1024x1024 PNG summarising the day's world news: 40 dated stories
(3 headlines + 12 secondary + 25 list), UTC timeline, numbers bar, map,
date check. Runs twice and writes identical bytes. No network, no PIL,
no environment variables.
"""
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import fontdata
import newsdata
import scenes

W = 1024
H = 1024

# palette
PAPER = (248, 246, 238)
INK = (20, 20, 20)
RED = (178, 34, 28)
DARKRED = (140, 25, 20)
GREY = (110, 108, 100)
LIGHT = (235, 232, 222)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (40, 80, 140)
GOLD = (200, 160, 40)

REGION_COLOURS = {
    "Europe": (40, 80, 160), "Middle East": (190, 110, 30),
    "North America": (178, 34, 28), "East Asia": (120, 60, 140),
    "South Asia": (30, 130, 110), "SE Asia": (0, 140, 160),
    "Africa": (60, 140, 60), "Latin America": (200, 90, 140),
    "Global": (90, 90, 90), "Global Markets": (150, 120, 20),
}

TAG_COLOURS = {"OFFICIAL": (30, 110, 50), "REPORTED": (40, 80, 160),
               "CLAIM": (178, 34, 28)}


class Canvas:
    def __init__(self, w, h, bg=PAPER):
        self.w = w
        self.h = h
        self.buf = bytearray(bytes(bg) * (w * h))
        self.clip = None  # (x0, y0, x1, y1) or None: scene drawings stay in their box

    def _idx(self, x, y):
        return (y * self.w + x) * 3

    def set_px(self, x, y, col):
        if 0 <= x < self.w and 0 <= y < self.h:
            if self.clip is not None:
                cx0, cy0, cx1, cy1 = self.clip
                if not (cx0 <= x < cx1 and cy0 <= y < cy1):
                    return
            i = self._idx(x, y)
            self.buf[i:i + 3] = bytes(col)

    def rect(self, x, y, w, h, col):
        x0 = max(0, int(x)); y0 = max(0, int(y))
        x1 = min(self.w, int(x + w)); y1 = min(self.h, int(y + h))
        if self.clip is not None:
            cx0, cy0, cx1, cy1 = self.clip
            x0 = max(x0, cx0); y0 = max(y0, cy0)
            x1 = min(x1, cx1); y1 = min(y1, cy1)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(col) * (x1 - x0)
        for yy in range(y0, y1):
            i = self._idx(x0, yy)
            self.buf[i:i + len(row)] = row

    def line(self, x0, y0, x1, y1, col):
        dx = abs(x1 - x0); dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set_px(x0, y0, col)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def circle(self, cx, cy, r, col):
        for dy in range(-r, r + 1):
            dx = int((r * r - dy * dy) ** 0.5)
            self.rect(cx - dx, cy + dy, 2 * dx + 1, 1, col)

    def poly(self, pts, col):
        # scanline fill, even-odd; works for convex and simple polygons
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    if y1 != y0:
                        xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for j in range(0, len(xs) - 1, 2):
                self.rect(int(xs[j]), y, int(xs[j + 1]) - int(xs[j]) + 1, 1, col)

    # ---- text ----
    def text_width(self, font, s):
        f = fontdata.FONTS[font]
        return sum(f.get(ch, f[" "])["adv"] for ch in s)

    def draw_text(self, font, x, y, s, col):
        f = fontdata.FONTS[font]
        cx = int(x)
        for ch in s:
            g = f.get(ch)
            if g is None:
                g = f[" "]
            rows = g["rows"]
            w = g.get("w", 0)
            bx0 = cx + g.get("bear", 0)
            yy0 = y + g.get("yoff", 0)
            for ry, hexrow in enumerate(rows):
                bits = bytes.fromhex(hexrow) if hexrow else b""
                for bx, byte in enumerate(bits):
                    for bit in range(8):
                        px = bx * 8 + bit
                        if px >= w:
                            break
                        if byte & (0x80 >> bit):
                            self.set_px(bx0 + px, yy0 + ry, col)
            cx += g["adv"]
        return cx - int(x)

    def wrap(self, font, s, maxw, maxlines=None):
        words = s.split(" ")
        lines = []
        cur = ""
        for wd in words:
            trial = (cur + " " + wd).strip()
            if self.text_width(font, trial) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
                if maxlines and len(lines) >= maxlines:
                    break
        if cur and (not maxlines or len(lines) < maxlines):
            lines.append(cur)
        return lines


def png_bytes(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.buf[y * stride:(y + 1) * stride]
    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        c += struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)
        return c
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
            + chunk(b"IEND", b""))


def tag_chip(cv, x, y, tag):
    col = TAG_COLOURS[tag]
    w = cv.text_width("sans12", tag) + 8
    cv.rect(x, y, w, 13, col)
    cv.draw_text("sans12", x + 4, y + 1, tag, WHITE)
    return w


LAYOUTS = {
    "A": dict(head_h=192, scene_h=92, title_font="sans18b",
              sec_h=132, sec_scene_h=44, list_row=12, bottom_h=148),
    "B": dict(head_h=250, scene_h=140, title_font="sans18b",
              sec_h=118, sec_scene_h=38, list_row=10, bottom_h=140),
}

def trunc(cv, font, s, maxw):
    if cv.text_width(font, s) <= maxw:
        return s
    while s and cv.text_width(font, s + "...") > maxw:
        s = s[:-1]
    return s + "..."


def draw_masthead(cv, y):
    cv.rect(0, y, W, 62, DARKRED)
    cv.draw_text("serif36b", 14, y + 12, newsdata.MASTHEAD, WHITE)
    cv.draw_text("sans16", 640, y + 20, newsdata.DATE_LINE, (255, 220, 180))
    cv.draw_text("sans12", 14, y + 50, newsdata.SUBHEAD, (255, 220, 180))
    return y + 62


def draw_timeline(cv, y):
    cv.rect(0, y, W, 26, LIGHT)
    cv.draw_text("sans12", 14, y + 7, "UTC TIMELINE", RED)
    x = 118
    for t, label in newsdata.TIMELINE:
        cv.draw_text("sans12", x, y + 7, t, RED)
        x += cv.text_width("sans12", t) + 4
        cv.draw_text("sans12", x, y + 7, label, INK)
        x += cv.text_width("sans12", label) + 14
    return y + 26


def draw_headlines(cv, y, lay):
    n = len(newsdata.HEADLINES)
    cw = (W - 24 - (n - 1) * 10) // n
    for i, h in enumerate(newsdata.HEADLINES):
        x = 12 + i * (cw + 10)
        col = REGION_COLOURS[h["region"]]
        cv.rect(x, y, cw, lay["head_h"], WHITE)
        cv.rect(x, y, cw, 3, col)
        cv.clip = (x + 4, y + 6, x + cw - 4, y + 6 + lay["scene_h"])
        scenes.SCENES[h["scene"]](cv, x + 4, y + 6, cw - 8, lay["scene_h"])
        cv.clip = None
        # stat banner over scene bottom
        cv.rect(x + 4, y + 6 + lay["scene_h"] - 16, cw - 8, 16, RED)
        cv.draw_text("sans12", x + 8, y + 6 + lay["scene_h"] - 14,
                     h["stat"] + "  -  " + h["region"].upper(), WHITE)
        ty = y + 6 + lay["scene_h"] + 6
        lh = 24 if lay["title_font"] == "sans22b" else 20
        for line in cv.wrap(lay["title_font"], h["title"] + " " + h["title2"],
                            cw - 12, maxlines=2):
            cv.draw_text(lay["title_font"], x + 6, ty, line, INK)
            ty += lh
        for line in cv.wrap("sans12", h["sub"], cw - 12, maxlines=3):
            cv.draw_text("sans12", x + 6, ty, line, INK)
            ty += 14
        tw = tag_chip(cv, x + 6, y + lay["head_h"] - 18, h["tag"])
        cv.draw_text("sans12", x + 10 + tw, y + lay["head_h"] - 17, h["date"], GREY)
        cv.draw_text("sans12", x + cw - 24, y + lay["head_h"] - 17,
                     str(h["n"]), RED)
    return y + lay["head_h"]


def draw_numbers(cv, y):
    cv.rect(0, y, W, 46, INK)
    cv.draw_text("sans12", 14, y + 5, "THE DAY IN NUMBERS", GOLD)
    x = 14
    y2 = y + 20
    short = [("BRENT", "DOW", "CLAIMS", "NOV HEAT", "DRONES", "NEPAL")]
    labels = ["BRENT", "DOW -0.20%", "CLAIMS", "NOV HEAT", "DRONES CLAIM", "NEPAL"]
    for (val, _full), label in zip(newsdata.NUMBERS, labels):
        cv.draw_text("sans18b", x, y2, val, WHITE)
        x += cv.text_width("sans18b", val) + 6
        cv.draw_text("sans12", x, y2 + 4, label, (200, 200, 200))
        x += cv.text_width("sans12", label) + 26
    return y + 46


def draw_secondary(cv, y, lay):
    cols = 6
    cw = (W - 24 - (cols - 1) * 8) // cols
    for i, s in enumerate(newsdata.SECONDARY):
        r, c = divmod(i, cols)
        x = 12 + c * (cw + 8)
        yy = y + r * (lay["sec_h"] + 8)
        col = REGION_COLOURS[s["region"]]
        cv.rect(x, yy, cw, lay["sec_h"], WHITE)
        cv.rect(x, yy, cw, 3, col)
        cv.clip = (x + 3, yy + 5, x + cw - 3, yy + 5 + lay["sec_scene_h"])
        scenes.SCENES[s["scene"]](cv, x + 3, yy + 5, cw - 6, lay["sec_scene_h"])
        cv.clip = None
        ty = yy + 5 + lay["sec_scene_h"] + 4
        for line in cv.wrap("sans14", s["title"], cw - 8, maxlines=2):
            cv.draw_text("sans14", x + 4, ty, line, INK)
            ty += 15
        for line in cv.wrap("sans12", s["sub"], cw - 8, maxlines=2):
            cv.draw_text("sans12", x + 4, ty, line, INK)
            ty += 13
        tag_chip(cv, x + 4, yy + lay["sec_h"] - 16, s["tag"])
        cv.draw_text("sans12", x + cw - 20, yy + lay["sec_h"] - 15,
                     str(s["n"]), RED)
    return y + 2 * lay["sec_h"] + 8


def draw_list(cv, y, lay):
    cv.draw_text("sans14", 14, y, "MORE STORIES  -  EVERY LINE DATED", RED)
    y += 18
    cols = 2
    cw = (W - 24 - 20) // 2
    rows = (len(newsdata.LIST_ITEMS) + 1) // 2
    for i, item in enumerate(newsdata.LIST_ITEMS):
        n, title, date, region, tag = item
        c = i // rows
        r = i % rows
        x = 12 + c * (cw + 20)
        yy = y + r * lay["list_row"]
        col = REGION_COLOURS[region]
        cv.rect(x, yy + 2, 8, 8, col)
        cv.draw_text("sans12", x + 12, yy,
                     trunc(cv, "sans12", str(n) + ". " + title, cw - 52), INK)
        # date at right edge of column
        cv.draw_text("sans12", x + cw - 38, yy, date, GREY)
    return y + rows * lay["list_row"] + 4


def draw_map(cv, x, y, w, h):
    cv.rect(x, y, w, h, (225, 235, 245))
    cv.draw_text("sans12", x + 6, y + 4, "WORLD MAP  -  1-15 HEADLINES + SECONDARY", INK)
    # rough continents
    cv.poly([(x + 20, y + 30), (x + 70, y + 22), (x + 110, y + 34), (x + 90, y + 58), (x + 55, y + 60), (x + 28, y + 48)], (150, 180, 140))
    cv.poly([(x + 70, y + 66), (x + 95, y + 66), (x + 90, y + 96), (x + 74, y + 96)], (160, 190, 150))
    cv.poly([(x + 225, y + 26), (x + 255, y + 22), (x + 265, y + 40), (x + 238, y + 44)], (170, 180, 150))
    cv.poly([(x + 228, y + 50), (x + 268, y + 50), (x + 258, y + 92), (x + 238, y + 92)], (170, 190, 140))
    cv.poly([(x + 275, y + 24), (x + 360, y + 18), (x + 385, y + 44), (x + 340, y + 64), (x + 295, y + 48)], (180, 180, 140))
    cv.poly([(x + 375, y + 82), (x + 398, y + 82), (x + 392, y + 96), (x + 378, y + 94)], (180, 190, 150))
    # numbered points, spread so no two circles overlap (r=8, centres >=14 apart):
    # 1 Kyiv, 2 Hormuz, 3 Washington, 4 Washington, 5 Delhi, 6 Tianjin,
    # 7 Texas, 8 US markets, 9 Gaza, 10 Kathmandu, 11 Kyiv, 12 Jakarta,
    # 13 Seattle (Amazon), 14 Indonesia, 15 Gaza
    pts = [(248, 32), (306, 46), (58, 42), (72, 50), (318, 58), (352, 38),
           (46, 54), (85, 58), (280, 50), (330, 48), (258, 42), (355, 72),
           (30, 30), (370, 66), (292, 60)]
    for i, (px, py) in enumerate(pts, start=1):
        cv.circle(x + px, y + py, 8, RED)
        lab = str(i)
        tw = cv.text_width("sans12", lab)
        cv.draw_text("sans12", x + px - tw // 2, y + py - 5, lab, WHITE)


def draw_bottom(cv, y, lay):
    h = lay["bottom_h"]
    # region counts, computed from the data (must sum to 40)
    from collections import Counter
    c = Counter()
    for s in newsdata.HEADLINES + newsdata.SECONDARY:
        c[s["region"]] += 1
    for _, _, _, r, _ in newsdata.LIST_ITEMS:
        c[r] += 1
    cv.rect(0, y, W, 16, LIGHT)
    x = 14
    cv.draw_text("sans12", x, y + 2, "REGIONS:", RED)
    x += 62
    short = {"Europe": "EUROPE", "Middle East": "M EAST", "North America": "N AMERICA",
             "East Asia": "E ASIA", "South Asia": "S ASIA", "SE Asia": "SE ASIA",
             "Africa": "AFRICA", "Latin America": "LATIN AM", "Global": "GLOBAL",
             "Global Markets": "MKTS"}
    for reg in newsdata.REGIONS:
        cv.rect(x, y + 3, 8, 8, REGION_COLOURS[reg])
        x += 10
        lab = short[reg] + " " + str(c[reg])
        cv.draw_text("sans12", x, y + 2, lab, INK)
        x += cv.text_width("sans12", lab) + 9
    y += 18
    draw_map(cv, 12, y, 470, h - 18)
    bx = 494
    bw = W - bx - 12
    cv.rect(bx, y, bw, h - 18, WHITE)
    # red border: draw 2px frame
    cv.rect(bx, y, bw, 2, RED); cv.rect(bx, y + h - 20, bw, 2, RED)
    cv.rect(bx, y, 2, h - 18, RED); cv.rect(bx + bw - 2, y, 2, h - 18, RED)
    cv.draw_text("sans14", bx + 8, y + 5, "DATE CHECK", RED)
    ty = y + 21
    cv.draw_text("sans12", bx + 8, ty, "LEFT OUT - NOT 3 DEC NEWS:", INK)
    ty += 12
    for item in newsdata.DATE_CHECK_LEFT_OUT:
        cv.draw_text("sans12", bx + 8, ty, "- " + item, INK)
        ty += 12
    cv.draw_text("sans12", bx + 8, ty, "NOT YET:", INK)
    ty += 12
    for item in newsdata.DATE_CHECK_NOT_YET:
        cv.draw_text("sans12", bx + 8, ty, "- " + item, INK)
        ty += 12
    return y + h


def build(version):
    lay = LAYOUTS[version]
    cv = Canvas(W, H)
    y = 0
    y = draw_masthead(cv, y)
    y = draw_timeline(cv, y + 4)
    y = draw_headlines(cv, y + 6, lay)
    y = draw_numbers(cv, y + 6)
    y = draw_secondary(cv, y + 6, lay)
    y = draw_list(cv, y + 6, lay)
    y = draw_bottom(cv, y + 4, lay)
    # sources + footer, in the remaining strip at the bottom
    cv.draw_text("sans12", 14, y + 2, newsdata.HOW_SURE, GREY)
    cv.draw_text("sans12", 14, y + 15, newsdata.FOOTER, GREY)
    cv.draw_text("sans12", 14, y + 28, newsdata.SOURCES, GREY)
    return cv, y + 40


def main():
    version = "A"
    if len(sys.argv) > 1:
        version = sys.argv[1]
    cv, used = build(version)
    data = png_bytes(cv)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print("version", version, "used_height", used, "bytes", len(data))


if __name__ == "__main__":
    main()
