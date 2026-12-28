#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "global.h"
#include "infinite_regions/region_state.h"

struct SaveBlock3 gTestSaveBlock;
struct SaveBlock3 *gSaveBlock3Ptr = &gTestSaveBlock;
u16 gSpecialVar_0x8004;
static bool8 sWarpStarted;
static s8 sWarpGroup, sWarpMap, sWarpId;
static s16 sWarpX, sWarpY;

void SetWarpDestination(s8 mapGroup, s8 mapNum, s8 warpId, s16 x, s16 y)
{
    sWarpGroup = mapGroup;
    sWarpMap = mapNum;
    sWarpId = warpId;
    sWarpX = x;
    sWarpY = y;
}

void WarpIntoMap(void)
{
    sWarpStarted = TRUE;
}

void Special_InfiniteRegionsTravel(void);

int main(void)
{
    struct SaveBlock3 saved;

    memset(&gTestSaveBlock, 0, sizeof(gTestSaveBlock));
    gTestSaveBlock.unrelatedEmeraldField = 0xA55A1234;
    InfiniteRegions_Init();
    assert(gTestSaveBlock.infiniteRegionsMagic == 0x4952);
    assert(gTestSaveBlock.infiniteRegionsVersion == 2);
    assert(InfiniteRegions_GetCurrentRegion() == INFINITE_REGIONS_REGION_KANTO);
    assert(InfiniteRegions_GetUnlockedRegionMask() == 1);
    assert(gTestSaveBlock.unrelatedEmeraldField == 0xA55A1234);
    assert(!InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN));
    assert(Special_InfiniteRegionsStarterChosen() == 0);
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN));
    assert(Special_InfiniteRegionsStarterChosenCheck() == TRUE);
    assert(!InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_PEWTER_BADGE));
    assert(Special_InfiniteRegionsPewterBadgeEarned() == 0);
    assert(Special_InfiniteRegionsPewterBadgeCheck() == TRUE);
    assert(Special_InfiniteRegionsMuseumRewardClaimed() == 0);
    assert(Special_InfiniteRegionsMuseumRewardCheck() == TRUE);
    assert(Special_InfiniteRegionsForestEventCompleted() == 0);
    assert(Special_InfiniteRegionsForestEventCheck() == TRUE);
    assert(!Special_InfiniteRegionsCascadeBadgeCheck());
    assert(Special_InfiniteRegionsCascadeBadgeEarned() == 0);
    assert(Special_InfiniteRegionsCascadeBadgeCheck() == TRUE);
    assert(Special_InfiniteRegionsCeruleanTmClaimed() == 0);
    assert(Special_InfiniteRegionsCeruleanTmCheck() == TRUE);
    assert(Special_InfiniteRegionsMtMoonResearchCompleted() == 0);
    assert(Special_InfiniteRegionsMtMoonResearchCheck() == TRUE);
    assert(!InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_JOHTO, INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN));

    /* Extended trainer flags must not overlap the legacy Emerald flag range. */
    assert(!InfiniteRegions_HasTrainerBeenFought(863));
    assert(!InfiniteRegions_SetTrainerDefeated(863));
    assert(InfiniteRegions_SetTrainerDefeated(864));
    assert(InfiniteRegions_HasTrainerBeenFought(864));
    assert(InfiniteRegions_SetTrainerDefeated(865));
    assert(InfiniteRegions_ClearTrainerDefeated(864));
    assert(!InfiniteRegions_HasTrainerBeenFought(864));
    assert(InfiniteRegions_HasTrainerBeenFought(865));
    assert(InfiniteRegions_SetTrainerDefeated(2043));
    assert(InfiniteRegions_HasTrainerBeenFought(2043));
    assert(!InfiniteRegions_SetTrainerDefeated(2048));

    assert(InfiniteRegions_UnlockRegion(INFINITE_REGIONS_REGION_JOHTO));
    assert(InfiniteRegions_SetCurrentRegion(INFINITE_REGIONS_REGION_JOHTO));
    assert(InfiniteRegions_SetEventFlag(INFINITE_REGIONS_REGION_JOHTO, 3));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_JOHTO, 3));

    /* Simulate a save, power cycle, and load into a fresh SaveBlock3 buffer. */
    saved = gTestSaveBlock;
    memset(&gTestSaveBlock, 0, sizeof(gTestSaveBlock));
    gTestSaveBlock = saved;
    InfiniteRegions_Init();
    assert(InfiniteRegions_GetCurrentRegion() == INFINITE_REGIONS_REGION_JOHTO);
    assert(InfiniteRegions_IsRegionUnlocked(INFINITE_REGIONS_REGION_JOHTO));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_JOHTO, 3));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_PEWTER_BADGE));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_MUSEUM_REWARD));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_VIRIDIAN_FOREST_SIDE_EVENT));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_CASCADE_BADGE));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_CERULEAN_TM_REWARD));
    assert(InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, INFINITE_REGIONS_KANTO_EVENT_MT_MOON_RESEARCH));
    assert(InfiniteRegions_HasTrainerBeenFought(865));
    assert(InfiniteRegions_HasTrainerBeenFought(2043));

    /* Migrate a save created by regional schema version zero. */
    memset(&gTestSaveBlock, 0, sizeof(gTestSaveBlock));
    gTestSaveBlock.infiniteRegionsMagic = 0x4952;
    gTestSaveBlock.infiniteRegionsVersion = 1;
    memset(gTestSaveBlock.infiniteRegionsTrainerFlags, 0xFF, sizeof(gTestSaveBlock.infiniteRegionsTrainerFlags));
    gTestSaveBlock.infiniteRegionsCurrent = INFINITE_REGIONS_REGION_JOHTO;
    gTestSaveBlock.infiniteRegionsUnlockedMask = 3;
    InfiniteRegions_Init();
    assert(gTestSaveBlock.infiniteRegionsVersion == 2);
    for (u16 i = 0; i < sizeof(gTestSaveBlock.infiniteRegionsTrainerFlags); i++)
        assert(gTestSaveBlock.infiniteRegionsTrainerFlags[i] == 0);
    assert(InfiniteRegions_GetCurrentRegion() == INFINITE_REGIONS_REGION_JOHTO);
    assert(InfiniteRegions_IsRegionUnlocked(INFINITE_REGIONS_REGION_JOHTO));

    /* Invalid data is sanitized without touching unrelated Emerald fields. */
    gTestSaveBlock.infiniteRegionsCurrent = 99;
    gTestSaveBlock.infiniteRegionsUnlockedMask = 0xFF;
    InfiniteRegions_Init();
    assert(InfiniteRegions_GetCurrentRegion() == INFINITE_REGIONS_REGION_KANTO);
    assert(InfiniteRegions_GetUnlockedRegionMask() == 0xFF);

    assert(!InfiniteRegions_UnlockRegion(INFINITE_REGIONS_REGION_COUNT));
    assert(!InfiniteRegions_SetEventFlag(INFINITE_REGIONS_REGION_KANTO, 8));
    assert(!InfiniteRegions_GetEventFlag(INFINITE_REGIONS_REGION_KANTO, 8));

    assert(InfiniteRegions_UnlockRegion(INFINITE_REGIONS_REGION_HOENN));
    assert(InfiniteRegions_PrepareTravel(INFINITE_REGIONS_REGION_HOENN, 2, 7, 0, 4, 5));
    assert(InfiniteRegions_GetCurrentRegion() == INFINITE_REGIONS_REGION_HOENN);
    assert(sWarpGroup == 2 && sWarpMap == 7 && sWarpId == 0);
    assert(sWarpX == 4 && sWarpY == 5);

    /* Alola is a valid region ID but remains locked in this save. */
    gTestSaveBlock.infiniteRegionsUnlockedMask = (1 << INFINITE_REGIONS_REGION_KANTO)
                                                | (1 << INFINITE_REGIONS_REGION_HOENN);
    gTestSaveBlock.infiniteRegionsCurrent = INFINITE_REGIONS_REGION_HOENN;
    sWarpStarted = FALSE;
    assert(!InfiniteRegions_PrepareTravel(INFINITE_REGIONS_REGION_ALOLA, 4, 4, 0, 8, 9));
    assert(InfiniteRegions_GetCurrentRegion() == INFINITE_REGIONS_REGION_HOENN);
    assert(sWarpGroup == 2 && sWarpMap == 7 && sWarpId == 0);
    assert(sWarpX == 4 && sWarpY == 5);

    gSpecialVar_0x8004 = INFINITE_REGIONS_REGION_KANTO;
    sWarpStarted = FALSE;
    Special_InfiniteRegionsTravel();
    assert(sWarpStarted);
    assert(sWarpGroup == 2 && sWarpMap == 7 && sWarpId == -1);
    assert(sWarpX == 12 && sWarpY == 15);


    /* Starter identity is encoded in the existing eight-bit regional event byte. */
    memset(&gTestSaveBlock, 0, sizeof(gTestSaveBlock));
    InfiniteRegions_Init();
    Special_InfiniteRegionsKantoStarterBulbasaurChosen();
    assert(Special_InfiniteRegionsStarterChosenCheck() == TRUE);
    assert(Special_InfiniteRegionsKantoStarterBulbasaurCheck() == TRUE);
    assert(Special_InfiniteRegionsKantoStarterCharmanderCheck() == FALSE);
    assert(Special_InfiniteRegionsKantoStarterSquirtleCheck() == FALSE);

    memset(&gTestSaveBlock, 0, sizeof(gTestSaveBlock));
    InfiniteRegions_Init();
    Special_InfiniteRegionsKantoStarterCharmanderChosen();
    assert(Special_InfiniteRegionsStarterChosenCheck() == TRUE);
    assert(Special_InfiniteRegionsKantoStarterBulbasaurCheck() == FALSE);
    assert(Special_InfiniteRegionsKantoStarterCharmanderCheck() == TRUE);
    assert(Special_InfiniteRegionsKantoStarterSquirtleCheck() == FALSE);

    memset(&gTestSaveBlock, 0, sizeof(gTestSaveBlock));
    InfiniteRegions_Init();
    Special_InfiniteRegionsKantoStarterSquirtleChosen();
    assert(Special_InfiniteRegionsStarterChosenCheck() == TRUE);
    assert(Special_InfiniteRegionsKantoStarterBulbasaurCheck() == FALSE);
    assert(Special_InfiniteRegionsKantoStarterCharmanderCheck() == FALSE);
    assert(Special_InfiniteRegionsKantoStarterSquirtleCheck() == TRUE);

    /* The six bridge battles and four reserved story slots persist independently. */
    assert(!Special_InfiniteRegionsNuggetBridgeTrainersCheck());
    InfiniteRegions_SetTrainerDefeated(TRAINER_CALE_KANTO_ROUTE24);
    InfiniteRegions_SetTrainerDefeated(TRAINER_ALI_KANTO_ROUTE24);
    InfiniteRegions_SetTrainerDefeated(TRAINER_TIMMY_KANTO_ROUTE24);
    InfiniteRegions_SetTrainerDefeated(TRAINER_RELI_KANTO_ROUTE24);
    InfiniteRegions_SetTrainerDefeated(TRAINER_ETHAN_KANTO_ROUTE24);
    InfiniteRegions_SetTrainerDefeated(TRAINER_SHANE_KANTO_ROUTE24);
    assert(Special_InfiniteRegionsNuggetBridgeTrainersCheck());
    assert(!Special_InfiniteRegionsCeruleanRivalCheck());
    Special_InfiniteRegionsCeruleanRivalDefeated();
    assert(Special_InfiniteRegionsCeruleanRivalCheck());
    assert(!Special_InfiniteRegionsNuggetBridgeRewardCheck());
    Special_InfiniteRegionsNuggetBridgeRewardClaimed();
    assert(Special_InfiniteRegionsNuggetBridgeRewardCheck());
    assert(!Special_InfiniteRegionsBillRescuedCheck());
    Special_InfiniteRegionsBillRescued();
    assert(Special_InfiniteRegionsBillRescuedCheck());
    assert(!Special_InfiniteRegionsSSTicketClaimedCheck());
    Special_InfiniteRegionsSSTicketClaimed();
    assert(Special_InfiniteRegionsSSTicketClaimedCheck());
    assert(TRAINER_SHANE_KANTO_ROUTE24 < INFINITE_REGIONS_TRAINER_FLAG_CERULEAN_RIVAL_DEFEATED);

    puts("Infinite Regions SaveBlock3 migration/persistence/travel C harness: PASS");
    return 0;
}
