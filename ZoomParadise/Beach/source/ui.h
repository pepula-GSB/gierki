static unsigned short screen[192 * 256] __attribute__((aligned(4)));
static unsigned char hud[192 * 256] __attribute__((aligned(4)));
static int top;
enum { BLUE = 220, INK, ICE, ORANGE, YELLOW, SNOW, LIME, ROSE, AQUA, BROWN, SKY };
static const u16 colors[] = {C(1, 10, 26), NAVY, TEAL,         RED,         SUN,         WHITE,
                             GRASS,        PINK, C(0, 22, 25), C(17, 8, 2), C(9, 24, 31)};
static inline void dot(int x, int y, int c) {
    if ((unsigned)x >= 256 || (unsigned)y >= 192)
        return;
    if (top)
        hud[y * 256 + x] = c;
    else
        screen[y * 256 + x] = BIT(15) | colors[c - 220];
}
static void rect(int x, int y, int w, int h, int c) {
    for (int i = y; i < y + h; i++)
        for (int j = x; j < x + w; j++)
            dot(j, i, c);
}
static void bar(int x, int y, int w, int h, int c) {
    for (int k = 0; k < h; k++) {
        int l = x + (h - k) / 5;
        rect(l, y + k, w, 1,
             k == 0                 ? SNOW
             : k == h - 1           ? ICE
             : k == 1               ? SKY
             : k < 5 && c == INK    ? BLUE
             : k < 5 && c == ORANGE ? YELLOW
                                    : c);
    }
}
static void label(int x, int y, const char *s, int c, int scale) {
    for (; *s; s++, x += 8 * scale) {
        int ch = *s - 32;
        if (ch < 0 || ch >= 59)
            continue;
        const unsigned char *p = font + ch * 140;
        for (int j = 0; j < 14; j++)
            for (int i = 0; i < 10; i++)
                if (*p++) {
                    if (scale == 1)
                        dot(x + i, y + j, c);
                    else
                        rect(x + 2 * i, y + 2 * j, 2, 2, c);
                }
    }
}
static void center(int y, const char *s, int c, int scale) {
    int x = 127 - strlen(s) * 4 * scale;
    label(x + 1, y + 1, s, INK, scale);
    label(x, y, s, c, scale);
}
extern const u16 raceui[];
#include "map.h"
// Rivals use smaller markers, so a pack stays readable on tight bends.
static void pin(int d, int c, int big) {
    int x, y;
    mapPoint(d / M, &x, &y);
    x += 7;
    y += 30;
    int r = big ? 4 : 3;
    rect(x - r, y - r, 2 * r + 1, 2 * r + 1, INK);
    rect(x - r + 1, y - r + 1, 2 * r - 1, 2 * r - 1, SNOW);
    rect(x - r + 2, y - r + 2, 2 * r - 3, 2 * r - 3, c);
}
// The dial shares the HUD palette. Cache its chrome bezel and tick marks.
static void speedDial(void) {
    enum { CX = 219, CY = 172, R = 33 };
    static int ready;
    static u8 face[R + 2][2 * R + 1];
    if (!ready) {
        for (int y = -R; y <= 1; y++)
            for (int x = -R; x <= R; x++) {
                int rr = x * x + y * y;
                if (rr > R * R)
                    continue;
                int c = rr > 31 * 31   ? INK
                        : rr > 30 * 30 ? SNOW
                        : rr > 27 * 27 ? (y < -23   ? SKY
                                          : y < -16 ? SNOW
                                          : y < -10 ? ICE
                                                    : BLUE)
                        : rr > 26 * 26 ? ICE
                                       : INK;
                dot(CX + x, CY + y, c);
            }
        for (int i = 0; i <= 160; i++) {
            int a = i * 16384 / 160;
            int c = i < 96 ? ICE : i < 120 ? YELLOW : ORANGE;
            for (int r = 22; r <= 25; r++)
                dot(CX - mul(cosLerp(a), r), CY - mul(sinLerp(a), r), c);
            if (i % 10 == 0)
                for (int r = i % 20 ? 20 : 17; r <= 25; r++)
                    dot(CX - mul(cosLerp(a), r), CY - mul(sinLerp(a), r), SNOW);
        }
        for (int y = 0; y < R + 2; y++)
            memcpy(face[y], hud + (CY - R + y) * 256 + CX - R, 2 * R + 1);
        ready = 1;
    } else {
        for (int y = 0; y < R + 2; y++)
            for (int x = 0; x < 2 * R + 1; x++)
                if (face[y][x])
                    dot(CX - R + x, CY - R + y, face[y][x]);
    }
    int speed = velocity * 27 / 16;
    int a = CLAMP(speed, 0, 160) * 16384 / 160;
    int dx = -cosLerp(a), dy = -sinLerp(a);
    for (int r = 0; r <= 24; r++) {
        int x = CX + mul(dx, r), y = CY + mul(dy, r);
        rect(x - 1, y - 1, 3, 3, ORANGE);
    }
    for (int r = 0; r <= 24; r++)
        dot(CX + mul(dx, r), CY + mul(dy, r), YELLOW);
    for (int y = -4; y <= 4; y++)
        for (int x = -4; x <= 4; x++) {
            int rr = x * x + y * y;
            if (rr <= 16)
                dot(CX + x, CY + y, rr > 8 ? SNOW : BLUE);
        }
    // Three swept fins recall the stripes on the title lettering.
    for (int y = 0; y < 4; y++) {
        rect(174 - y * 2, 167 + y, 13 + y * 2, 1, y == 0 ? SNOW : ORANGE);
        rect(179 - y * 2, 171 + y, 12 + y * 2, 1, y == 0 ? SNOW : ICE);
        rect(183 - y * 2, 176 + y, 9 + y * 2, 1, y == 0 ? SNOW : YELLOW);
    }
    bar(182, 175, 68, 15, INK);
    char digits[12];
    snprintf(digits, sizeof digits, "%3d", speed);
    label(187, 175, digits, speed >= 120 ? YELLOW : SNOW, 1);
    label(215, 175, "KM/H", ICE, 1);
}
static void picker(void) {
    int selected = gallery - 1;
    bar(5, 3, 240, 26, INK);
    if (best.ticks[selected]) {
        unsigned t = best.ticks[selected] * 100 / 60;
        char line[36];
        snprintf(line, sizeof line, "BEST %02u:%02u.%02u  %s", t / 6000, t / 100 % 60, t % 100,
                 medalNames[best.medals[selected]]);
        center(9, line, YELLOW, 1);
    } else
        center(9, "CHOOSE YOUR RACER", YELLOW, 1);
    for (int col = 0; col < RACER_COUNT; col++) {
        int id = cards[col], chosen = id == selected;
        int x = 4 + col * 50, y = chosen ? 34 : 39;
        rect(x, y, 48, 61, chosen ? YELLOW : BLUE);
        rect(x + 2, y + 2, 44, 57, chosen ? ORANGE : INK);
        for (int v = 0; v < 38; v++)
            for (int u = 0; u < 44; u++)
                screen[(y + 4 + v) * 256 + x + 2 + u] = raceui[id * 570 + v / 2 * 30 + (u + 8) / 2];
        if (chosen)
            label(x + 15, y + 43, "1P", SNOW, 1);
        else if (id != nextRacer(selected, -1))
            label(x + 15, y + 43, "AI", ICE, 1);
    }
    bar(21, 105, 210, 32, INK);
    center(106, racers[selected], SNOW, 2);
    label(7, 113, "<", YELLOW, 1);
    label(241, 113, ">", YELLOW, 1);
    center(141, "X  RUN/REST   Y  WATER", ICE, 1);
    bar(6, 162, 100, 24, INK);
    label(28, 167, "B  BACK", SNOW, 1);
    bar(111, 162, 133, 24, ORANGE);
    label(127, 167, "A  START RACE", SNOW, 1);
}
// Both bitmap banks require aligned writes. Keep the last uploaded image in RAM.
// Compare only the rectangles touched by this update. X bounds in 32-bit words.
static uint32_t lastHud[sizeof hud / 4], lastScreen[sizeof screen / 4];
static void commitRect(const void *src, uint32_t *prev, volatile void *bank, int stride,
                       int x0, int y0, int x1, int y1) {
    const uint32_t *pixels = src;
    volatile uint32_t *dst = bank;
    for (int y = y0; y < y1; y++) {
        int end = stride * y + x1;
        for (int i = stride * y + x0; i < end; i++) {
            uint32_t v = pixels[i];
            if (v != prev[i])
                dst[i] = prev[i] = v;
        }
    }
}
static void commitHud(int x0, int y0, int x1, int y1) {
    commitRect(hud, lastHud, BG_BMP_RAM(8), 64, x0 / 4, y0, (x1 + 3) / 4, y1);
}
static void commitLower(int x0, int y0, int x1, int y1) {
    commitRect(screen, lastScreen, BG_BMP_RAM_SUB(0), 128, x0 / 2, y0, (x1 + 1) / 2, y1);
}
static void ui(void) {
    static int oldCourse = -1, old = -1, previous = -12, lastGallery = -1;
    int first = old < 0;
    int changed = oldCourse != pirate || lastGallery != gallery || old != state;
    if (!changed && (state != 1 && state != 2))
        return;
    if (!changed && clockTick >= previous && clockTick - previous < 5)
        return;
    oldCourse = pirate;
    lastGallery = gallery;
    previous = clockTick;
    old = state;
    if (first)
        for (int i = 0; i < 11; i++)
            BG_PALETTE[220 + i] = colors[i];
    char buf[64], tm[16];
    int cs = elapsed * 100 / 60;
    snprintf(tm, sizeof tm, "%02d:%02d.%02d", cs / 6000, cs / 100 % 60, cs % 100);
    top = 1;
    memset(hud, 0, sizeof hud);
    if (gallery) {
        bar(74, 1, 104, 17, INK);
        center(2, racers[gallery - 1], YELLOW, 1);
    } else if (!state) {
        bar(13, 7, 226, 32, BLUE);
        center(8, "ZOOM PARADISE", YELLOW, 2);
        bar(32, 127, 192, 22, INK);
        center(130, pirate ? "< 02 CORSAIR RUN >" : "< 01 PARADISE BEACH >", YELLOW, 1);
        bar(46, 156, 160, 20, INK);
        center(159, "A  SELECT RACER", SNOW, 1);
        bar(64, 175, 124, 16, INK);
        center(176, "X  VIEW CREW", ICE, 1);
    } else if (state == 3 || state == 4) {
        bar(26, 42, 197, 97, BLUE);
        center(47, state == 4 ? "FINISH" : "PAUSED", YELLOW, 2);
        if (state == 4) {
            snprintf(buf, sizeof buf, "%d/4   %s", rank, tm);
            center(79, buf, SNOW, 1);
            center(96, medalNames[medalFor(elapsed)], YELLOW, 1);
            center(115, "A  SELECT RACER", SNOW, 1);
            if (recordStatus) {
                bar(44, 144, 164, 21, INK);
                center(147, recordStatus == 1 ? "NEW BEST SAVED" : "BEST IN RAM ONLY", ICE, 1);
            }
        } else {
            center(81, "START  RESUME", SNOW, 1);
            center(105, "SELECT  QUIT", ICE, 1);
        }
    } else {
        bar(1, 3, 44, 19, ORANGE);
        snprintf(buf, sizeof buf, "%d/4", rank);
        label(10, 5, buf, SNOW, 1);
        bar(173, 3, 76, 19, INK);
        label(179, 5, tm, SNOW, 1);
        bar(1, 170, 57, 18, INK);
        rect(10, 175, 8, 10, YELLOW);
        rect(12, 172, 4, 4, LIME);
        snprintf(buf, sizeof buf, "X%03d", score);
        label(21, 172, buf, SNOW, 1);
        if (state == 2 && (kickFX > 0 || drive >= 79)) {
            for (int i = 0; i < 12; i++) {
                int dist = 92 + (i * 19 + clockTick * 3) % 38, side = i % 2 ? 1 : -1;
                int slope = ((i * 43) % 109) - 38;
                for (int j = 0; j < (kickFX ? 21 : 11); j++) {
                    int u = dist + j;
                    dot(128 + side * u, 77 + slope * u / 100, j < 6 ? ICE : SNOW);
                }
            }
        }
        speedDial();
        if (flash)
            for (int i = 0; i < 5; i++) {
                int x = 128 + (sinLerp(i * 6554) * (20 + 13 - flash) >> 12),
                    y = 112 + (cosLerp(i * 6554) * 19 >> 12) - 16 + flash;
                rect(x - 2, y, 5, 1, YELLOW);
                rect(x, y - 2, 1, 5, SNOW);
            }
        if (state == 1) {
            snprintf(buf, sizeof buf, "%d", 1 + (timer - 1) / 60);
            center(64, buf, YELLOW, 2);
        } else if (elapsed < 35 && notice != 22 && notice != 23)
            center(46, "GO", YELLOW, 2);
        else if (pirate && gunPhase && !stun && !drift && !rail) {
            bar(57, 23, 140, 18, INK);
            center(24, gunPhase == 1 ? (gunSide() < 0 ? "< CANNON" : "CANNON >") : "JUMP OR DODGE!", YELLOW, 1);
        } else if (drift || driftFade) {
            int ready = drift >= DRIFT_READY;
            bar(76, 23, 100, 21, INK);
            const int hues[] = {ICE, YELLOW, ROSE};
            int color = driftFade ? ORANGE : hues[driftTier(drift)];
            center(24, driftFade ? "CRASH!" : ready ? "RELEASE L" : "DRIFT", color, 1);
            int points = driftFade ? driftLost * driftFade / 24 : drift;
            rect(84, 39, 1 + 83 * points / DRIFT_MAX, 3, color);
        } else if (destination || rail || noticeTTL) {
            const char *what = destination           ? "RAIL SWITCH"
                               : otherRail(rail, 1)  ? "B + RIGHT"
                               : otherRail(rail, -1) ? "B + LEFT"
                               : rail                ? msg[17]
                                                     : msg[notice];
            int l = strlen(what) * 8;
            bar(119 - l / 2, 23, l + 14, 17, INK);
            center(24, what, YELLOW, 1);
        }
    }
    if (stats && (state == 1 || state == 2)) {
        bar(2, 144, 140, 19, INK);
        snprintf(buf, sizeof buf, "%02d FPS  %04d POLY", fps, polyCount);
        label(7, 146, buf, polyCount >= 1950 ? ORANGE : ICE, 1);
    }
    top = 0;
    if (changed)
        for (int y = 0; y < 192; y++) {
            u16 col = BIT(15) | C(0, 6 + y / 18, 19 + y / 17);
            u32 fill = col | (col << 16);
            for (int x = 0; x < 128; x++)
                ((u32 *)screen)[128 * y + x] = fill;
        }
    int dirty = changed ? 31 : 0;
    if (picking) {
        picker();
    } else {
        if (changed) {
            bar(3, 3, 245, 21, INK);
            bar(3, 3, 33, 21, ORANGE);
            label(12, 6, pirate ? "02" : "01", SNOW, 1);
            label(46, 6, pirate ? "CORSAIR RUN" : "PARADISE BEACH", SNOW, 1);
        }
        static int meters, pins[4], order[4], info, gauge;
        if (changed || meters != pos / M) {
            meters = pos / M;
            dirty |= 1;
            if (!changed)
                rect(187, 6, 60, 15, INK);
            snprintf(buf, sizeof buf, "%d M", 3200 - pos / M);
            label(189, 6, buf, ICE, 1);
        }
        for (int i = 0; i < 4; i++) {
            int m = (i == 3 ? pos : ai[i]) / M;
            if (m > 3200)
                m = 3200;
            int x, y;
            mapPoint(m, &x, &y);
            int point = x + 256 * y;
            if (pins[i] != point)
                dirty |= 2;
            pins[i] = point;
        }
        if (dirty & 2) {
            rect(5, 28, 95, 122, INK);
            for (int y = 0; y < 118; y++)
                memcpy(screen + (30 + y) * 256 + 7, mapImage + y * MAP_W, 2 * MAP_W);
            const int pinColor[] = {LIME, ROSE, BROWN, ICE, ORANGE};
            for (int i = 0; i < 3; i++)
                pin(ai[i], pinColor[racerId(i)], 0);
            pin(pos, ORANGE, 1);
        }
        if (gallery) {
            rect(3, 27, 249, 125, INK);
            center(34, "L / R   CHANGE RACER", YELLOW, 1);
            center(59, "LEFT / RIGHT   ROTATE", SNOW, 1);
            center(84, "A   RUN / REST", ICE, 1);
            center(107,
                   gallery == 1   ? "Y   WATER RUN"
                   : gallery == 2 ? "Y   TAIL SURF"
                   : gallery == 3 ? "Y   SURFBOARD"
                                  : gallery == KANGO + 1 ? "Y   WATER HOP"
                                  : "Y   BELLY SLIDE",
                   YELLOW, 1);
            center(130, "B   BACK", SNOW, 1);
        } else if (state == 0 || state == 3) {
            label(107, 31, pirate ? "T2   3200 M" : "T1   3200 M", YELLOW, 1);
            label(219, 31, isDSiMode() ? "DSI" : "DS", ICE, 1);
            const char *help[] = {"A RUN   B JUMP", "DOWN SLIDE Y BRAKE", "A+X BOOST R TRICK",
                                  "L + TURN   DRIFT", state == 3 ? "START RESUME" : "L/R TRACK"};
            for (int i = 0; i < 5; i++)
                label(106, 51 + i * 19, help[i], SNOW, 1);
        } else {
            int d[4] = {ai[0], ai[1], ai[2], pos};

            for (int i = 0; i < 4; i++) {
                int k = 0;
                for (int j = 1; j < 4; j++)
                    if (d[j] > d[k])
                        k = j;
                d[k] = -1;
                if (!changed && order[i] == k)
                    continue;
                order[i] = k;
                dirty |= 4;
                bar(105, 29 + i * 23, 140, 21, k == 3 ? ORANGE : INK);
                snprintf(buf, sizeof buf, "%d     %s", i + 1, racers[racerId(k)]);
                for (int y = 0; y < 19; y++)
                    memcpy(screen + (30 + i * 23 + y) * 256 + 127,
                           raceui + racerId(k) * 570 + y * 30, 60);
                label(113, 32 + 23 * i, buf, SNOW, 1);
            }
            int details = section * 100 + checkpoint * 10 + crystals + waterSlide * 1000;
            if (changed || info != details) {
                info = details;
                dirty |= 8;
                rect(105, 121, 147, 30, INK);
                const char *title = pirate && section == 3 ? (waterSlide ? "SHARK BAY SURF" : "SHARK BAY  DOWN")
                                   : section == 3 ? (waterSlide ? "LAGOON  SURF ON" : "LAGOON  TAP DOWN")
                                                 : pirate ? portNames[section] : names[section];
                label(106, 121, title, YELLOW, 1);
                snprintf(buf, sizeof buf, "CP %d/4  GEM %d/3", checkpoint, crystals);
                label(106, 136, buf, ICE, 1);
            }
        }
        int value =
            (energy + 49) / 50 + 32 * !!burning + 64 * !!boost + 128 * !!(rail || destination);
        if (changed || value != gauge) {
            gauge = value;
            dirty |= 16;
            bar(4, 156, 241, 28, INK);
            int saved = burning && (rail || destination);
            const char *status = saved      ? "ON HOLD"
                                 : !burning ? "X BOOST"
                                 : boost    ? "BOOST ON"
                                            : "BURNING";
            label(11, 162, status, saved ? LIME : burning ? ICE : YELLOW, 1);
            for (int i = 0; i < 20; i++)
                bar(80 + i * 8, 161, 7, 18,
                    energy > i * 50 ? (burning  ? ICE
                                       : i < 15 ? YELLOW
                                                : ORANGE)
                                    : BLUE);
        }
    }
    static int prevRank, prevScore, prevSpeed, prevStats, prevEffects;
    int effects = flash || kickFX || drive >= 79 || state == 1 || elapsed < 35;
    if (changed) {
        // Screen transitions can change every pixel, including transparent areas.
        memcpy(lastHud, hud, sizeof hud);
        memcpy(lastScreen, screen, sizeof screen);
        DC_FlushRange(hud, sizeof hud);
        DC_FlushRange(screen, sizeof screen);
        dmaCopy(hud, BG_BMP_RAM(8), sizeof hud);
        dmaCopy(screen, BG_BMP_RAM_SUB(0), sizeof screen);
    } else {
        if (effects || prevEffects) {
            commitHud(0, 0, 256, 192);
        } else {
            if (rank != prevRank)
                commitHud(0, 0, 52, 23);
            commitHud(172, 0, 256, 23);
            commitHud(32, 23, 224, 45);
            if (stats || prevStats)
                commitHud(0, 144, 148, 164);
            if (score != prevScore)
                commitHud(0, 169, 64, 190);
            if (velocity != prevSpeed)
                commitHud(164, 138, 256, 192);
        }
        if (dirty & 1) commitLower(186, 5, 250, 22);
        if (dirty & 2) commitLower(4, 27, 102, 151);
        if (dirty & 4) commitLower(104, 28, 252, 121);
        if (dirty & 8) commitLower(104, 121, 256, 152);
        if (dirty & 16) commitLower(2, 155, 252, 186);
    }
    prevRank = rank;
    prevScore = score;
    prevSpeed = velocity;
    prevStats = stats;
    prevEffects = effects;
}
