// Headless mGBA driver. Commands on stdin, one per line:
//   run <frames> <keymask>   r8|r16|r32 <hexaddr>   w16 <hexaddr> <hexvalue>   shot <file.ppm>   keep   back   reset
#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/gba/core.h>
#include <mgba-util/vfs.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void quiet(struct mLogger* l, int c, enum mLogLevel v, const char* f, va_list a) { (void)l; (void)c; (void)v; (void)f; (void)a; }
static struct mLogger logger = { .log = quiet };

int main(int argc, char** argv) {
    if (argc < 2) return 2;
    mLogSetDefaultLogger(&logger);
    struct mCore* core = GBACoreCreate();
    core->init(core);
    mCoreInitConfig(core, NULL);
    static color_t buf[240 * 160];
    core->setVideoBuffer(core, buf, 240);
    if (!mCoreLoadFile(core, argv[1])) { fprintf(stderr, "cannot load ROM\n"); return 1; }
    core->loadSave(core, VFileMemChunk(NULL, 0));
    core->reset(core);
    char line[512], file[400];
    unsigned a, b;
    void* state = malloc(core->stateSize(core));
    while (fgets(line, sizeof line, stdin)) {
        if (sscanf(line, "run %u %u", &a, &b) == 2) {
            core->setKeys(core, b);
            while (a--) core->runFrame(core);
            puts("ok");
        } else if (sscanf(line, "r8 %x", &a) == 1) printf("%u\n", core->busRead8(core, a));
        else if (sscanf(line, "r16 %x", &a) == 1) printf("%u\n", core->busRead16(core, a));
        else if (sscanf(line, "r32 %x", &a) == 1) printf("%u\n", core->busRead32(core, a));
        else if (sscanf(line, "w16 %x %x", &a, &b) == 2) { core->busWrite16(core, a, b); puts("ok"); }
        else if (!strncmp(line, "keep", 4)) { core->saveState(core, state); puts("ok"); }
        else if (!strncmp(line, "back", 4)) { core->loadState(core, state); puts("ok"); }
        else if (!strncmp(line, "reset", 5)) { core->reset(core); puts("ok"); }
        else if (sscanf(line, "shot %399[^\n]", file) == 1) {
            FILE* f = fopen(file, "wb");
            fprintf(f, "P6 240 160 255\n");
            for (int i = 0; i < 240 * 160; i++) fwrite(&buf[i], 1, 3, f);
            fclose(f);
            puts("ok");
        }
        fflush(stdout);
    }
    return 0;
}
