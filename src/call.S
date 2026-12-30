// Reserve the Xenon argument home area before calling a dynamic export.
#include "../src/crates/xbox360-sys/thunks/macros.inc"
.text
.globl callDL
callDL:
    xbox360_frame 0x50
    mtctr 3
    mr 3,4
    mr 4,5
    bctrl
    xbox360_return 0x50
