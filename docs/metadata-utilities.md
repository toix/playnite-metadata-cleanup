# Metadata Utilities

Facts about the Playnite add-on Metadata Utilities 1.9.0 (`Extensions/MetadataUtilities_485ab5f0-bfb1-4c17-93cc-20d8338673be/extension.yaml`). Behavior marked "code" comes from the decompiled `MetadataUtilities.dll` in `tmp/decompiled/`; "seen" means observed in this library.

To re-create the decompiled classes, copy the add-on's DLLs to `tmp/addon/` and run `ilspycmd -t <class> tmp/addon/MetadataUtilities.dll`. Use ILSpy's `ilspycmd` 8.2.0.7535 in the .NET 8 SDK container with `DOTNET_ROLL_FORWARD=Major`; newer versions need a newer SDK.

## Config file

`%AppData%\Playnite\ExtensionsData\485ab5f0-bfb1-4c17-93cc-20d8338673be\config.json`. The add-on reads it when Playnite starts and writes it back after each automatic run and on settings save (`MetadataUtilities.Games_ItemUpdated()` calls `SavePluginSettings`), in its own formatting and without empty (`null`) fields. Compare versions by JSON content, never by bytes. A file written while Playnite runs gets overwritten.

Type codes (`KNARZhelper.MetadataCommon.Enum.FieldType`, code):

| Code | Type | Code | Type |
|---:|---|---:|---|
| 0 | Category | 5 | Age rating |
| 1 | Feature | 6 | Developer |
| 2 | Genre | 7 | Platform |
| 3 | Series | 8 | Publisher |
| 4 | Tag | 12 | Region |

### Merge rules

```json
{"SourceObjects": [{"Type": 4, "Name": "Roguelite"}, {"Type": 4, "Name": "Roguelike"}], "Type": 4, "Name": "Roguelike"}
```

The target (`Type`, `Name`) may also appear among the sources. Target and sources may differ in type; this project never mixes types (see [Rules and filters](rules-and-filters.md)).

### Unwanted list

`UnwantedItems`: a list of `{"Type": 4, "Name": "Steam Cloud"}`, the same shape as rule sources. Categories work too (`Type` 0, seen with "Aufräumen").

### Conditional actions

`ConditionalActions`, one object per action (`MetadataUtilities.Models.ConditionalAction`, code; this shape loads and shows in the settings tab, seen):

```json
{
  "Name": "War tag from Military", "SortNo": 5, "Enabled": true, "Type": 1,
  "CanBeExecutedManually": true, "ExecuteOnNewBeforeMetadata": false, "IgnoreConditionOnManual": false,
  "Conditions": [{"Comparator": 0, "ConditionPropertyType": 0, "Type": 4, "Name": "Military"}],
  "Actions": [{"ActionType": 0, "DateValue": "0001-01-01T00:00:00", "IntValue": 0, "UlongValue": 0, "Type": 4, "Name": "War"}],
  "FalseActions": []
}
```

- `Type` (logic, `LogicType`): 0 all conditions, 1 at least one, 2 not all, 3 none, 4 at least two.
- `Comparator` (`ComparatorType`): 0 contains, 1 does not contain, 2 is empty, 3 is not empty, 7 equals, 8 does not equal. On a list field, contains and equals both mean "the game has this value" (`Condition.IsTrueItemList()`).
- `ActionType`: 0 add, 1 remove, 2 clear field, 3 set.
- An action adds **all** its `Actions` when its conditions are met, so each condition-to-value pair needs its own action.
- `ExecuteOnNewBeforeMetadata: false` runs the action after every game update (see Automatic runs); `true` runs it only for new games before their first metadata download (`ExecuteConditionalActionsAction.Execute()`).

## Automatic runs

`MetadataUtilities.Games_ItemUpdated()` (code) handles **every** game update, not only metadata downloads:
- conditional actions run for every updated game;
- remove unwanted and merge run when the update changed age ratings, categories, features, genres, series or tags;
- updates made by the add-on itself are skipped (`ControlCenter.IsUpdating`), so its own changes start no second run.

Order per game (`AfterGameUpdateAction.Execute()`, code): remove unwanted, then merge, then conditional actions. The settings `RemoveUnwantedOnMetadataUpdate` and `MergeMetadataOnMetadataUpdate` switch the first two; conditional actions have no such switch.

So any bulk change to a list field runs everything on the selected games: assigning the category "Aufräumen", which sits on the unwanted list, starts the run and is removed by it (seen).

## Manual runs

The add-on has no main-menu entry for these; all sit in the game context menu under **Metadata Utilities** and work on the selected games (`GetGameMenuItems`, code):
- **Metadaten zusammenführen**: all merge rules
- **Unerwünschte Metadaten entfernen**: the unwanted list
- **Bedingte Aktionen** → one entry per action with "Kann manuell ausgeführt werden"; there is no entry that runs all actions

## How merging and removing work

- **Merge** (`MergeRule.Merge()`, code): removes each source from the game by its ID and adds the target only if at least one source was removed. Before a run, each source ID is looked up again by name (`MergeAction.Prepare()` → `RefreshId()`); a name that matches no value is skipped without a message.
- **Case:** names match case-sensitively. "Sci-fi" stayed on 330 games and "humor" on 1 although "Sci-Fi" and "Humor" were sources (seen).
- **No chains:** rules run once per run, alphabetically, not recursively (add-on wiki, Merge Rules page). A value that is a source in one rule and a target in another gives unpredictable results.
- **Unused values:** after a merge, sources that no game uses any more are deleted from the database (`MergeAction.FollowUp()`), and a dialog lists them ("Folgende nicht verwendete Metadatenelemente wurden entfernt"). After a removal, unwanted values no game uses are deleted too (`RemoveUnwantedAction.FollowUp()`). The next import creates them again when a source delivers them.
- **Remove unwanted** looks up the IDs of the listed values once per session and does not refresh them (`RemoveUnwantedAction.Prepare()` uses `Id`, code). Whether a stale ID ever skips a value is unverified.
- **Target already on the game:** merge sources that survive a run sit mostly on games that already carry the target: 9 of 14 leftovers in the check of 2026-12-31, and "world-war-2" and "historical events" through several runs (seen). The code (`MergeRule.Merge()`) shows no reason for it; the cause is unverified. A further "Aufräumen" run removed them: all 14 and both stubborn values (seen).

## Settings screen

Add-ons → Erweiterungseinstellungen → Allgemein → Metadata Utilities, tabs "Zusammenführen" (merge rules), "Bedingte Aktionen", "Unerwünschte entfernen". The right-hand list "Werte zum Zusammenführen" fills only after a rule is selected.
