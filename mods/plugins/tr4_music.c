/* The level's music after the guide has spoken (USA disc, SLUS-00885).
 *
 * When one of the guide's lines ends, the game's music player starts the level's ambience again, and a few frames later the guide's routine, in
 * the level's own code, sees the track change and calls S_CDStop: the ambience is cut and nothing starts it again before the next loading.
 * This replacement leaves out that one call: a stop asked by level code, of an ambience that has only just restarted. Every other stop runs as
 * before, so a line skipped while it is still being spoken is cut as before. */
#include <stdint.h>

#include "cpu_state.h"
#include "mod_plugins.h"

#define CD_STOP       0x00065748u   /* S_CDStop; the program runs in the first segment */
#define PROGRAM_END   0x000A9000u   /* callers above it are code loaded with a level */
#define XA_TRACK      0x800AA730u   /* u16: the track the player is on */
#define XA_STATE      0x800AA760u   /* u8: 2..5 while a track is being started, 6 when it plays */
#define AMBIENCE      0x800A8DB8u   /* u8: the level's ambience track */

static int keep_ambience(struct CPUState* cpu, uint32_t address) {
    (void)address;
    if ((cpu->gpr[31] & 0x1FFFFFFFu) < PROGRAM_END) return 0;
    uint8_t state = psx_mod_read_byte(XA_STATE);
    return state >= 2 && state <= 5 && psx_mod_read_half(XA_TRACK) == psx_mod_read_byte(AMBIENCE);
}

static void activate(void) { (void)psx_mod_set_function_replacement(CD_STOP, keep_ambience); }

PSX_MOD_CONSTRUCTOR(tr4_register_music)
{
    (void)psx_mod_register_activation_plugin("tomb-raider-4.music", activate);
}
