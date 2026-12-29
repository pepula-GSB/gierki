#include <nds.h>
#include <stdio.h>
int main(void) {
    consoleDemoInit();
    setBrightness(3, 0);
    printf("\n   ZOOM PARADISE\n\n   START OK - %s\n\n   A = TEST\n", isDSiMode() ? "DSi" : "DS");
    for (;;) {
        swiWaitForVBlank();
        scanKeys();
        if (keysDown() & KEY_A)
            printf("   A OK\n");
    }
}
