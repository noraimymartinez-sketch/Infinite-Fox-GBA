#ifndef TEST_REGION_STATE_H
#define TEST_REGION_STATE_H
#include "global.h"
enum InfiniteRegionsKantoEventFlag
{
    INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN,
};
enum InfiniteRegionsRegion
{
    INFINITE_REGIONS_REGION_KANTO,
    INFINITE_REGIONS_REGION_JOHTO,
    INFINITE_REGIONS_REGION_HOENN,
    INFINITE_REGIONS_REGION_SEVII,
    INFINITE_REGIONS_REGION_SINNOH,
    INFINITE_REGIONS_REGION_UNOVA,
    INFINITE_REGIONS_REGION_KALOS,
    INFINITE_REGIONS_REGION_ALOLA,
    INFINITE_REGIONS_REGION_COUNT
};
void InfiniteRegions_Init(void);
bool8 InfiniteRegions_IsRegionValid(u8 region);
bool8 InfiniteRegions_IsRegionUnlocked(u8 region);
bool8 InfiniteRegions_UnlockRegion(u8 region);
bool8 InfiniteRegions_SetCurrentRegion(u8 region);
bool8 InfiniteRegions_PrepareTravel(u8 region, s8 mapGroup, s8 mapNum, s8 warpId, s16 x, s16 y);
u8 InfiniteRegions_GetCurrentRegion(void);
u8 InfiniteRegions_GetUnlockedRegionMask(void);
bool8 InfiniteRegions_SetEventFlag(u8 region, u8 flag);
bool8 InfiniteRegions_GetEventFlag(u8 region, u8 flag);
void Special_InfiniteRegionsStarterChosen(void);
void Special_InfiniteRegionsStarterChosenCheck(void);
#endif
