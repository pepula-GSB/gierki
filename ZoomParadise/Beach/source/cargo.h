static unsigned char smashed[NUM(cargo)];
static int crash, hitSide, breaks;
static void resetCargo(void) {
    crash = breaks = hitSide = 0;
    for (int i = 0; i < NUM(cargo); i++)
        smashed[i] = 0;
}
static void collideCargo(int old) {
    if (crash)
        crash--;
    if (air > 208 || rail || cut || tumble)
        return;
    int hit = 0;
    for (int i = 0; i < NUM(cargo); i++) {
        int z = cargo[i].m * M;
        if (z > pos + 158)
            break;
        int dx = lane - cargo[i].x * M;
        if (smashed[i] || old > z + 145 || abs(dx) > 148)
            continue;
        smashed[i] = 1;
        breaks++;
        hitSide = dx < 0 ? -1 : 1;
        hit = 1;
    }
    if (hit) {
        crash = 34;
        chain = burst = kickFX = drift = boost = 0;
        velocity = velocity * 2 / 7;
        tell(20, 34);
    }
}
