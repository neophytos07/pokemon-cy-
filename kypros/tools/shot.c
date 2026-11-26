// Headless mGBA runner: shot ROM SCRIPT OUTDIR
// SCRIPT lines: "<frames> <keys> [shot]"  keys: any of A B S(start) E(select) U D L R or '-'
#include <mgba/core/core.h>
#include <mgba/core/config.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void dump(const char *dir, int n, const uint32_t *buf, unsigned w, unsigned h) {
    char p[512]; snprintf(p, sizeof p, "%s/shot_%03d.ppm", dir, n);
    FILE *f = fopen(p, "wb"); fprintf(f, "P6\n%u %u\n255\n", w, h);
    for (unsigned i = 0; i < w * h; i++) { uint32_t c = buf[i];
        unsigned char rgb[3] = { c & 0xFF, (c >> 8) & 0xFF, (c >> 16) & 0xFF }; fwrite(rgb, 1, 3, f); }
    fclose(f);
}
int main(int argc, char **argv) {
    struct mCore *core = mCoreFind(argv[1]);
    if (!core || !core->init(core)) { fprintf(stderr, "no core\n"); return 1; }
    mCoreInitConfig(core, NULL);
    unsigned w, h; core->desiredVideoDimensions(core, &w, &h);
    uint32_t *buf = calloc(w * h, 4); core->setVideoBuffer(core, (void *)buf, w);
    if (!mCoreLoadFile(core, argv[1])) { fprintf(stderr, "load fail\n"); return 1; }
    core->reset(core);
    FILE *s = fopen(argv[2], "r"); char line[256]; int shots = 0;
    while (fgets(line, sizeof line, s)) {
        int frames; char keys[32] = "-", act[16] = "";
        if (line[0] == '#' || sscanf(line, "%d %31s %15s", &frames, keys, act) < 1) continue;
        uint32_t k = 0;
        for (char *c = keys; *c; c++) switch (*c) {
            case 'A': k |= 1; break; case 'B': k |= 2; break; case 'E': k |= 4; break; case 'S': k |= 8; break;
            case 'R': k |= 16; break; case 'L': k |= 32; break; case 'U': k |= 64; break; case 'D': k |= 128; break; }
        for (int i = 0; i < frames; i++) {
            core->setKeys(core, ((k & 0xF0) ? (i < frames - 2) : (i < 4)) ? k : 0);  // dirs held, buttons tapped
            core->runFrame(core);
        }
        if (!strcmp(act, "shot")) dump(argv[3], shots++, buf, w, h);
    }
    printf("%d shots\n", shots); return 0;
}
