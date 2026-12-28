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
#define MAP_INFINITE_REGIONS_PALLET_TOWN 1
#define MAP_GROUP(map) ((s8)2)
#define MAP_NUM(map) ((s8)7)
#define WARP_ID_NONE ((s8)-1)
#define TRAINER_FLAGS_LEGACY_COUNT 864
#define TRAINER_FLAGS_EXTENDED_COUNT 1184
#define TRAINER_FLAGS_EXTENDED_BYTES (TRAINER_FLAGS_EXTENDED_COUNT / 8)
#define MAX_TRAINERS_COUNT 2048
#define TRAINER_CALE_KANTO_ROUTE24 880
#define TRAINER_ALI_KANTO_ROUTE24 881
#define TRAINER_TIMMY_KANTO_ROUTE24 882
#define TRAINER_RELI_KANTO_ROUTE24 883
#define TRAINER_ETHAN_KANTO_ROUTE24 884
#define TRAINER_SHANE_KANTO_ROUTE24 885
struct SaveBlock3
{
    u32 unrelatedEmeraldField;
    u16 infiniteRegionsMagic;
    u8 infiniteRegionsVersion;
    u8 infiniteRegionsCurrent;
    u8 infiniteRegionsUnlockedMask;
    u8 infiniteRegionsEventFlags[8];
    u8 infiniteRegionsTrainerFlags[TRAINER_FLAGS_EXTENDED_BYTES];
};
extern struct SaveBlock3 *gSaveBlock3Ptr;
#endif
