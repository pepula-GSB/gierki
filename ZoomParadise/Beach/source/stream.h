#include <filesystem.h>
#include <maxmod9.h>

// The existing DS ADPCM asset is a single continuous IMA stream, low nibble first.
// Keep one compressed page and decode directly into Maxmod's PCM ring on ARM9.
static FILE *songFile;
static unsigned char page[4096];
static int cursor, bytes, sample, stepIndex, fastPhase, streaming, musicReady;
static int rewindSong(void) {
    unsigned char head[4];
    if (fseek(songFile, 0, SEEK_SET) || fread(head, 1, 4, songFile) != 4 || head[2] > 88)
        return 0;
    sample = (int16_t)(head[0] | head[1] << 8);
    stepIndex = head[2];
    cursor = bytes = 0;
    return 1;
}
static int nextSample(void) {
    static const int16_t scale[89] = {
        7,     8,     9,     10,    11,    12,    13,    14,    16,    17,    19,   21,    23,
        25,    28,    31,    34,    37,    41,    45,    50,    55,    60,    66,   73,    80,
        88,    97,    107,   118,   130,   143,   157,   173,   190,   209,   230,  253,   279,
        307,   337,   371,   408,   449,   494,   544,   598,   658,   724,   796,  876,   963,
        1060,  1166,  1282,  1411,  1552,  1707,  1878,  2066,  2272,  2499,  2749, 3024,  3327,
        3660,  4026,  4428,  4871,  5358,  5894,  6484,  7132,  7845,  8630,  9493, 10442, 11487,
        12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767};
    static const int8_t delta[] = {-1, -1, -1, -1, 2, 4, 6, 8};
    if (!musicReady)
        return 0;
    if (cursor >= bytes * 2) {
        bytes = fread(page, 1, sizeof page, songFile);
        cursor = 0;
        if (!bytes && feof(songFile) && rewindSong())
            bytes = fread(page, 1, sizeof page, songFile);
        if (!bytes) {
            musicReady = 0;
            return 0;
        }
    }
    int code = (page[cursor / 2] >> ((cursor & 1) * 4)) & 15;
    cursor++;
    int step = scale[stepIndex], d = step >> 3;
    if (code & 1)
        d += step >> 2;
    if (code & 2)
        d += step >> 1;
    if (code & 4)
        d += step;
    sample = CLAMP(sample + ((code & 8) ? -d : d), -32767, 32767);
    stepIndex = CLAMP(stepIndex + delta[code & 7], 0, 88);
    return sample;
}
static mm_word fillMusic(mm_word count, mm_addr dest, mm_stream_formats format) {
    (void)format;
    int16_t *out = dest;
    if (state == 3) {
        memset(out, 0, count * 2);
        return count;
    }
    for (mm_word i = 0; i < count; i++) {
        // Preserve the temporary 23400 Hz final stretch at a fixed output rate.
        if (pos >= 2560 * M && (fastPhase += 1350) >= 22050) {
            fastPhase -= 22050;
            nextSample();
        }
        out[i] = nextSample() * 104 / 128;
    }
    return count;
}
static void initMusic(void) {
    if (!nitroFSInit(NULL))
        return;
    songFile = fopen("nitro:/music.bin", "rb");
    if (songFile)
        musicReady = mmInitNoSoundbank();
}
static void startMusic(void) {
    static mm_stream stream = {22050, 4096, fillMusic, MM_STREAM_16BIT_MONO, MM_TIMER2, true};
    if (!musicReady || !rewindSong())
        return;
    fastPhase = 0;
    mmStreamOpen(&stream);
    streaming = 1;
}
static void stopMusic(void) {
    if (streaming)
        mmStreamClose();
    streaming = 0;
}
