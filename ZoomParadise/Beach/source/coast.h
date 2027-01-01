// Feed a 512px hardware scroll window from the 1024px sky in 64px strips.
// Four visible strips, up to two partial strips, one guard strip per side.
extern const unsigned char sky[], coast[], festival[];
static int props[18], strip[8];
static void loadCoast(void) {
    for (int i = 0; i < 8; i++)
        strip[i] = -1;
    for (int k = 0; k < 18; k++) {
        const unsigned char *p = (k < 9 ? coast : festival) + 4608 * (k % 9);
        glGenTextures(1, &props[k]);
        glBindTexture(0, props[k]);
        glTexImage2D(0, 0, GL_RGB256, TEXTURE_SIZE_64, TEXTURE_SIZE_64, 0,
                     GL_TEXTURE_COLOR0_TRANSPARENT, p);
        glColorTableEXT(0, 0, 256, 0, 0, p + 4096);
    }
}
static void skyPages(int x, int budget, int all) {
    // Centre pages first. A half-turn reuses the same eight VRAM slots.
    static const int order[] = {1, 2, 0, 3, 4, -1, 5, -2};
    for (int i = 0; i < 7 + all && budget; i++) {
        int page = ((x & 1023) / 64 + order[i] + 16) & 15, slot = page & 7;
        if (strip[slot] == page)
            continue;
        for (int j = 0; j < 256; j++)
            memcpy((u8 *)BG_BMP_RAM(0) + j * 512 + slot * 64, sky + j * 1024 + page * 64, 64);
        strip[slot] = page;
        budget--;
    }
}

// Latch the affine origin and sign together when the matching 3D frame swaps.
static volatile unsigned pendingSky;
static unsigned nextSky;
static int inLoopSky, coveredSky;
static void latchSky(void) {
    unsigned v = pendingSky;
    if (!v)
        return;
    pendingSky = 0;
    REG_BG3PA = REG_BG3PD = (v & 512) ? -256 : 256;
    REG_BG3PB = REG_BG3PC = 0;
    REG_BG3X = (v & 511) * 256;
    REG_BG3Y = ((int)(v >> 10) - 1024) * 256;
}
static void horizon(int x, int y) {
    if (inLoopSky) {
        pendingSky = nextSky = 0;
        inLoopSky = coveredSky = 0;
        REG_BG3PA = REG_BG3PD = 256;
        REG_BG3PB = REG_BG3PC = 0;
    }
    skyPages(x, 8, 0);
    bgSetScroll(skyId, x & 511, CLAMP(y, 0, 64));
    bgUpdate();
}

// The projection is already active. Overscan by one scanline at the join.
// At z=-28000 the projected half-height is 350 times the frustum half-height.
static void skyMask(int top, int bottom, int fr, int colTop, int colBottom) {
    int h = (fr * 3 / 4) * 350;
    int a = CLAMP((96 - top) * h / 96, -32760, 32760);
    int b = CLAMP((96 - bottom) * h / 96, -32760, 32760);
    glColor(colTop);
    pt((V){-32760, a, -28000});
    pt((V){32760, a, -28000});
    glColor(colBottom);
    pt((V){32760, b, -28000});
    pt((V){-32760, b, -28000});
}
static void loopHorizon(int camX, int pitch, int fr) {
    int flipped = pitch >= 8192 && pitch <= 24576;
    int p = pitch < 8192 ? pitch : pitch - 32768;
    int y = 49 - air / 64 + (flipped ? 191 + (pitch - 16384) / 30 : -p / 30);
    int sky = CLAMP(flipped ? 191 - y : -y, 0, 192);
    int sea = CLAMP(flipped ? y - 255 : y + 192 - 256, 0, 192);
    int hidden = sky == 192 || sea == 192;
    // Do not touch the previous side until its last visible frame has passed.
    // If a boost skips the end of a window, complete the load before display.
    int side = hidden ? sky == 192 : flipped;
    int lastChance = (sky && flipped && y >= -32) || (sea && !flipped && y <= 288);
    if (!hidden || coveredSky || lastChance)
        skyPages(camX + side * 512, hidden && !lastChance ? 2 : 8, 1);
    coveredSky = hidden;
    inLoopSky = 1;
    int x = camX + (flipped ? 512 + 255 : 0);
    nextSky = ((unsigned)(y + 1024) << 10) | (flipped << 9) | (x & 511);
    if (!sky && !sea)
        return;
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
    glBegin(GL_QUADS);
    if (sky) {
        int blue = BG_PALETTE[1];
        skyMask(flipped ? 191 - sky : -1, flipped ? 193 : sky + 1, fr, blue, blue);
    }
    if (sea) {
        // Fade the near edge into deep water before the 270 degree sign flip.
        int depth = CLAMP(flipped ? y - 447 : y - 256, 0, 48);
        int edge = C(0, 21 - depth * 9 / 48, 23 - depth * 2 / 48);
        int deep = C(0, 12, 21);
        skyMask(flipped ? -1 : 191 - sea, flipped ? sea + 1 : 193, fr,
                flipped ? deep : edge, flipped ? edge : deep);
    }
    glEnd();
}
static void prop(int id, int m, int x, int y, int w, int h, int flip, int tint) {
    if (outside(place(m, x, y + h / 2), w + h / 2))
        return;
    glBindTexture(0, props[id]);
    glBegin(GL_QUADS);
    glColor(tint);
    int left = flip ? 1016 : 8, right = 1024 - left;
    glTexCoord2t16(left, 1016);
    pt(place(m, x - w, y));
    glTexCoord2t16(right, 1016);
    pt(place(m, x + w, y));
    glTexCoord2t16(right, 8);
    pt(place(m, x + w, y + h));
    glTexCoord2t16(left, 8);
    pt(place(m, x - w, y + h));
    glEnd();
}
static void decorate(int m, int lo) {
    for (int k = lo; k < m + 146; k += 4) {
        int w = width(k) * M, side = k % 24 ? 1 : -1;
        if (pirate) {
            if (!(k % 32) && (k < HELIX - 80 || k > PIER_END)) {
                int x = (k % 64 ? 1 : -1) * (w + 620);
                prop(0, k, x, -60, 593, 1290, k % 64, WHITE);
                prop(3, k, x-100, -30, 407, 440, 0, WHITE);
            }
        } else if (k < 950 || k >= 2750) {
            if (k % 48 == 4 && (k < 525 || k >= 2750))
                prop(2, k, -w - 1180, -58, 1420, 2000, k % 96 > 40, WHITE);
            if (k % 16 == 8)
                prop(0, k, -w - 126, -24, 650, 1410 + k % 241, 0, WHITE);
            if (k % 8 == 4 && k > 32 && k < 3152)
                prop(1, k, -w + 12, -22, 405, 316, k % 16 < 8, WHITE);
            if (k % 24 == 0 && k < 950)
                prop(3, k, w + 160, -18, 255, 360, 1, WHITE);
            if (k % 36 == 0 && k >= 2750)
                prop(7, k, w + 1320, -62 - path[k].p.y, 670, 1370, 1, WHITE);
            if (k % 32 == 20 && k < 400 && (k < 100 || k > 152))
                prop(0, k, w + 180, -20, 527, 1300, 1, WHITE);
            if (k % 48 == 28 && k > 375 && k < 930)
                prop(8, k, -w - 502, 0, 645, 786, 0, WHITE);
        } else if (k < 1400) {
            if (k % 36 == 0)
                prop(7, k, side * 2200, -62 - path[k].p.y, 687, 1230, side > 0, WHITE);
        } else if (k < 1850) {
            if (k % 16 == 0)
                prop(k % 48 ? 0 : 5, k, (k % 32 ? 1 : -1) * (w + 498), 10, 478, 940, k % 32 > 0,
                     WHITE);
        } else if (k < 2350) {
            if (!(k % 12))
                prop(k % 36 ? 0 : 5, k, -w - 173, 841, 548, 1024, 0, WHITE);
            if (k % 8 == 4 && (k < 2080 || k > 2108))
                prop(1, k, -w + 18, -8, 431, 305, 1, WHITE);
        }
        int d = path[k + 12].yaw - path[k].yaw;
        if (k % 32 == 4 && abs(d) > 250 && !(k >= 2090 && k < 2240))
            prop(4, k, (d > 0 ? 1 : -1) * (w - 64), 16, 153, 269, d > 0, WHITE);
    }
    for (int j = 0; j < COUNT; j++) {
        const Fruit *f = fruit + j;
        if (f->taken || f->m < m - 1 || f->m > m + 62)
            continue;
        int h = 48 + sinLerp(clockTick * 340 + f->m * 117) / 160;
        for (int i = 0; i < NUM(rails); i++)
            if (f->m >= rails[i].begin && f->m <= rails[i].end &&
                abs(f->x - railX(i, f->m * M)) < 200)
                h += railY(i, f->m * M);
        if (!f->type)
            prop(6, f->m, f->x, h, 67, 171, 0, WHITE);
        else if (f->type == 1)
            prop(6, f->m, f->x, h, 93, 222, 0, SUN);
    }
    glBindTexture(0, 0);
}
static void obstacles(int m) {
    for (int i = 0; i < NUM(pads); i++) {
        int k = pads[i].m, x = pads[i].x * M;
        if (k < m - 8 || k > m + 90 || outside(place(k + 3, x, 0), 850))
            continue;
        field(k, k + 6, x - 324, x + 324, 9, NAVY);
        field(k, k + 6, x - 302, x + 302, 14, TEAL);
        field(k, k + 6, x - 274, x + 274, 19, OCEAN);
        for (int j = 0; j < 2; j++)
            for (int s = -1; s <= 1; s += 2) {
                int l = k + 1 + 2 * j;
                quad((clockTick / 6 + j) % 2 ? WHITE : TEAL, place(l, x + 204 * s, 23),
                     place(l + 1, x, 23), place(l + 2, x, 23), place(l + 1, x + 204 * s, 23));
            }
    }
    for (int i = 0; i < NUM(ramps); i++) {
        int k = ramps[i].m, x = ramps[i].x * M;
        if (k < m - 6 || k > m + 92 || outside(place(k - 4, x, 100), 1200))
            continue;
        for (int a = -1; a <= 1; a += 2) {
            int e = x + a * 326;
            quad(C(8, 7, 21), place(k - 9, e, 0), place(k, e, 0), place(k, e, 192),
                 place(k - 9, e, 4));
            quad(SUN, place(k - 9, e, 4), place(k, e, 196), place(k, e - a * 40, 196),
                 place(k - 9, e - a * 40, 4));
        }
        for (int j = 0; j < 9; j++) {
            int u = k - 9 + j, y = j * 192 / 9 + 4, Y = (j + 1) * 192 / 9 + 4;
            quad(j == 8       ? SUN
                 : j % 3 == 0 ? C(30, 4, 0)
                              : RED,
                 place(u, x - 286, y), place(u, x + 286, y), place(u + 1, x + 286, Y),
                 place(u + 1, x - 286, Y));
        }
        for (int j = 0; j < 3; j++)
            for (int s = -1; s <= 1; s += 2) {
                int l = k - 9 + 3 * j, y = 3 * j * 192 / 9 + 10;
                quad(WHITE, place(l, x + 228 * s, y), place(l + 1, x, y + 21),
                     place(l + 2, x, y + 42), place(l + 1, x + 228 * s, y + 21));
            }
    }
    for (int j = 0; j < NUM(rails); j++) {
        int from = rails[j].begin, end = rails[j].end;
        int tint = j >= ALT_RAIL ? PINK : SUN;
        if (m + 99 < from || m - 8 > end)
            continue;
        // Clip the near end only while running directly below a rail.
        int hide = !rail && !destination && air < 120 && abs(lane - railX(j, pos)) < 175;
        for (int segment = from; segment < end && segment < m + 96; segment += 4) {
            int a = hide && segment < m + 1 ? m + 1 : segment;
            if (a < m - 10)
                continue;
            int b = segment + 4 > end ? end : segment + 4;
            if (a >= b) continue;
            int x = railX(j, a * M), z = railX(j, b * M), y = railY(j, a * M), v = railY(j, b * M);
            if ((a - from) % 12 == 0)
                box(place(a, x, 0), 15, y - 6, 16, NAVY);
            quad(tint, place(a, x - 31, y), place(b, z - 31, v), place(b, z + 31, v),
                 place(a, x + 31, y));
            quad(WHITE, place(a, x - 8, y + 2), place(b, z - 8, v + 2), place(b, z + 8, v + 2),
                 place(a, x + 8, y + 2));
            for (int s = -1; s <= 1; s += 2) {
                int l = x + s * 31, r = z + s * 31;
                quad(NAVY, place(a, l, y), place(b, r, v), place(b, r, v - 52),
                     place(a, l, y - 52));
                quad((clockTick / 5 + a / 4) % 3 ? tint : WHITE, place(a, l + s, y - 5),
                     place(b, r + s, v - 5), place(b, r + s, v - 34), place(a, l + s, y - 34));
            }
        }
    }
}
