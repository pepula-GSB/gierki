typedef struct {
    int x, y, z;
} V;
typedef struct {
    V p;
    int yaw, pitch, s, c, sp, cp;
} Frame;
static Frame path[3460];
static V origin;
static inline V add(V v, int x, int y, int z) { return (V){v.x + x, v.y + y, v.z + z}; }
static inline V rel(V v, V p) { return add(v, -p.x, -p.y, -p.z); }
static inline int mul(int a, int b) { return a * b >> 12; }
static void roadInit(void) {
    setCourse(pirate);
    int yaw = 0;
    if (pirate) {
        for (int i = 1; i < NUM(path); i++) {
            // Alternating S bends, then 450 degrees around the mast.
            int d = mul(87, sinLerp(i * 192));
            if (i > 396 && i < 950) d = mul(48, sinLerp((i - 396) * 264));
            if (i >= 950 && i < HELIX) d = mul(76, sinLerp((i - 950) * 234));
            if (i >= HELIX && i <= CREST)
                d = (i - HELIX) * 40960 / (CREST - HELIX) -
                    (i == HELIX ? 0 : (i - HELIX - 1) * 40960 / (CREST - HELIX));
            if (i > CREST && i < 1450) d = 0;
            if (i >= 1450) d = mul(i < 2350 ? 104 : 78, sinLerp((i - 1450) * 222));
            yaw += d;
            int rise = CLAMP(i - HELIX, 0, CREST - HELIX);
            int y = i < PIER_END ? PIER_DROP * rise / (CREST - HELIX) : 0;
            int pitch = i > HELIX && i < CREST ? 335 : 0;
            V a = path[i - 1].p;
            path[i] = (Frame){{a.x - mul(M, sinLerp(yaw)), y, a.z - mul(M, cosLerp(yaw))},
                               yaw, pitch, sinLerp(yaw), cosLerp(yaw), sinLerp(pitch), cosLerp(pitch)};
        }
        return;
    }
    path[0].c = path[0].cp = 4096;
    for (int i = 1; i < 3460; i++) {
        int p = 0, d = 0;
        if (i >= 150 && i < 263)
            d = 41;
        if (i >= 290 && i < 400)
            d = -44;
        if (i >= 400 && i < 950)
            d = mul(38, sinLerp((i - 400) * 119));
        if (i >= 950 && i < 1400)
            d = mul(33, sinLerp((i - 950) * 146));
        if (i >= 1400 && i < 1850)
            d = mul(49, sinLerp((i - 1400) * 146));
        if (i >= 1850 && i < 2350) {
            d = mul(58, sinLerp((i - 1850) * 131));
            p = 488;
        }
        if (i >= 2350 && i < 2470)
            p = -2340;
        if (i >= 2470 && i < 2580)
            p = (i - 2470) * 32768 / 110;
        if (i >= 2750 && i < 3000)
            d = -21;
        // Smooth hill profiles, with level approaches to the lagoon and loop.
        if (i < 400)
            p = mul(710, sinLerp(i * 32768 / 200));
        if (i >= 400 && i < 950)
            p = mul(422, sinLerp((i - 400) * 65536 / 550));
        if (i >= 950 && i < 1400)
            p = mul(602, sinLerp((i - 950) * 65536 / 450));
        if (i >= 2750 && i < 3200)
            p = mul(640, sinLerp((i - 2750) * 65536 / 450));
        if (i >= 1850 && i < 2350)
            p = 488 + mul(340, sinLerp((i - 1850) * 98304 / 500));
        if (i >= 2320 && i < 2380)
            p = 488 - (i - 2320) * 2828 / 60;
        if (i >= 2440 && i < 2470)
            p = -2340 * (2470 - i) / 30;
        // A right bend on each side of the loop. Ease curvature to zero
        // at the joins so the camera never snaps to the next heading.
        if (i >= 2380 && i < 2470)
            d = -mul(62, sinLerp((i - 2380) * 16384 / 90));
        if (i >= 2580 && i < 2670)
            d = -mul(85, sinLerp((i - 2580) * 16384 / 90));
        yaw += d;
        // The inverted half runs back at a different heading. This moves the
        // exit to the right while keeping the speed along the centreline.
        int heading = yaw;
        if (i >= 2470 && i < 2580)
            heading += mul(2420, 4096 - cosLerp(p));
        V a = path[i - 1].p;
        path[i] = (Frame){add(a, -mul(mul(128, sinLerp(heading)), cosLerp(p)), sinLerp(p) / 32,
                              -mul(mul(128, cosLerp(heading)), cosLerp(p))),
                          heading, p, sinLerp(heading), cosLerp(heading), sinLerp(p), cosLerp(p)};
    }
    // Raise only the deck. Apply the offset after integrating the path so
    // the lagoon and every later section retain their original world height.
    for (int i = PIER_END - 80; i < PIER_END; i++) {
        int phase = (i - PIER_END + 80) * 16384 / 80;
        path[i].p.y += (PIER_DROP * (4096 - cosLerp(phase)) + 4096) / 8192;
    }
}
// The lip and the first water sample share X/Z, but never interpolate Y.
static V roadDelta(int m) {
    V d = rel(path[m + 1].p, path[m].p);
    if (m + 1 == PIER_END)
        d.y += PIER_DROP;
    return d;
}
static inline V place(int m, int x, int y) {
    Frame *f = path + m;
    int dx = mul(y, f->sp), s = f->s, c = f->c;
    return add(rel(f->p, origin), mul(x, c) + mul(dx, s), mul(y, f->cp), mul(-x, s) + mul(dx, c));
}

static inline V deckEnd(int n, int x, int h) {
    return place(n, x, h + (n == PIER_END ? PIER_DROP : 0));
}
static inline int endWidth(int n) {
    return width(n == PIER_END ? n - 1 : n) * M;
}
