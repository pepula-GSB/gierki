// UV-mapped shipping crates. A 32x32 direct-colour tile uses 2 KiB.
static int crateTile, cliffTile, waterTile;
static int shadeGap(int a, int b) {
    int r = (a & 31) - (b & 31), g = (a >> 5 & 31) - (b >> 5 & 31), l = (a >> 10) - (b >> 10);
    return r * r + 2 * g * g + l * l;
}
// Pack the scratch tile to 16 colours. Bank A is full, so every kilobyte counts.
// Merge the two closest shades until they fit, which keeps small bright details.
static int packTile(int w, int h, int flags) {
    static u16 pal[64] __attribute__((aligned(4)));
    int hits[64] = {0}, used = 0, id;
    for (int i = 0; i < w * h; i++) {
        int c = pixels[i] & 32767, j = 0;
        while (j < used && pal[j] != c)
            j++;
        if (j == used && used < 64)
            pal[used++] = c;
        if (j < 64)
            hits[j]++;
    }
    while (used > 16) {
        int best = 1 << 30, a = 0, b = 1;
        for (int i = 0; i < used; i++)
            for (int j = i + 1; j < used; j++)
                if (shadeGap(pal[i], pal[j]) < best) {
                    best = shadeGap(pal[i], pal[j]);
                    a = hits[i] >= hits[j] ? i : j;
                    b = i + j - a;
                }
        hits[a] += hits[b];
        used--;
        pal[b] = pal[used];
        hits[b] = hits[used];
    }
    u8 *out = (u8 *)pixels;
    for (int i = 0; i < w * h; i++) {
        int c = pixels[i] & 32767, index = 0;
        for (int j = 1; j < used; j++)
            if (shadeGap(c, pal[j]) < shadeGap(c, pal[index]))
                index = j;
        out[i / 2] = i & 1 ? out[i / 2] | index << 4 : index;
    }
    DC_FlushRange(out, w * h / 2);
    DC_FlushRange(pal, 32);
    glGenTextures(1, &id);
    glBindTexture(0, id);
    glTexImage2D(0, 0, GL_RGB16, w == 32 ? TEXTURE_SIZE_32 : TEXTURE_SIZE_64,
                 h == 32 ? TEXTURE_SIZE_32 : TEXTURE_SIZE_64, 0, flags, out);
    glColorTableEXT(0, 0, 16, 0, 0, pal);
    return id;
}
static void makeCargo(void) {
    for (int j = 0; j < 32; j++)
        for (int i = 0; i < 32; i++) {
            int x = i < 16 ? i : 31 - i, y = j < 16 ? j : 31 - j;
            int t = (i * 17 + j * 7 + i * j) % 3;
            int c = C(22 + t, 10 + t + (i / 6) % 3, 3);
            if (i % 6 == 0)
                c = C(13, 5, 2);
            if (x == 4 || y == 4 || abs(x - y) == 3)
                c = C(12, 5, 2);
            if (x < 4 || y < 4 || abs(x - y) < 3)
                c = C(31, 18 + t, 5);
            if (x == 1 || y == 1 || x == y)
                c = C(31, 26, 13);
            if (x < 4 && y < 4)
                c = (x == 2 && y == 2) ? WHITE : NAVY;
            if (!x || !y)
                c = C(9, 4, 2);
            if (abs(i - 16) + abs(j - 16) < 8)
                c = WHITE;
            if (abs(i - 16) + abs(j - 16) < 7)
                c = RED;
            if (i >= 15 && i <= 17 && ((j >= 12 && j <= 16) || j == 19))
                c = WHITE;
            pixels[j * 32 + i] = c | BIT(15);
        }
    crateTile = packTile(32, 32, 0);
    for (int j = 0; j < 32; j++)
        for (int i = 0; i < 32; i++) {
            int u = (i + j / 4) % 16, v = (j + sinLerp(i * 1024) / 1970 + 32) % 32;
            int t = (i * 19 + j * 11 + i * j) % 3;
            int col = C(17 + t + u / 5, 13 + t + u / 5, 10 + t + u / 6);
            if (u < 2 || v == 14 || v == 25)
                col = C(12, 9, 7);
            if (u == 2 || v == 15 || v == 26)
                col = C(26, 21, 15);
            if (j < 4 + t + u / 5 || j > 29)
                col = C(7 + t, 18 + t * 3, 4);
            pixels[j * 32 + i] = col | BIT(15);
        }
    cliffTile = packTile(32, 32, 0);
    // Falling water: a few broad bands in five flat shades, like the painted falls.
    // Whole periods along both axes keep the scrolling loop seamless.
    static const int shades[] = {C(5, 21, 29), C(10, 25, 31), C(17, 29, 31), C(25, 31, 31), WHITE};
    // Half the vertical samples free 1 KiB for the fifth racer in bank A.
    for (int j = 0; j < 64; j += 2)
        for (int i = 0; i < 64; i++) {
            int bend = sinLerp(j * 512) / 3;
            int v = sinLerp(i * 512 * 5 + bend) + sinLerp(i * 512 * 3 + 9000) * 3 / 4 +
                    sinLerp(i * 512 * 9 + j * 512 + 4000) / 2 +
                    sinLerp(j * 512 * 2 + i * 512 * 7) / 2;
            int level = v < -3400 ? 0 : v < -900 ? 1 : v < 2100 ? 2 : v < 4700 ? 3 : 4;
            pixels[j / 2 * 64 + i] = shades[level] | BIT(15);
        }
    waterTile = packTile(64, 32, GL_TEXTURE_WRAP_S | GL_TEXTURE_WRAP_T);
}
static void plank(int col, V a, V b, V c, V d) {
    glColor(col);
    glTexCoord2t16(8, 504);
    pt(a);
    glTexCoord2t16(504, 504);
    pt(b);
    glTexCoord2t16(504, 8);
    pt(c);
    glTexCoord2t16(8, 8);
    pt(d);
}
static void cargoDraw(int m) {
    glBindTexture(0, crateTile);
    glBegin(GL_QUADS);
    for (int i = 0; i < NUM(cargo); i++) {
        int k = cargo[i].m, x = cargo[i].x * M;
        if (k > m + 130)
            break;
        if (k < m - 5 || smashed[i] || outside(place(k, x, 105), 300))
            continue;
        V a = place(k - 1, x - 110, 2), b = place(k - 1, x + 110, 2), c = place(k + 1, x + 110, 2),
          d = place(k + 1, x - 110, 2);
        V A = add(a, 0, 206, 0), B = add(b, 0, 206, 0), D = add(d, 0, 206, 0),
          E = add(c, 0, 206, 0);
        plank(C(30, 28, 25), a, b, B, A);
        plank(WHITE, A, B, E, D);
        if (k < m + 50) {
            plank(C(20, 17, 16), b, c, E, B);
            plank(C(22, 19, 17), d, a, A, D);
        }
    }
    glEnd();
    glBindTexture(0, 0);
}
static void splinters(int height) {
    if (!crash)
        return;
    int t = 34 - crash;
    for (int i = 0; i < 18; i++) {
        int s = i % 2 ? 1 : -1;
        int x = s * (25 + t * (4 + i % 7)) - hitSide * 28;
        int y = height + 84 + t * (16 + i % 13) - t * t;
        if (y < 8)
            continue;
        V v = {x, y, 15 + t * (i % 7)};
        int a = t * 1651 + i * 4570, u = sinLerp(a) / 178, h = cosLerp(a) / 178;
        quad(i % 3 == 0   ? SUN
             : i % 3 == 1 ? C(22, 9, 2)
                          : C(31, 18, 6),
             add(v, -u - h / 3, -h + u / 3, 0), add(v, u - h / 3, h + u / 3, 0),
             add(v, u + h / 3, h - u / 3, 0), add(v, -u + h / 3, -h - u / 3, 0));
    }
}
// Far ribbon uses the same samples as the near textured mesh.
static void distanceRoad(int start, int stop) {
    for (int k = start; k < stop;) {
        int n = k + ((k >= 2464 && k < 2584) ? 2 : 8);
        if (k < 2464 && n > 2464)
            n = 2464;
        if (k < PIER_END && n > PIER_END)
            n = PIER_END;
        if (k < 1296 && n > 1296)
            n = 1296;
        if (hiddenRoad(k, n)) {
            k = n;
            continue;
        }
        int w = width(k) * M, b = endWidth(n);
        if (pirate || k != 1296)
            quad(pirate ? (deck(k) ? C(22,12,5) : k < 1850 ? TEAL : SUN) : k < 400    ? C(30, 26, 22)
                 : k < 950  ? C(31, 27, 15)
                 : k < 1400 ? C(25, 16, 8)
                 : k < 1850 ? TEAL
                 : k < 2350 ? C(21, 17, 12)
                 : k < 2750 ? WHITE
                            : C(17, 21, 25),
                 place(k, -w, 0), place(k, w, 0), deckEnd(n, b, 0), deckEnd(n, -b, 0));
        for (int s = -1; s <= 1; s += 2) {
            int h = k >= 2350 && k < 2750 ? 105 : -83;
            quad(h > 0 ? OCEAN : TEAL, place(k, s * w, 0), deckEnd(n, s * b, 0),
                 deckEnd(n, s * (b + 75), h), place(k, s * (w + 75), h));
        }
        k = n;
    }
}
static V coastalPoint(int k, int side, int dx, int y) {
    V v = place(k, side * (width(k) * M + dx), 0);
    v.y = y - origin.y;
    return v;
}
// The cliff meets the lagoon as a solid headland, stepping down into the sea.
// Without it the runner sees the thin end of the roadside wall and sky behind.
static void headland(int m) {
    static const int out[] = {50, 760, 1560, 2420, 3300, 4300};
    static const int back[] = {0, 5, 1, 8, 4, 12};
    static const int rise[] = {1300, 1660, 1390, 1540, 930, 300};
    if (m >= 1862 || m < 1850 - 215)
        return;
    int crest = path[1850].p.y;
    for (int j = 0; j < 5; j++) {
        int k = 1850 + back[j], n = 1850 + back[j + 1];
        // Lean the top edge back, like the roadside face.
        plank(j % 2 ? C(25, 26, 24) : WHITE, coastalPoint(n, -1, out[j + 1], -70),
              coastalPoint(k, -1, out[j], -70),
              coastalPoint(k + (j ? 3 : 0), -1, out[j] + (j ? 60 : 166), crest + rise[j]),
              coastalPoint(n + 3, -1, out[j + 1] + 60, crest + rise[j + 1]));
    }
    // Boulders break the straight waterline.
    for (int j = 0; j < 3; j++) {
        int dx = 330 + j * 900, high = 190 + j * 70;
        V a = coastalPoint(1846 - j % 2 * 2, -1, dx + 260, -70),
          b = coastalPoint(1845 - j % 2 * 2, -1, dx - 230, -70);
        plank(C(27, 28, 27), a, b, add(b, -90, high, -170), add(a, 110, high + 60, -170));
    }
}
// Rock shell around the shortcut: outer face, sloping roof and a framed mouth.
static void tunnelShell(int lo, int m) {
    enum { FROM = 2100, TO = 2240, WALL = 600, EAVE = 1010 };
    for (int k = lo; k < m + 130; k += 4) {
        if (k < FROM || k >= TO)
            continue;
        int w = width(k) * M, tint = k % 8 ? WHITE : C(26, 28, 26);
        plank(C(14, 15, 16), place(k, -w - 60, 480), place(k + 4, -w - 60, 480),
              place(k + 4, -w / 2 - 20, 480), place(k, -w / 2 - 20, 480));
        plank(tint, place(k, -w / 2, 0), place(k + 4, -w / 2, 0), place(k + 4, -w / 2 - 25, WALL),
              place(k, -w / 2 - 25, WALL));
        plank(C(22, 27, 20), place(k, -w / 2 - 25, WALL), place(k + 4, -w / 2 - 25, WALL),
              place(k + 4, -w - 200, EAVE), place(k, -w - 200, EAVE));
    }
    if (FROM < m - 6 || FROM > m + 160)
        return;
    int w = width(FROM) * M;
    plank(WHITE, place(FROM, -w - 60, 480), place(FROM, -w / 2, 480), place(FROM, -w / 2 - 25, WALL),
          place(FROM, -w - 200, EAVE));
}
static V mix(V a, V b, int t) {
    return add(a, mul(b.x - a.x, t), mul(b.y - a.y, t), mul(b.z - a.z, t));
}
// Water faces the runner, bows out over the edge and widens as it drops.
// Corners run bottom left, bottom right, top right, top left.
static void sheet(V a, V b, V c, V d, V toward, int alpha) {
    static const int drop[] = {0, 330, 1250, 2700, 4096};
    static const int bow[] = {-1100, 900, 2100, 2600, 2700};
    int fall = 1024 - (clockTick * 26 & 1023);
    glBindTexture(0, waterTile);
    glPolyFmt(POLY_ALPHA(alpha) | POLY_CULL_NONE | POLY_FOG | POLY_ID(9));
    glBegin(GL_QUADS);
    for (int j = 0; j < 4; j++) {
        V p[4] = {mix(d, a, drop[j + 1]), mix(c, b, drop[j + 1]), mix(c, b, drop[j]),
                  mix(d, a, drop[j])};
        for (int i = 0; i < 4; i++) {
            int row = i < 2 ? j + 1 : j, o = bow[row];
            glColor(row == 0 ? WHITE : row == 2 ? C(27, 30, 31) : WHITE);
            glTexCoord2t16(i == 0 || i == 3 ? 0 : 1023, (fall + drop[row] * 3 / 8) / 2);
            pt(add(p[i], mul(toward.x, o), mul(toward.y, o), mul(toward.z, o)));
        }
    }
    glEnd();
}
// Rounded foam mound built from overlapping hexagons. Cyan behind, white in front.
static void foam(V a, V b, V toward, int size) {
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBegin(GL_QUADS);
    for (int layer = 0; layer < 2; layer++)
        for (int j = 0; j < 7; j++) {
            int edge = abs(j - 3), t = clockTick * 420 + j * 9100 + layer * 5000;
            int radius = size * (10 - edge * (layer ? 2 : 1)) / 10 + mul(size / 7, sinLerp(t));
            V v = mix(a, b, j * 4096 / 6 + (layer ? 0 : 250));
            int o = 2900 + layer * 500;
            v = add(v, mul(toward.x, o), mul(toward.y, o) + radius / 3 + (layer ? 0 : size / 3),
                    mul(toward.z, o));
            int h = radius * 7 / 8, x = radius / 2, c = layer ? WHITE : C(19, 30, 31);
            quad(c, add(v, -radius, 0, 0), add(v, -x, h, 0), add(v, x, h, 0), add(v, radius, 0, 0));
            quad(c, add(v, -radius, 0, 0), add(v, -x, -h, 0), add(v, x, -h, 0),
                 add(v, radius, 0, 0));
        }
    glEnd();
}
// The shortcut hides behind a fall that drops across its mouth.
static void tunnelFall(int m) {
    enum { K = 2100, TOP = 1290 };
    if (m > K + 14 || m < K - 160)
        return;
    int w = width(K) * M, in = -w / 2, out = -w;
    V toward = rel(place(K - 1, 0, 0), place(K, 0, 0));
    glBindTexture(0, cliffTile);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBegin(GL_QUADS);
    // Shaded recess above the mouth, then a buttress with a face, side and roof.
    plank(C(17, 18, 18), place(K, out - 60, 470), place(K, in, 470), place(K, in - 40, TOP + 10),
          place(K, out - 240, TOP + 10));
    plank(WHITE, place(K - 1, in - 30, 0), place(K - 1, in + 80, 0), place(K - 1, in - 20, 1190),
          place(K - 1, in - 130, 1430));
    plank(C(24, 25, 24), place(K - 1, in + 80, 0), place(K + 14, in, 0), place(K + 14, in - 25, 610),
          place(K - 1, in - 20, 1190));
    plank(C(27, 30, 24), place(K - 1, in - 20, 1190), place(K + 14, in - 25, 600),
          place(K + 24, out - 200, 1010), place(K - 1, out - 240, TOP + 70));
    // Stones on the lip split the edge of the water.
    plank(C(29, 30, 28), place(K - 2, out - 250, TOP - 90), place(K - 2, out - 60, TOP - 40),
          place(K - 1, out - 80, TOP + 130), place(K - 1, out - 270, TOP + 190));
    glEnd();
    V a = place(K, out - 40, -10), b = place(K, in - 20, -10), c = place(K, in - 110, TOP),
      d = place(K, out - 110, TOP);
    // Thin enough at close range to show the way in.
    sheet(a, b, c, d, toward, m > K - 45 ? 23 : 31);
    foam(a, b, toward, 92);
}
// A second fall leaves the headland and lands in the lagoon.
static void lagoonFall(int m) {
    enum { K = 1850 };
    if (m > K + 6 || m < K - 200)
        return;
    int crest = path[K].p.y + 1400;
    V toward = rel(place(K - 1, 0, 0), place(K, 0, 0));
    V a = coastalPoint(K, -1, 1390, -66), b = coastalPoint(K, -1, 900, -66),
      c = coastalPoint(K + 3, -1, 960, crest), d = coastalPoint(K + 3, -1, 1330, crest);
    sheet(a, b, c, d, toward, 31);
    foam(a, b, toward, 185);
}
static void oceanAndCliff(int lo, int m) {
    glBindTexture(0, tile[3]);
    glBegin(GL_QUADS);
    int driftU = (clockTick * 2) & 1023;
    for (int k = lo & ~7; k < m + 175; k += 8) {
        if (k >= 2456 && k < 2592)
            continue;
        for (int s = -1; s <= 1; s += 2) {
            int dx = (k < 952 || k >= 2752) ? 865 : 185;
            glColor(C(17, 26, 31));
            glTexCoord2t16(driftU, 0);
            pt(coastalPoint(k, s, dx, -66));
            glTexCoord2t16(driftU, 1024);
            pt(coastalPoint(k + 8, s, dx, -66));
            glColor(C(3, 15, 27));
            glTexCoord2t16(driftU + 6144, 1024);
            pt(coastalPoint(k + 8, s, 8330, -70));
            glTexCoord2t16(driftU + 6144, 0);
            pt(coastalPoint(k, s, 8330, -70));
        }
    }
    glEnd();
    glBindTexture(0, cliffTile);
    glBegin(GL_QUADS);
    for (int k = lo; k < m + 160; k += 4)
        if (k >= 1850 && k < 2350) {
            int l = -width(k) * M, r = -width(k + 4) * M;
            int a = 216 + abs(sinLerp(k * 730)) / 24, b = 216 + abs(sinLerp((k + 4) * 730)) / 24;
            plank(k % 8 ? WHITE : C(27, 29, 27), place(k, l - 50, -40), place(k + 4, r - 50, -40),
                  place(k + 4, r - b, 1300), place(k, l - a, 1300));
        }
    // Rock below the seaward edge. The road climbs well above the water here.
    for (int k = lo & ~7; k < m + 175; k += 8)
        if (k >= 1848 && k < 2352) {
            int w = width(k) * M, b = width(k + 8) * M;
            plank(k % 16 ? C(26, 27, 26) : C(23, 24, 24), coastalPoint(k, 1, 240, -70),
                  coastalPoint(k + 8, 1, 240, -70), place(k + 8, b, -4), place(k, w, -4));
        }
    headland(m);
    tunnelShell(lo, m);
    glEnd();
    lagoonFall(m);
    tunnelFall(m);
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBindTexture(0, 0);
}
static void shoreline(int lo, int m) {
    // Waterline is level even under the elevated viaduct and the hill climbs.
    for (int k = lo & ~7; k < m + 175; k += 8) {
        int n = k + 8;
        if (k >= 2456 && k < 2592)
            continue;
        for (int s = -1; s <= 1; s += 2) {
            int margin = k < 952 || k >= 2752 ? 680 : 0;
            int w = width(k) * M + margin, b = endWidth(n) + margin;
            V a = place(k, s * w, margin ? -36 : 0), d = deckEnd(n, s * b, margin ? -36 : 0);
            V c = coastalPoint(n, s, margin + 185, -66), f = coastalPoint(k, s, margin + 185, -66);
            if (k < 1848 || k >= 2352)
                quad(k < 952 || k >= 2752 ? (s < 0 ? C(8, 19, 7) : C(31, 26, 15))
                 : k < 1400           ? C(17, 9, 3)
                                      : C(11, 17, 21),
                 a, d, c, f);

            if (k < m + 84) {
                int dx = margin + 210 + sinLerp(k * 523 + clockTick * 141) / 64;
                quad(C(20, 31, 31), coastalPoint(k, s, dx, -58), coastalPoint(n, s, dx + 85, -58),
                     coastalPoint(n, s, dx + 118, -58), coastalPoint(k, s, dx + 58, -58));
            }
        }
    }
}
// Small volcanic islands: sand shelf, faceted rock and green crown.
static void island(int k, int x, int radius, int high) {
    V v = coastalPoint(k, x < 0 ? -1 : 1, abs(x), -70);
    if (outside(add(v, 0, high / 2, 0), radius + high / 2))
        return;
    V base[6], edge[6], rock[6], crown[6];
    for (int j = 0; j < 6; j++) {
        int u = mul(radius, cosLerp(5461 * j)), z = mul(radius, sinLerp(5461 * j));
        base[j] = add(v, u, 0, z);
        edge[j] = add(v, u * 4 / 5, 113, z * 4 / 5);
        rock[j] = add(v, u / 2, high - (j % 2 ? 70 : 120), z / 2);
        crown[j] = add(v, u / 3, high, z / 3);
    }
    for (int j = 0; j < 6; j++) {
        int l = (j + 1) % 6;
        quad(C(31, 27, 17), base[j], base[l], edge[l], edge[j]);
        quad(j % 2 ? C(15, 14, 13) : C(21, 19, 15), edge[j], edge[l], rock[l], rock[j]);
        quad(j % 2 ? C(6, 21, 6) : C(12, 26, 4), rock[j], rock[l], crown[l], crown[j]);
    }
    quad(GRASS, crown[0], crown[1], crown[2], crown[3]);
    quad(GRASS, crown[0], crown[3], crown[4], crown[5]);
}
static void backdrop(int m, int lo) {
    // Fixed anchors keep landmarks stationary when the camera turns.
    for (int k = lo; k < m + 165; k += 4) {
        int w = width(k) * M;
        int side = (k / 48) % 2 ? 1 : -1;
        int loop = k >= 2456 && k < 2592;
        if (loop)
            continue;
        int water = -62 - path[k].p.y;
        if (k % 48 == 20) {
            int dx = 3000 + (k * 73) % 1500, high = 480 + (k * 27) % 1040;
            if (k < 950 || k >= 1850)
                side = 1;
            glBegin(GL_QUADS);
            island(k, side * dx, 1120, high);
            glEnd();
            int x = side * (w + dx);
            prop(0, k, x - 155, water + high - 52, 598, 1350, 1, WHITE);
            prop(k % 96 == 20 ? 0 : 5, k, x + 201, water + high - 25, 410, 911, 0, WHITE);
            glBindTexture(0, 0);
        }
        if (k % 64 == 0 && k < 2350) {
            int x = (k < 950 || k > 1850 ? 1 : side) * (w + 1830);
            prop(7, k, x, water + sinLerp(clockTick * 187 + k * 32) / 167, 539, 943, k % 128 == 0,
                 WHITE);
        }
        if (k < 950 || k >= 2750) {
            if (k % 32 == 12)
                prop(0, k, -w - 666, -40, 900, 1970, 1, C(23, 28, 26));
            if (k % 16 == 0)
                prop(1, k, -w - 267, 80, 532, 422, 0, C(25, 29, 25));
            if (k % 48 == 32)
                prop(5, k, w + 295, -40, 263, 681, 0, WHITE);
            if (k % 32 == 8 && k >= 400)
                prop(3, k, w + 395, -25, 370, 476, k % 64 == 8, WHITE);
            if (k % 40 == 0 && k > 400 && k < 950)
                prop(0, k, w + 273, -20, 515, 1180, 1, WHITE);
        } else if (k < 1400) {
            if (k % 40 == 8) {
                int x = side * (w + 1176);
                glBindTexture(0, 0);
                glBegin(GL_QUADS);
                V p = place(k, x, water + 34);
                box(p, 671, 87, 492, C(23, 13, 6));
                for (int i = -1; i <= 1; i += 2)
                    box(add(p, i * 618, -79, 456), 31, 270, 31, C(16, 8, 2));
                glEnd();
                prop(8, k, x, water + 110, 646, 875, side < 0, WHITE);
                prop(0, k + 4, x + 398, water + 88, 563, 1186, 1, WHITE);
            }
        } else if (k < 1850) {
            if (k % 16 == 8)
                prop(3, k, side * (w + 270), 0, 330, 454, 0, WHITE);
            if (k % 24 == 4)
                prop(1, k, -side * (w + 179), 0, 385, 335, 1, WHITE);
            if (k % 40 == 24)
                prop(8, k, side * (w + 755), -22, 670, 780, 1, WHITE);
        } else if (k < 2350) {
            if (k % 16 == 4)
                prop(1, k, -w - 180, 1143, 649, 490, 0, WHITE);
            if (k % 40 == 12)
                prop(5, k, w + 57, 0, 165, 424, 1, WHITE);
        } else if (k % 12 == 0) {
            for (int s = -1; s <= 1; s += 2)
                prop(k % 36 ? 0 : 5, k, s * (w + 357), -63, 480, 1123, s > 0, WHITE);
        }
        glBindTexture(0, 0);
    }
    glBegin(GL_QUADS);
    for (int k = (lo + 7) & ~7; k < m + 96; k += 8) {
        int w = width(k) * M;
        if (k >= 2350 && k < 2750) {
            if (hiddenRoad(k, k + 1))
                continue;
            for (int s = -1; s <= 1; s += 2) {
                int x = w * s;
                quad(NAVY, place(k, x, 0), place(k, x, 543), place(k + 1, x, 543),
                     place(k + 1, x, 0));
                quad(k % 16 ? TEAL : SUN, place(k, x - s * 12, 154), place(k, x - s * 12, 493),
                     place(k + 1, x - s * 12, 493), place(k + 1, x - s * 12, 154));
                if (k % 32 == 0)
                    quad(OCEAN, place(k, x, 543), place(k, 0, 722), place(k + 1, 0, 722),
                         place(k + 1, x, 543));
            }
        } else if (k % 32 == 8 && (k < 400 || k >= 2750 || (k >= 950 && k < 1400))) {
            for (int s = -1; s <= 1; s += 2) {
                int x = s * (w + 24);
                V p = place(k, x, 0);
                panel(NAVY, p, 13, 773);
                for (int j = 0; j < 4; j++) {
                    V a = add(p, s * (j * 93 + 13), 738 + (j % 2) * 18, 0);
                    quad((j + k / 32) % 2 ? RED : TEAL, a, add(a, 95 * s, 0, 0),
                         add(a, 49 * s, -145, 8), a);
                }
            }
        }
    }
    glEnd();
}
