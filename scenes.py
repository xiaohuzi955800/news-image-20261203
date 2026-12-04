# Scene illustrations. Each function draws one distinct scene into a
# rectangle (x, y, w, h) on a Canvas using only rectangles, circles,
# polygons and lines. No two scenes share the same composition.

def _sky(cv, x, y, w, h, top, bot):
    cv.rect(x, y, w, h // 2, top)
    cv.rect(x, y + h // 2, w, h - h // 2, bot)

def _building(cv, x, y, w, h, col, win):
    cv.rect(x, y, w, h, col)
    for wy in range(y + 4, y + h - 4, 8):
        for wx in range(x + 3, x + w - 3, 7):
            cv.rect(wx, wy, 3, 4, win)

def _flame(cv, x, y, s, col=(230, 90, 20)):
    cv.poly([(x, y + s), (x + s // 2, y), (x + s, y + s)], col)
    cv.poly([(x + s // 4, y + s), (x + s // 2, y + s // 3), (x + 3 * s // 4, y + s)], (250, 200, 40))

def _smoke(cv, x, y, s):
    cv.circle(x, y, s // 2, (120, 120, 120))
    cv.circle(x + s // 2, y - s // 4, s // 3, (150, 150, 150))
    cv.circle(x + s, y, s // 2, (110, 110, 110))

def kyiv(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (70, 90, 130), (180, 170, 150))
    _building(cv, x + 6, y + h - 52, 34, 52, (90, 80, 70), (255, 220, 120))
    _building(cv, x + 46, y + h - 38, 28, 38, (110, 100, 85), (255, 220, 120))
    # damaged mall: broken roof, rubble
    cv.poly([(x + 84, y + h - 30), (x + w - 10, y + h - 30), (x + w - 10, y + h), (x + 84, y + h)], (140, 130, 120))
    cv.poly([(x + 84, y + h - 30), (x + 120, y + h - 44), (x + w - 10, y + h - 30)], (90, 70, 60))
    cv.rect(x + 100, y + h - 18, 40, 6, (60, 50, 45))
    _smoke(cv, x + w - 40, y + 22, 22)
    _flame(cv, x + 92, y + h - 42, 12)
    # drone in sky
    cv.rect(x + w // 2 - 14, y + 10, 28, 3, (40, 40, 40))
    cv.circle(x + w // 2, y + 12, 4, (40, 40, 40))
    cv.rect(x + 10, y + h - 12, 50, 6, (200, 60, 40))
    cv.rect(x + 14, y + h - 20, 10, 8, (255, 255, 255))

def hormuz(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (120, 170, 200), (40, 90, 130))
    cv.rect(x, y + h // 2 + 6, w, h // 2 - 6, (25, 70, 110))
    # tanker
    cv.rect(x + 12, y + h // 2 - 6, w - 60, 22, (180, 50, 40))
    cv.rect(x + 20, y + h // 2 - 22, 30, 16, (240, 240, 240))
    cv.rect(x + w - 62, y + h // 2 - 12, 8, 30, (40, 40, 40))
    _flame(cv, x + w - 52, y + h // 2 - 26, 14)
    # mine in water
    cv.circle(x + 22, y + h - 22, 7, (30, 30, 30))
    for dx, dy in [(-8, 0), (8, 0), (0, -8), (-6, -6), (6, -6)]:
        cv.line(x + 22 + dx, y + h - 22 + dy, x + 22, y + h - 22, (30, 30, 30))
    cv.line(x, y + h // 2 + 14, x + w, y + h // 2 + 10, (200, 220, 240))
    cv.rect(x + w - 58, y + 6, 52, 14, (255, 255, 255))
    cv.rect(x + 6, y + 6, 44, 12, (20, 60, 100))

def hearing(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (150, 130, 110), (90, 70, 60))
    cv.rect(x, y + h - 34, w, 34, (120, 85, 50))
    # witness table + person
    cv.rect(x + 10, y + h - 52, w - 20, 8, (80, 55, 35))
    cv.circle(x + w // 2, y + 22, 12, (220, 180, 140))
    cv.poly([(x + w // 2 - 16, y + 52), (x + w // 2 + 16, y + 52), (x + w // 2 + 10, y + 34), (x + w // 2 - 10, y + 34)], (30, 30, 30))
    # leather jacket sheen + chip
    cv.rect(x + w // 2 - 10, y + 38, 20, 6, (60, 60, 60))
    cv.rect(x + 12, y + 12, 22, 14, (20, 90, 160))
    cv.rect(x + 16, y + 16, 14, 6, (200, 220, 255))
    # name plate + microphones
    cv.rect(x + w - 44, y + h - 62, 34, 10, (255, 255, 255))
    cv.line(x + 20, y + h - 52, x + 34, y + h - 66, (40, 40, 40))
    cv.circle(x + 34, y + h - 67, 3, (40, 40, 40))

def signing(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (90, 110, 160), (200, 190, 170))
    cv.rect(x, y + h - 30, w, 30, (110, 75, 45))
    cv.rect(x + 14, y + h - 30, w - 28, 24, (255, 255, 255))
    cv.line(x + 20, y + h - 44, x + w - 20, y + h - 44, (30, 30, 30))
    cv.line(x + 20, y + h - 38, x + w - 30, y + h - 38, (100, 100, 100))
    cv.line(x + 20, y + h - 32, x + w - 40, y + h - 32, (100, 100, 100))
    # pen + flag
    cv.line(x + w - 30, y + 12, x + w - 18, y + h - 28, (180, 30, 30))
    cv.rect(x + 10, y + 8, 26, 16, (180, 40, 40))
    cv.rect(x + 10, y + 8, 26, 3, (255, 255, 255))
    cv.rect(x + 10, y + 14, 26, 3, (255, 255, 255))

def parliament(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (140, 170, 210), (220, 210, 190))
    cv.rect(x + 8, y + h - 20, w - 16, 20, (200, 170, 120))
    cv.poly([(x + w // 2 - 22, y + h - 20), (x + w // 2, y + 4), (x + w // 2 + 22, y + h - 20)], (180, 60, 50))
    cv.circle(x + w // 2, y + 8, 5, (255, 220, 100))
    for i in range(4):
        cv.rect(x + 16 + i * 18, y + h - 16, 6, 16, (150, 120, 80))
    cv.rect(x + 6, y + 8, 34, 12, (30, 90, 40))

def train(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (100, 140, 190), (190, 180, 160))
    cv.rect(x, y + h - 18, w, 18, (120, 110, 95))
    cv.line(x, y + h - 10, x + w, y + h - 10, (60, 60, 60))
    cv.line(x, y + h - 5, x + w, y + h - 5, (60, 60, 60))
    # armoured train
    cv.rect(x + 10, y + h - 30, w - 20, 30, (40, 90, 50))
    cv.rect(x + 14, y + h - 26, w - 28, 8, (200, 200, 200))
    for i in range(5):
        cv.rect(x + 18 + i * 16, y + h - 22, 10, 10, (180, 220, 255))
    cv.circle(x + 24, y + h - 8, 4, (30, 30, 30))
    cv.circle(x + w - 24, y + h - 8, 4, (30, 30, 30))
    cv.rect(x + w - 46, y + 8, 36, 12, (200, 40, 40))

def merger(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (30, 40, 70), (90, 90, 120))
    # rocket left, car right, arrow joining
    cv.poly([(x + 22, y + 8), (x + 32, y + 8), (x + 32, y + h - 40), (x + 22, y + h - 40)], (220, 220, 220))
    cv.poly([(x + 22, y + 8), (x + 27, y + 2), (x + 32, y + 8)], (200, 60, 40))
    _flame(cv, x + 20, y + h - 38, 12)
    cv.rect(x + w - 52, y + h - 34, 42, 14, (200, 40, 40))
    cv.poly([(x + w - 52, y + h - 34), (x + w - 38, y + h - 46), (x + w - 20, y + h - 34)], (220, 220, 220))
    cv.circle(x + w - 42, y + h - 18, 4, (30, 30, 30))
    cv.circle(x + w - 16, y + h - 18, 4, (30, 30, 30))
    cv.line(x + 40, y + h // 2, x + w - 56, y + h // 2, (255, 200, 40))
    cv.poly([(x + w - 56, y + h // 2 - 5), (x + w - 46, y + h // 2), (x + w - 56, y + h // 2 + 5)], (255, 200, 40))

def bitcoin(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (60, 60, 90), (30, 30, 50))
    _r = max(12, h // 2 - 4)
    cv.circle(x + w // 2, y + h // 2, _r, (240, 170, 40))
    cv.circle(x + w // 2, y + h // 2, _r - 6, (250, 200, 80))
    cv.rect(x + w // 2 - 4, y + h // 2 - 12, 8, 24, (180, 120, 20))
    cv.rect(x + w // 2 - 8, y + h // 2 - 2, 16, 4, (180, 120, 20))
    # falling chart
    cv.line(x + 8, y + 14, x + w - 8, y + h - 14, (230, 60, 40))
    cv.poly([(x + w - 16, y + h - 20), (x + w - 8, y + h - 14), (x + w - 16, y + h - 8)], (230, 60, 40))

def peacekeepers(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (170, 190, 220), (200, 180, 140))
    cv.rect(x, y + h - 22, w, 22, (180, 160, 120))
    # tents + helmets
    cv.poly([(x + 10, y + h - 22), (x + 30, y + h - 24), (x + 50, y + h - 22)], (240, 240, 230))
    cv.poly([(x + w - 50, y + h - 22), (x + w - 30, y + h - 24), (x + w - 10, y + h - 22)], (200, 220, 200))
    cv.circle(x + w // 2, y + h - 34, 10, (40, 90, 180))
    cv.rect(x + w // 2 - 12, y + h - 28, 24, 4, (40, 90, 180))
    cv.rect(x + 8, y + 8, 30, 12, (255, 255, 255))
    cv.rect(x + 8, y + 8, 30, 4, (40, 90, 180))

def flood(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (110, 130, 160), (80, 110, 140))
    cv.rect(x, y + h // 2, w, h // 2, (50, 110, 170))
    cv.line(x, y + h // 2 + 8, x + w, y + h // 2 + 6, (200, 220, 255))
    cv.line(x, y + h - 12, x + w, y + h - 14, (200, 220, 255))
    # house roof above water + tent
    cv.poly([(x + 12, y + h // 2 - 6), (x + 34, y + 4), (x + 56, y + h // 2 - 6)], (160, 60, 40))
    cv.poly([(x + w - 56, y + h - 10), (x + w - 34, y + h - 34), (x + w - 12, y + h - 10)], (240, 240, 230))
    cv.rect(x + w // 2 - 6, y + h // 2 - 4, 12, 10, (255, 200, 60))

def missile(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (90, 120, 170), (200, 190, 170))
    cv.rect(x, y + h - 20, w, 20, (130, 120, 100))
    cv.rect(x + 12, y + h - 34, w - 24, 14, (70, 90, 60))
    # launcher + missile up
    cv.line(x + w // 2, y + 12, x + w // 2, y + h - 34, (200, 200, 200))
    cv.poly([(x + w // 2 - 5, y + 12), (x + w // 2 + 5, y + 12), (x + w // 2, y + 2)], (220, 60, 40))
    cv.rect(x + w // 2 - 4, y + 14, 8, 22, (200, 200, 200))
    cv.circle(x + 14, y + 16, 5, (230, 200, 40))

def currency(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (120, 160, 120), (220, 210, 180))
    cv.rect(x + 10, y + 8, w - 20, 22, (40, 120, 70))
    cv.circle(x + w // 2, y + 19, 9, (220, 240, 200))
    cv.rect(x + 16, y + 14, 12, 6, (255, 255, 255))
    cv.rect(x + w - 28, y + 14, 12, 6, (255, 255, 255))
    # falling arrow chart
    cv.line(x + 12, y + h - 10, x + w - 12, y + h - 26, (200, 40, 40))
    cv.poly([(x + w - 20, y + h - 26), (x + w - 12, y + h - 26), (x + w - 12, y + h - 18)], (200, 40, 40))

def senate(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (140, 170, 210), (220, 210, 190))
    cv.rect(x + 10, y + h - 18, w - 20, 18, (230, 230, 220))
    cv.poly([(x + w // 2 - 20, y + h - 18), (x + w // 2, y + 4), (x + w // 2 + 20, y + h - 18)], (200, 200, 190))
    cv.circle(x + w // 2, y + 8, 5, (180, 160, 120))
    for i in range(5):
        cv.rect(x + 16 + i * 16, y + h - 14, 5, 14, (180, 180, 170))
    cv.rect(x + 8, y + 8, 36, 12, (180, 40, 40))

def mine(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (150, 120, 90), (110, 90, 70))
    cv.poly([(x + 8, y + h - 8), (x + 30, y + h - 26), (x + 60, y + h - 8)], (90, 75, 60))
    cv.poly([(x + w - 60, y + h - 8), (x + w - 30, y + h - 22), (x + w - 8, y + h - 8)], (110, 90, 70))
    cv.poly([(x + w // 2 - 8, y + 14), (x + w // 2 + 8, y + 14), (x + w // 2, y + 30)], (120, 220, 255))
    cv.line(x + 14, y + 18, x + w - 20, y + h - 30, (60, 45, 30))

def rocket(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (30, 50, 90), (120, 110, 90))
    cv.rect(x, y + h - 12, w, 12, (110, 100, 85))
    # launch tower + rocket on the pad
    cv.rect(x + w - 30, y + 8, 6, h - 20, (150, 150, 150))
    cx = x + w // 2
    cv.rect(cx - 7, y + 6, 14, h - 22, (230, 230, 230))
    cv.poly([(cx - 7, y + 6), (cx + 7, y + 6), (cx, y + 1)], (200, 60, 40))
    cv.rect(cx - 10, y + h - 22, 4, 10, (200, 60, 40))
    cv.rect(cx + 6, y + h - 22, 4, 10, (200, 60, 40))
    _flame(cv, cx - 5, y + h - 12, 10)
    cv.rect(x + 8, y + 8, 24, 10, (40, 90, 160))

def storm(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (80, 90, 110), (140, 140, 150))
    cv.circle(x + 22, y + 16, 11, (70, 70, 80))
    cv.circle(x + 38, y + 14, 12, (70, 70, 80))
    cv.circle(x + 54, y + 16, 11, (70, 70, 80))
    for i in range(5):
        cv.line(x + 12 + i * 14, y + 28, x + 8 + i * 14, y + 40, (80, 140, 220))
    cv.rect(x, y + h - 18, w, 18, (50, 110, 170))
    cv.poly([(x + w - 44, y + h - 18), (x + w - 26, y + h - 36), (x + w - 8, y + h - 18)], (240, 240, 230))

SCENES = {
    "kyiv": kyiv, "hormuz": hormuz, "hearing": hearing, "signing": signing,
    "parliament": parliament, "train": train, "merger": merger,
    "bitcoin": bitcoin, "peacekeepers": peacekeepers, "flood": flood,
    "missile": missile, "currency": currency, "senate": senate,
    "mine": mine, "storm": storm, "rocket": rocket,
}
