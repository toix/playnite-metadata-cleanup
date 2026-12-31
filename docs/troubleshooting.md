# Troubleshooting

Every problem met in this library, with cause and solution. Background: [Metadata Utilities](metadata-utilities.md), [Playnite](playnite.md), [Workflow](workflow.md).

## Rules and values

| Problem | Cause | Solution |
|---|---|---|
| A genre literally named "Genre" on 283 games | A merge rule had the target name "Genre" | Target "Simulator", with "Genre" among the sources |
| A tag such as "4 Player Local" vanishes after every update | A rule lists it as a source, so every merge removes it | Take it out of the rule; reimport tags to get it back |
| A spelling stays although the rule lists it ("Sci-fi" against "Sci-Fi", "humor" against "Humor") | Rules match case-sensitively | Add every spelling as its own source; the check lists values that differ from a rule name only in case |
| A reimport brings English names next to old German ones (Side Scroller and Sidescroller) | The source switched language; older imports delivered Steam's German names | Target = the spelling the current source delivers; keep the old spelling as a source |
| A rule renames many games for nothing | A rule with only one spelling in use is a pure rename | Only write rules with two or more spellings in use; target = the source's own name |
| The rule order or a rule chain gives odd results | The add-on runs each rule once, alphabetically, without following a target into another rule | No value may be a source in one rule and a target in another; the `apply_*.py` checks refuse it |
| Merging tags into features (or genre into tag) breaks after a source change | A cross-type merge moves the value out of its field | Merge only within a type; copy across with a conditional action if ever needed |
| A broad filter misses games that only carry a narrower tag (Turn-Based Combat without Turn-based) | The tags are not synonyms, so a merge would lose the narrow filter | Conditional action "narrow tag adds broad tag" |
| Unclear whether two tags are synonyms | Overlap alone can't tell: subgenres overlap their parent | List the games where the tags disagree; look up SteamDB or Steam250 definitions ([Rules and filters](rules-and-filters.md) → Deciding) |
| Games with the RAWG fallback genres Action, Casual or Massively Multiplayer | IGDB had no match, so RAWG filled the genre | The three are on the unwanted list; the games keep their other genres |

## Runs

| Problem | Cause | Solution |
|---|---|---|
| New rules or actions don't reach existing games | They only run on games that get updated | One "Aufräumen" run on all games ([Workflow](workflow.md) → 5) |
| After an import, some games still carry old values | The import changes only games with new data (724 of 1335); the add-on runs only on those | One "Aufräumen" run after each import |
| Hidden games keep old values | Ctrl+A in the normal view selects only visible games | Second pass with the filter "Ausgeblendet" ticked |
| No menu entry runs all conditional actions | The add-on lists each action by name under "Bedingte Aktionen" | Use the "Aufräumen" run, which runs all of them |
| Four menu runs per pass are too much work | Merge, remove and each action are separate entries | Assign the category "Aufräumen" (on the unwanted list): one dialog runs everything and removes the category again |
| A "remove unwanted" run left 76 visible games untouched; a second run cleaned them | Unknown; the selection may not have held those games. Unverified | Run again, then check |
| A few merge sources survive a run (14 leftovers in the check of 2026-12-31, 9 of them on games that already have the target) | Unknown; `MergeRule.Merge()` shows no reason. Unverified | Run "Aufräumen" or "Metadaten zusammenführen" again on all games, then check; leave single stubborn cases |
| A dialog lists deleted "nicht verwendete Metadatenelemente" | After merging, the add-on deletes sources no game uses any more | Harmless; imports create the values again when a source delivers them. The deleted DuplicateHider helper tags ([DH] Aufgedeckt, Hoch, Niedrig) are expected to come back when DuplicateHider needs them (unverified) |

## Config and install

| Problem | Cause | Solution |
|---|---|---|
| Changes to `config.json` disappear | Playnite was running; the add-on writes its settings back | Install only with Playnite closed; `install-config.sh` refuses otherwise |
| `install-config.sh` says the live config changed, although nothing was edited | The add-on rewrote the file in its own formatting, without empty fields | The script compares JSON content; if it still differs, copy the live file to `tmp/merge-config.installed.json`, review the difference and rebuild `tmp/merge-config.new.json` from it |
| The format of conditional actions or the unwanted list is unknown | The add-on documents neither | Taken from the decompiled classes; see [Metadata Utilities](metadata-utilities.md) → Config file |
| The settings list "Werte zum Zusammenführen" is empty | It shows values only for the selected rule | Click a rule |
| Copying the library fails or gives an old state | Playnite locks its `.db` files while it runs | Close Playnite fully, tray icon included; `tasklist.exe` must show no `Playnite.DesktopApp.exe` |
| `dotnet` in Docker fails with "'NuGet-Migrations'" | The SDK container needs root for its first-run setup | Run the container as root and `chown` the output afterwards |
| ILSpy (`ilspycmd`) won't install or start | The newest version needs a newer SDK; 8.2.0.7535 targets .NET 6 | `dotnet tool install -g ilspycmd --version 8.2.0.7535` with `DOTNET_ROLL_FORWARD=Major` |

## Library

| Problem | Cause | Solution |
|---|---|---|
| Entries that are no games (fonts, film, tools, DLC, demos) | Store libraries import everything you own | Delete with "add to import exclusion list", or hide; keep tools you use (DSX stays on purpose). Candidates still in the library: SteamVR, The Witcher 3 REDkit, GizmoVR Video Player, OVR Advanced Settings, The Gamers: Director's Cut, RACE 07 - Formula RaceRoom Add-On |
| A game gets no metadata at all | Its title doesn't match any source ("Baldur's Gate: Die Saga", "Call of Duty: Black Ops II - Zombies") | Rename it to the store title and download metadata for that game only |
| A tag filter shows a game without that play mode | Steam tags are user votes and can come from console versions | Check single games before relying on them; no rule fixes this |
