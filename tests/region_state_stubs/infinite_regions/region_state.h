#ifndef TEST_REGION_STATE_H
#define TEST_REGION_STATE_H
#include "global.h"
enum InfiniteRegionsKantoEventFlag
{
    INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN,
    INFINITE_REGIONS_KANTO_EVENT_PEWTER_BADGE,
    INFINITE_REGIONS_KANTO_EVENT_MUSEUM_REWARD,
    INFINITE_REGIONS_KANTO_EVENT_VIRIDIAN_FOREST_SIDE_EVENT,
    INFINITE_REGIONS_KANTO_EVENT_CERULEAN_BADGE,
    INFINITE_REGIONS_KANTO_EVENT_CERULEAN_TM_REWARD,
    INFINITE_REGIONS_KANTO_EVENT_MT_MOON_RESEARCH,
    INFINITE_REGIONS_KANTO_EVENT_COUNT,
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
u16 Special_InfiniteRegionsStarterChosen(void);
u16 Special_InfiniteRegionsStarterChosenCheck(void);
u16 Special_InfiniteRegionsPewterBadgeEarned(void);
u16 Special_InfiniteRegionsPewterBadgeCheck(void);
u16 Special_InfiniteRegionsMuseumRewardClaimed(void);
u16 Special_InfiniteRegionsMuseumRewardCheck(void);
u16 Special_InfiniteRegionsForestEventCompleted(void);
u16 Special_InfiniteRegionsForestEventCheck(void);
u16 Special_InfiniteRegionsCeruleanBadgeEarned(void);
u16 Special_InfiniteRegionsCeruleanBadgeCheck(void);
u16 Special_InfiniteRegionsCeruleanTmClaimed(void);
u16 Special_InfiniteRegionsCeruleanTmCheck(void);
u16 Special_InfiniteRegionsMtMoonResearchCompleted(void);
u16 Special_InfiniteRegionsMtMoonResearchCheck(void);
#endif
