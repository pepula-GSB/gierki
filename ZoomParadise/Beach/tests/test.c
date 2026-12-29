#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <math.h>
enum {
    KEY_A = 1,
    KEY_B = 2,
    KEY_X = 4,
    KEY_Y = 8,
    KEY_L = 16,
    KEY_R = 32,
    KEY_LEFT = 64,
    KEY_RIGHT = 128,
    KEY_DOWN = 256
};
int sinLerp(int t) { return sin(t * 6.28318530718 / 32768) * 4096; }
#include "race.h"
int main(void) {
    for (int i = 0; i < 4; i++) {
        startRace();
        int last = 0;
        while (pos < END && elapsed < 15000) {
            int m = pos / M;
            int keys = KEY_A | (i ? KEY_Y : 0) | (i >= 2 && m >= 1400 && m < 1850 ? KEY_X : 0);
            if (i == 3) {
                if ((m >= 534 && m < 591) || (m >= 2055 && m < 2110))
                    keys |= KEY_LEFT;
                if ((m >= 719 && m < 763) || (m >= 1030 && m < 1095) || (m >= 2250 && m < 2279))
                    keys |= KEY_RIGHT;
                if (m >= 1255 && m < 1278)
                    keys |= KEY_LEFT;
                if (m >= 589 && m < 595)
                    keys |= KEY_B;
            }
            if (i == 3 && keys != last)
                printf("frame %d keys %d at %d m\n", elapsed + 247, keys, m);
            advance(keys, keys & ~last);
            last = keys;
            assert(energy >= 0 && energy <= 1000);
        }
        assert(pos == END && checkpoint == 4);
        printf("%d: %.2f sec, rank %d, score %d, crystals %d\n", i, elapsed / 60.0, rank, score,
               crystals);
    }
}
