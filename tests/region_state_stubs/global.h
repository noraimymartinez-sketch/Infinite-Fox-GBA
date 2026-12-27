#ifndef TEST_GLOBAL_H
#define TEST_GLOBAL_H
#include <stdint.h>
#include <stddef.h>
#include <string.h>
typedef uint8_t u8;
typedef int8_t s8;
typedef uint16_t u16;
typedef int16_t s16;
typedef uint32_t u32;
typedef u8 bool8;
#define TRUE 1
#define FALSE 0
#define EWRAM_DATA
struct SaveBlock3
{
    u32 unrelatedEmeraldField;
    u16 infiniteRegionsMagic;
    u8 infiniteRegionsVersion;
    u8 infiniteRegionsCurrent;
    u8 infiniteRegionsUnlockedMask;
    u8 infiniteRegionsEventFlags[8];
};
extern struct SaveBlock3 *gSaveBlock3Ptr;
#endif
