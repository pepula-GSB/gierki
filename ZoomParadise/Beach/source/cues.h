// Short, self-terminating DS samples. No timers or per-frame sound polling.
enum Cue { MOVE, ACCEPT, BACK, PREVIEW, COUNT_IN, GO_TONE, CUE_COUNT };
static s8 clicks[4][2048] __attribute__((aligned(4)));
static s8 beep[2560] __attribute__((aligned(4)));
static s8 startTone[6144] __attribute__((aligned(4)));

static void makeCues(void) {
    // At 16384 Hz, one Hz advances the libnds sine phase by two.
    const int first[] = {1010, 740, 990, 610};
    const int second[] = {1480, 1480, 495, 910};
    for (int c = MOVE; c <= PREVIEW; c++) {
        int phase = 0, split = c == MOVE ? 240 : 820;
        for (int i = 0; i < 2048; i++) {
            phase += 2 * (i < split ? first[c] : second[c]);
            int t = i < split ? i : i - split;
            int len = i < split ? split : 2048 - split;
            int env = (len - t) * 128 / len;
            env = env * env / 128 * CLAMP(t, 0, 36) / 36;
            int tone = sinLerp(phase) + sinLerp(phase * 2) / 4;
            clicks[c][i] = tone * env / 6144;
        }
    }
    for (int high = 0; high < 2; high++) {
        s8 *dst = high ? startTone : beep;
        int n = high ? sizeof startTone : sizeof beep;
        int hz = high ? 1760 : 880;
        for (int i = 0; i < n; i++) {
            int phase = 2 * i * hz;
            int tone = sinLerp(phase) + sinLerp(3 * phase) / 4;
            int env = CLAMP(i, 0, 48) * CLAMP(n - i, 0, n / 3) / (n / 3);
            dst[i] = tone * env / 2048;
        }
    }
    DC_FlushRange(clicks, sizeof clicks);
    DC_FlushRange(beep, sizeof beep);
    DC_FlushRange(startTone, sizeof startTone);
}
static void playCue(enum Cue cue) {
    const s8 *data = cue == GO_TONE ? startTone : cue == COUNT_IN ? beep : clicks[cue];
    int size = cue == GO_TONE ? sizeof startTone : cue == COUNT_IN ? sizeof beep : sizeof clicks[0];
    int volume = cue == GO_TONE ? 84 : cue == COUNT_IN ? 79 : cue == MOVE ? 85 : 99;
    soundPlaySample(data, SoundFormat_8Bit, size, 16384, volume, 64, false, 0);
}
