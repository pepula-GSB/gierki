#include <nds.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../../Pinguini/pinguini.h"
#include "race.h"
#include "world.h"
extern const unsigned char sky[], palette[], font[];
static int chime = -1, state = 0, timer = 0;
#include <fat.h>
#include "records.h"
#include "audio.h"
#include "cues.h"
#include "ui.h"
// Short 8-bit impact, followed by two quieter splinters.
static s8 wood[3072] __attribute__((aligned(4)));
static void makeImpact(void) {
    unsigned seed = 765;
    int phase = 0;
    for (int i = 0; i < 3072; i++) {
        seed = 1664525u * seed + 1013904223u;
        int noise = (int)(seed >> 24) - 128;
        int t = i < 490 ? i : i < 1150 ? i - 490 : i - 1150;
        int env = i < 490 ? 480 : i < 1150 ? 300 : 190;
        int crack = noise * CLAMP(env - t, 0, env) / 830;
        phase += 222 + CLAMP(1200 - i * 3, 0, 1200);
        wood[i] = CLAMP(crack + sinLerp(phase) * (3072 - i) / 210000, -126, 126);
    }
    DC_FlushRange(wood, sizeof wood);
}
static Results courseBest[2];
static int courseSlot[2];
static void selectTrack(int id) {
    courseBest[pirate] = best;
    courseSlot[pirate] = saveSlot;
    pirate = id;
    best = courseBest[id];
    saveSlot = courseSlot[id];
    if (storage) {
        for (int i=0;i<2;i++)
            snprintf(savePath[i],sizeof savePath[i],"%szoom_%s_%c.dat",fatGetDefaultDrive(),
                     pirate ? "corsair" : "beach",'a'+i);
        loadResults();
    }
    roadInit();
    buildMap();
    startRace();
}
static void init(void) {
    videoSetMode(MODE_5_3D);
    videoSetModeSub(MODE_5_2D);
    lcdMainOnTop();
    vramSetBankA(VRAM_A_TEXTURE);
    vramSetBankE(VRAM_E_TEX_PALETTE);
    vramSetBankB(VRAM_B_MAIN_BG_0x06000000);
    vramSetBankD(VRAM_D_MAIN_BG_0x06020000);
    vramSetBankC(VRAM_C_SUB_BG);
    skyId = bgInit(3, BgType_Bmp8, BgSize_B8_512x256, 0, 0);
    bgWrapOn(skyId);
    bgSetPriority(skyId, 3);
    memcpy(BG_PALETTE, palette, 512);
    bgSetPriority(bgInit(2, BgType_Bmp8, BgSize_B8_256x256, 8, 0), 0);
    bgInitSub(3, BgType_Bmp16, BgSize_B16_256x256, 0, 0);
    glInit();
    glEnable(GL_TEXTURE_2D | GL_ANTIALIAS | GL_FOG);
    glFogColor(15, 26, 31, 31);
    glFogShift(7);
    glFogOffset(32512);
    for (int i = 0; i < 32; i++)
        glFogDensity(i, i * i * i / 292);
    REG_BG0CNT = (REG_BG0CNT & ~3) | 1;
    glClearColor(0, 0, 0, 0);
    glClearPolyID(63);
    glClearDepth(0x7fff);
    glViewport(0, 0, 255, 191);
    glMatrixMode(GL_TEXTURE);
    glLoadIdentity();
    texture = pinguiniLoad();
    soundEnable();
    storage = fatInitDefault();
    if (storage) {
        const char *root = fatGetDefaultDrive();
        if (strcmp(root, "sd:/") && strcmp(root, "fat:/"))
            storage = 0;
        else
            for (int i = 0; i < 2; i++)
                snprintf(savePath[i], sizeof savePath[i], "%szoom_beach_%c.dat", root, 'a' + i);
    }
    if (storage)
        loadResults();
    makeImpact();
    makeTiles();
    loadCoast();
    makeCargo();
    loadCrew();
    roadInit();
    buildMap();
    startRace();
}
static volatile unsigned frames;
static void countFrame(void) {
    frames++;
    latchSky();
}
int main(void) {
    init();
    makeCues();
    startMusic(1);
    int prev = 0;
    unsigned last = 0, fpsStart = 0, rendered = 0;
    irqSet(IRQ_VBLANK, countFrame);
    irqEnable(IRQ_VBLANK);
    while (1) {
        scanKeys();
        int keys = keysHeld(), press = keys & ~prev;
        prev = keys;
        int oldGallery = gallery, oldPose = pose, oldState = state;
        if (picking && (press & KEY_TOUCH)) {
            touchPosition touch;
            touchRead(&touch);
            int x = touch.px, y = touch.py;
            if (y >= 33 && y <= 101 && x >= 4 && x < 252)
                gallery = cards[(x - 4) / 50] + 1;
            else if (y >= 105 && y < 138)
                press |= x < 128 ? KEY_LEFT : KEY_RIGHT;
            else if (y >= 139 && y < 159)
                press |= x < 128 ? KEY_X : KEY_Y;
            else if (y >= 160)
                press |= x < 110 ? KEY_B : KEY_A;
        }
        unsigned now = frames, steps = now - last;
        last = now;
        if ((state == 1 || state == 2) && (press & KEY_SELECT)) {
            stats = !stats;
            rendered = fps = 0;
            fpsStart = now;
        }
        if (stats && now - fpsStart >= 60) {
            fps = (rendered * 60 + (now - fpsStart) / 2) / (now - fpsStart);
            fpsStart = now;
            rendered = 0;
        }
        if (!steps)
            steps = 1;
        for (unsigned k = 0; k < steps && k < 12; k++) {
            if (k)
                press = 0;
            if (!state && gallery) {
                if ((press & KEY_B) || (!picking && (press & KEY_X))) {
                    gallery = picking = 0;
                } else if (picking && (press & (KEY_A | KEY_START))) {
                    player = gallery - 1;
                    gallery = picking = 0;
                    startRace();
                    timer = 180;
                    state = 1;
                    stopMusic();
                    playCue(COUNT_IN);
                } else {
                    if (press & (KEY_L | (picking ? KEY_LEFT : 0)))
                        gallery = nextRacer(gallery - 1, -1) + 1;
                    if (press & (KEY_R | (picking ? KEY_RIGHT : 0)))
                        gallery = nextRacer(gallery - 1, 1) + 1;
                    if (press & KEY_Y)
                        pose = pose == 2 ? 0 : 2;
                    if (press & (picking ? KEY_X : KEY_A))
                        pose = !pose;
                    if (!picking)
                        turn = (turn + ((keys & KEY_RIGHT)  ? 360
                                        : (keys & KEY_LEFT) ? -360
                                                            : 0)) &
                               32767;
                }
            } else if (!state && (press & (KEY_LEFT | KEY_RIGHT | KEY_L | KEY_R))) {
                selectTrack(!pirate);
                playCue(MOVE);
                last = frames;
                break;
            } else if (!state && (press & KEY_X)) {
                gallery = 1;
                turn = pose = 0;
            } else if ((state == 0 || state == 4) && (press & (KEY_A | KEY_START))) {
                if (state == 4)
                    startMusic(1);
                state = 0;
                startRace();
                gallery = player + 1;
                picking = 1;
                turn = 0;
                pose = 1;
            } else if (state == 1) {
                --timer;
                if (timer == 120 || timer == 60)
                    playCue(COUNT_IN);
                if (!timer) {
                    state = 2;
                    playCue(GO_TONE);
                    startMusic(0);
                }
            } else if (state == 2) {
                if (press & KEY_START) {
                    state = 3;
                    muteMusic(1);
                    playCue(BACK);
                } else {
                    int before = pos, fruitBefore = score;
                    advance(keys, press);
                    if (gunSound)
                        soundPlaySample(wood, SoundFormat_8Bit, sizeof wood, 8192, 124,
                                        gunSide() < 0 ? 20 : 108, false, 0);
                    if (impact)
                        soundPlaySample(wood, SoundFormat_8Bit, sizeof wood, 24576, 110, 64, false, 0);
                    if (crash == 34)
                        soundPlaySample(wood, SoundFormat_8Bit, sizeof wood, 16384, 112, 64, false,
                                        0);
                    if (chime >= 0 && (!flash || flash <= 6)) {
                        soundKill(chime);
                        chime = -1;
                    }
                    if (score > fruitBefore) {
                        if (chime >= 0)
                            soundKill(chime);
                        chime = soundPlayPSG(DutyCycle_25, 880 + chain * 48, 20, 64);
                    }
                    if (before < (pirate ? 3000 : 2560) * M && pos >= (pirate ? 3000 : 2560) * M)
                        rushMusic();
                    if (pos == END) {
                        state = 4;
                        finishRun(player, elapsed);
                    }
                }
            } else if (state == 3) {
                if (press & KEY_START) {
                    state = 2;
                    muteMusic(0);
                    playCue(ACCEPT);
                } else if (press & KEY_SELECT) {
                    startMusic(1);
                    state = 0;
                    startRace();
                }
            }
            if (state != 2 && chime >= 0) {
                soundKill(chime);
                chime = -1;
            }
            if (state != 3)
                clockTick = (clockTick + 1) % 1000000;
        }
        // One cue per change, regardless of touch, D-pad or simulation catch-up.
        if (state == 0) {
            if (oldState == 3 || (oldGallery && !gallery))
                playCue(BACK);
            else if (!oldGallery && gallery)
                playCue(ACCEPT);
            else if (oldGallery != gallery)
                playCue(MOVE);
            else if (oldPose != pose)
                playCue(PREVIEW);
        }
        if (gallery)
            showroom();
        else
            drawWorld();
        rendered++;
        ui();
        swiWaitForVBlank();
    }
}
