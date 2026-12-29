// The DS plays IMA ADPCM in hardware. The whole track sits in main RAM, so a
// race never waits for the card, and one-shot effects keep their own channels.
extern const unsigned char song[], songEnd[];
enum { SONG_RATE = 22050, RUSH_RATE = 23400, SONG_VOLUME = 104 };
static int music = -1;
static void startMusic(void) {
    if (music >= 0)
        soundKill(music);
    music = soundPlaySample(song, SoundFormat_ADPCM, songEnd - song, SONG_RATE, SONG_VOLUME, 64,
                            true, 1);
}
static void stopMusic(void) {
    if (music >= 0)
        soundKill(music);
    music = -1;
}
// Resuming a killed channel would restart the track, so pause by muting it.
static void muteMusic(int muted) {
    if (music >= 0)
        soundSetVolume(music, muted ? 0 : SONG_VOLUME);
}
static void rushMusic(void) {
    if (music >= 0)
        soundSetFreq(music, RUSH_RATE);
}
