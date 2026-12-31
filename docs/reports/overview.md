# Playnite metadata cleanup: overview

As of 2026-12-31. Goal: consistent filters for genres, tags and features, with as few rules as possible, that keep working when metadata is downloaded again.

## Status

| | Step |
|---|---|
| ✅ | Config installed: 132 merge rules, 290 unwanted values, 3 conditional actions (co-op features → tags) |
| ✅ | Full tag import, then merge, remove unwanted and the 3 actions run once on all games, hidden included |
| ✅ | Final check: no rule source and no unwanted value left on any game; every game with co-op data has its tags |
| ✅ | Result: 23 genres, 398 tags, 46 features, PEGI only |
| ⏳ | Optional: remove non-games and Fallout: New Vegas DLC, rename 3 titles (see the final check in chat) |

Every later metadata download merges, removes and runs the actions on its own. Rules match names **case-sensitively** (seen with "Sci-fi" and "humor"), so a new spelling needs its own rule entry.

## How the cleanup works

```mermaid
flowchart LR
    subgraph Sources
        IGDB
        RAWG
        Steam["Steam Store"]
        PCGW["PCGamingWiki"]
        Coop["Co-op add-on"]
    end
    subgraph Fields["Playnite fields"]
        G[Genres]
        T[Tags]
        F[Features]
    end
    IGDB --> G
    RAWG --> G
    Steam --> T
    RAWG --> T
    IGDB --> F
    Steam --> F
    PCGW --> F
    Coop --> F
    G & T & F --> M["Merge rules<br/>same type only"]
    M --> R["Remove unwanted"]
    R --> Filter["Clean filters"]
```

Both steps run again on every metadata download (`MergeMetadataOnMetadataUpdate`, `RemoveUnwantedOnMetadataUpdate`), so a reimport lands on the same names.

## Before and after

Values in use (on at least one game). The bar shows each step relative to the largest value in its row.

| Type | First copy | Now (after first merge) | After new config |
|---|---|---|---|
| Genres | ██████████████████████████████ 43 | ████████████████████████ 34 | ████████████████ 23 |
| Tags | ██████████████████████████████ 650 | ██████████████████████████ 562 | ██████████████████ 396 |
| Features | █████████████████████ 56 | ██████████████████████████████ 79 | ███████████████████ 50 |

Features grew between the copies because the co-op add-on added values such as "Local Co-Op: 2 Players" and "Co-Op Extras: …".

## What the new config holds

| Type | Merge rules | Values merged | Removed as unwanted |
|---|---:|---:|---:|
| Tag | 100 | 148 | 149 |
| Feature | 14 | 33 | 59 |
| Genre | 12 | 27 | 12 |
| Age rating | – | – | 25 (all except PEGI) |
| Platform | – | – | 16 |
| Developer, publisher, series | 5 | 10 | – |
| **Total** | **131** | **243** | **261** |

## Play-mode filters

Tags and features never merge into each other, so the same filter exists in both under the same name.

| Filter | Tag | Feature | Games (tag / feature) |
|---|---|---|---|
| 🎮🎮 Local play, split screen or not | Local Multiplayer | Local Multiplayer | 143 / 65 |
| 🤝 Local co-op | Local Co-Op | Local Co-Op, Local Co-Op: *N* Players | 148 / 0 + per player count |
| 👥 3+ players locally | 4 Player Local | Local Multiplayer: 2-4, Local Co-Op: 3-8 Players | 0 / 2 + per player count |
| 🤝 Co-op against the game | Co-op | Co-Operative | 398 / 415 |
| 📖 Co-op campaign | Co-op Campaign | Co-Op Extras: Co-Op Campaign | 34 / 219 |
| ⚔️ Versus | Player versus Player (PvP) | Player versus Player (PvP) | 111 / 3 |

- **4 Player Local** should come back with the next Steam tag download, now that no rule merges it away (unverified).
- For all local games, select Local Multiplayer **and** Local Co-Op: 47 games carry only Local Co-Op.

## Genres after the cleanup

| Genre | Games |
|---|---|
| Adventure | ██████████████████████████████ 752 |
| Indie | ██████████████████████ 558 |
| Role-playing (RPG) | ████████████████ 407 |
| Strategy | ███████████████ 387 |
| Shooter | █████████████ 337 |
| Simulator | ███████████ 283 |
| Puzzle | ███████████ 282 |
| Platform | ███████ 186 |
| Arcade | █████ 117 |
| Turn-based strategy (TBS) | ████ 107 |
| Real Time Strategy (RTS) | ████ 100 |
| Racing | ████ 90 |
| Tactical | ████ 89 |
| Hack and slash/Beat 'em up | ███ 76 |
| Point-and-click | ███ 67 |
| Sport | ███ 63 |
| Card & Board Game | █ 31 |
| Fighting | █ 30 |
| Music | █ 20 |
| Quiz/Trivia | ▏ 5 |
| Visual novel | ▏ 5 |
| Pinball | ▏ 4 |
| MOBA (Multiplayer Online Battle Arena) | ▏ 3 |
| ~~Action~~, ~~Casual~~, ~~Massively Multiplayer~~, ~~Werkzeuge~~ | removed: RAWG fallbacks and tools |

## Reimport instead of hand work

| Hand work | Replaced by |
|---|---|
| Fix 18 games with RAWG fallback genres | Genres Action, Casual, Massively Multiplayer, Werkzeuge on the unwanted list. Every game keeps its other genres, except GizmoVR Video Player and OVR Advanced Settings (VR tools, not games) and Medal of Honor(TM) Multiplayer |
| Add "Local Multiplayer" with F3 to games whose local play is only in their tags | Filter local play by **tag** instead (see the table below) |
| Bring back "4 Player Local" | Optional: reimport **tags only** (Steam Store is first already) |

**Keep IGDB first for features.** Every source already reaches Steam and non-Steam games at about the same rate (IGDB Co-Operative 30 % / 33 %, co-op add-on local co-op 11 % / 12 %, Steam tag Local Co-Op 13 % / 11 %). Steam Store first would give Steam games Steam's names and the rest IGDB's, so filters would split by store. Playnite takes each field from the first source in the list that has data (`MetadataDownloader.ProcessField()`).

| Filter, same for every store | Use | Games |
|---|---|---:|
| Local play | tag Local Multiplayer | 143 |
| Local co-op | tag Local Co-Op, or feature Local Co-Op: *N* Players | 148 / 131 |
| 3+ players locally | feature Local Co-Op: 3–8 Players (co-op only) | 57 |
| Co-op campaign | feature Co-Op Extras: Co-Op Campaign | 219 |
| Co-op in general | feature Co-Operative | 415 |
| Versus | tag Player versus Player (PvP) | 111 |

## Naming rules

| Rule | Example |
|---|---|
| Target = primary source's name | Genre: IGDB's "Simulator"; tag: Steam's "Side Scroller" |
| Abbreviation and full name together | "Real Time Strategy (RTS)", "Science Fiction (Sci-Fi)" |
| Same meaning, one value; two facts stay one value | "Co-op Campaign" stays, not Co-op + Campaign |
| Bigger value wins | Mods (1) → Workshop (4) |
| Same type only | Tag "Simulation" never merges into genre "Simulator" |
| No chains | No value is a target in one rule and a source in another |

## Decisions still open

| Question | Options |
|---|---|
| Feature Co-Op Extras: Splitscreen (29): merge into Local Co-Op? | target "Local Co-Op" (search "local" works) / target "Co-Op Extras: Splitscreen" (bigger count) / no merge |
| [GOG] Game with issues: on 95 games now, on 4 in the first copy | remove / keep; cause unknown |
| [Kontrollen] Multiple select (3), city, collection, fire (3 each) | remove / keep |

## Files

| File | Holds |
|---|---|
| `merge-config.new.json` | Config to copy into Playnite |
| `rules.txt` | Every merge rule with reason |
| `apply_decisions.py` | The latest merges and unwanted values, with checks |
| `exclude-candidates.md` | All removal candidates by group |
| `vorschlaege.md` | First proposal, with reasons per rule |
| `before-merge/` | Library and config before the first merge |
