// The DS plays IMA ADPCM in hardware. Each track sits in main RAM, so a
// race never waits for the card, and one-shot effects keep their own channels.
extern const unsigned char song[], songEnd[], menuSong[], menuSongEnd[];
extern const unsigned char corsairSong[], corsairSongEnd[];
enum { SONG_RATE = 22050, RUSH_RATE = 23400, SONG_VOLUME = 104, MENU_VOLUME = 72 };
static int music = -1;
static void stopMusic(void) {
    if (music >= 0)
        soundKill(music);
    music = -1;
}
static void startMusic(int menu) {
    stopMusic();
    const unsigned char *data = menu ? menuSong : (pirate ? corsairSong : song);
    const unsigned char *end = menu ? menuSongEnd : (pirate ? corsairSongEnd : songEnd);
    int size = end - data;
    // Word zero holds the DS ADPCM predictor. Loop over the following data.
    music = soundPlaySample(data, SoundFormat_ADPCM, size, SONG_RATE,
                            menu ? MENU_VOLUME : SONG_VOLUME, 64, true, 1);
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
