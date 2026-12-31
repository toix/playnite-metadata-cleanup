# Playnite

Facts about Playnite as used by this library. "Code" means Playnite's source on GitHub (`JosefNemec/Playnite`); "seen" means observed in this library.

## Library files

- `%AppData%\Playnite\library\*.db`: one LiteDB 4 database per collection (`games.db`, `tags.db`, `features.db`, `genres.db`, `ageratings.db`, `categories.db` …). Read copies with LiteDB 4.1.4 (`reader/`).
- Playnite locks the files while it runs. Close it fully, tray icon included; a leftover `Playnite.BrowserProcess.exe` holds no library file (seen).
- A game refers to values by ID (`TagIds`, `FeatureIds`, …). No two tags share a name, not even in different letter case (seen; other collections unchecked).
- Bulk actions of Metadata Utilities do not change a game's `Modified` date (seen), so `Modified` cannot tell whether a run reached a game.

## Metadata download

- For each field and each game, Playnite tries the sources in the order set in the "Metadatenimport" dialog and takes the first one that returns valid data; a source without data for that game is skipped (`MetadataDownloader.ProcessField()`, code). Sources are never mixed within a field.
- Field sources in this library: Genre IGDB, RAWG; Features IGDB, Steam Store, PCGamingWiki; Schlagwörter (tags) Steam Store, Steam Tags, RAWG.
- With IGDB first for features, only 8 of 460 Steam games carried Steam Store features (seen): IGDB almost always has data. Keep IGDB first anyway: it delivers the same names for every store, while Steam Store first would give Steam games Steam's names and the rest IGDB's.
- Steam Store tags reach non-Steam games too: the tag Local Co-Op sits on 13 % of Steam games and 11 % of others (seen).
- Steam Store delivers English tag names (8964 English against 328 German spellings in the full import of 2026-12-31, seen). Older imports in the library brought Steam's German names (Sidescroller, Point-&-Click, Survival-Horror …).
- A bulk import only changes games for which a source returns something new; in the full tag import, 724 of 1335 games changed and 611 did not (seen). Metadata Utilities then runs only on the changed games.

## Hidden games

The filter **Ausgeblendet** shows only hidden games. Ctrl+A in the normal view selects only visible games, so every bulk run needs a second pass with "Ausgeblendet" ticked.

## Filters

- Values of different fields combine with "and" (Genre Racing plus tag Local Multiplayer gives 26 games, seen).
- A typed text in a field's filter matches every value containing it: "Local" in Schlagwort matches Local Multiplayer, Local Co-Op and 4 Player Local.
- The disk icon next to the preset dropdown saves the current filter as a preset.
- "Entspricht allen Filtern" likely makes a game match all selected values of a field instead of any one; unverified.
