// Alternate between two files. An interrupted write leaves the previous best intact.
typedef struct {
    uint32_t version, ticks[4], medals[4], check;
} LegacyResults;
typedef struct {
    uint32_t version, ticks[RACER_COUNT], medals[RACER_COUNT], check;
} Results;
static Results best;
static int saveSlot, storage, recordStatus;
static char savePath[2][40] = {"zoom_beach_a.dat", "zoom_beach_b.dat"};
static uint32_t resultCheck(const Results *r) {
    uint32_t value = 0x5a503101;
    for (int i = 0; i < (r->version == 1 ? 4 : RACER_COUNT); i++)
        value = value * 33u + r->ticks[i] * 7u + r->medals[i];
    return value;
}
static int readResults(int slot, Results *r) {
    FILE *f = fopen(savePath[slot], "rb");
    if (!f)
        return 0;
    uint32_t version;
    int ok = fread(&version, sizeof version, 1, f) == 1;
    rewind(f);
    if (ok && version == 1) {
        LegacyResults old;
        ok = fread(&old, sizeof old, 1, f) == 1;
        if (ok) {
            *r = (Results){.version = 1, .check = old.check};
            memcpy(r->ticks, old.ticks, sizeof old.ticks);
            memcpy(r->medals, old.medals, sizeof old.medals);
        }
    } else {
        ok = ok && version == 2 && fread(r, sizeof *r, 1, f) == 1;
    }
    fclose(f);
    if (!ok || resultCheck(r) != r->check)
        return 0;
    for (int i = 0; i < RACER_COUNT; i++)
        if (r->ticks[i] > 360000)
            return 0;
    return 1;
}
static void loadResults(void) {
    Results r;
    for (int slot = 0; slot < 2; slot++) {
        if (!readResults(slot, &r))
            continue;
        for (int i = 0; i < RACER_COUNT; i++)
            if (r.ticks[i] && (!best.ticks[i] || r.ticks[i] < best.ticks[i])) {
                best.ticks[i] = r.ticks[i];
                // Preserve the v1 checksum, but use current thresholds for every PB.
                best.medals[i] = medalFor(r.ticks[i]);
                saveSlot = slot;
            }
    }
}
static void finishRun(int id, int ticks) {
    recordStatus = 0;
    if (ticks <= 0 || ticks > 360000 || (best.ticks[id] && ticks >= (int)best.ticks[id]))
        return;
    best.version = 2;
    best.ticks[id] = ticks;
    best.medals[id] = medalFor(ticks);
    best.check = resultCheck(&best);
    recordStatus = -1;
    if (!storage)
        return;
    int slot = 1 - saveSlot;
    FILE *f = fopen(savePath[slot], "wb");
    if (!f)
        return;
    int ok = fwrite(&best, sizeof best, 1, f) == 1;
    Results copy;
    if (fclose(f) == 0 && ok && readResults(slot, &copy) && !memcmp(&best, &copy, sizeof best)) {
        saveSlot = slot;
        recordStatus = 1;
    }
}
