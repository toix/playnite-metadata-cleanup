# Playnite: merge rules

Data: copies of `genres.db`, `tags.db`, `features.db`, `games.db` and the Metadata Utilities `config.json` (here `merge-config.json`), taken 2026-12-31 with Playnite closed. 1364 games.

## How the rules are built

- **Each type stays apart.** Genres merge only into genres, tags into tags, features into features, so changing a source and reimporting still works. The play-mode filters below exist in tags and in features under the same names.
- **Same meaning is one value.** A value that holds two facts stays its own value when a source uses it (Local Co-Op, Co-op Campaign, 4 Player Local).
- **Targets use the primary source's name**: IGDB for genres, Steam's English name for tags (checked against Steam's tag lists in `steam/`), IGDB for features. Where an abbreviation and its full name both occur, the target holds both, e.g. "Real Time Strategy (RTS)" or "Science Fiction (Sci-Fi)", so a search for either finds it.
- **Ready for later imports.** Rules also hold source spellings no game carries right now (count 0), when a current source used them before: Steam's German names, Steam Store and PCGamingWiki feature names. Metadata Utilities runs the rules on every metadata update (`MergeMetadataOnMetadataUpdate: true`), so these spellings get merged again on the next import too.
- **No chains.** The add-on's wiki says rules run once per update, in alphabetical order, and not recursively. So no value is a source in one rule and a target in another; `build.py` checks this.
- **No rename that only changes case** (Sci-fi vs Sci-Fi, combat vs Combat). It's unverified whether Playnite tells such names apart, and only one of the spellings is in use.

## Play-mode filters

| Filter | Tag | Feature | Games now (tag / feature) |
|---|---|---|---|
| Local play on one PC, split screen or not | Local Multiplayer | Local Multiplayer | 143 / 65 |
| Local co-op | Local Co-Op | Local Co-Op | 148 / 0 |
| More than 2 players locally | 4 Player Local | Local Multiplayer: 2-4 | 0 / 2 |
| Co-op against the game, any mode | Co-op | Co-Operative | 398 / 415 |
| Co-op campaign | Co-op Campaign | none, no feature source has it | 34 / – |
| Versus | Player versus Player (PvP) | Player versus Player (PvP) | 112 / 4 |

- For every local game, select both Local Multiplayer and Local Co-Op: 47 games carry only Local Co-Op.
- **4 Player Local** is on 0 games because the saved "Split Screen" rule merges it away on every update. The new rules leave it alone. The next Steam tag download should bring it back (unverified).
- Feature Local Co-Op and the feature versus values come only from Steam Store and PCGamingWiki. Playnite fills features from IGDB first, so those two sources show up on very few games so far.

## 1. Saved rules to change

| Games | Type | Target | Values (games each) | Reason |
|---:|---|---|---|---|
| 283 | Genre | Simulator | Genre (283), Simulation (0), Simulationen (0), City-Building (0), City building / construction simulation (0), Managerial / business simulation (0) | Saved target is literally "Genre"; 283 games carry that genre |
| 107 | Genre | Turn-based strategy (TBS) | Turn-Based Strategy (107), Turn-based tactics (TBT) (0) | Saved target "Turn-Based Strategy" is no source name; IGDB's carries the abbreviation |
| 84 | Tag | Local Multiplayer | Split Screen (84), Shared/Split Screen PvP (0), Geteilter Bildschirm (0), Lokaler Multiplayer (0) | Saved rule targets "Split Screen" and swallows 4 Player Local and Shared/Split Screen Co-op on every update. Local play needs no split screen |
| 3 | Tag | Strategy | Strategie (3), Stratégie (0) | Saved target is the German "Strategie" |
| 2 | Genre | Sport | Sports (2) | Agreed, not saved |
| 0 | Genre | Role-playing (RPG) | RPG (0), Role Playing (0), Rollenspiel (0) | Saved rule also merges RPG elements, which belongs on the Remove unwanted list |
| 0 | Tag | Local Co-Op | Shared/Split Screen Co-op (0), Lokaler Coop (0) | Agreed; saved rule merged Shared/Split Screen Co-op into Split Screen |

Also: **RPG elements** comes out of the RPG rule and goes on the "Remove unwanted" list. **Real-time tactics (RTT)** still merges into Real Time Strategy (RTS), and **Turn-based tactics (TBT)** into Turn-based strategy (TBS), as you saved them. Both fold tactics into strategy, while "Keep separate" keeps Tactical apart: your call.

## 2. New rules

"Games" counts the games that carry at least one of the values, so the number of games the rule changes. Rows with 0 only guard later imports.

| Games | Type | Target | Values (games each) | Reason |
|---:|---|---|---|---|
| 380 | Tag | Role-playing (RPG) | RPG (374), role-playing (8), Rollenspiel (1) | Same name as the IGDB genre; RAWG spelling, German |
| 340 | Tag | Science Fiction (Sci-Fi) | Sci-Fi (332), Science Fiction (3), [Themen] Sci-fi (5) | Abbreviation plus full name; Sci-Fi is Steam's German spelling |
| 112 | Tag | Player versus Player (PvP) | PvP (110), Online PvP (4), LAN PvP (0), versus (0) | Versus filter; same as Online Co-Op → Co-op |
| 97 | Tag | Point & Click | Point-&-Click (97), Point-and-click (0) | Steam's English name; Point-&-Click is its German one |
| 91 | Tag | Side Scroller | Sidescroller (91) | Steam's English name; the other is its German one |
| 86 | Tag | Real Time Strategy (RTS) | RTS (86), Echtzeitstrategie (0) | Same name as the IGDB genre; Echtzeitstrategie is Steam's German name |
| 67 | Tag | Survival Horror | Survival-Horror (67) | Steam's English name; the other is its German one |
| 65 | Feature | Local Multiplayer | Split Screen (65), Shared/Split Screen (0), Shared/Split Screen Pvp (0), Local Multiplayer: 2 (0), Local Multiplayer: Versus (0), Offline Versus Multiplayer (0) | Local filter, same name as the tag; local play needs no split screen |
| 48 | Tag | Action Roguelike | Action-Roguelike (48) | Steam's English name; the other is its German one |
| 40 | Tag | Free to Play | Free-to-play (40) | Steam's English name |
| 31 | Tag | Souls-like | Soulslike (31) | Steam's English name; the other is its German one |
| 24 | Tag | Twin Stick Shooter | Twin-Stick-Shooter (24) | Steam's English name; the other is its German one |
| 22 | Tag | Massively Multiplayer (MMO) | Massively Multiplayer (22), MMO (0) | Abbreviation plus full name; MMO is Steam's German name |
| 21 | Tag | Level Editor | Level-Editor (19), Includes level editor (2) | Steam's English name; Level-Editor is its German one |
| 18 | Tag | Quick-Time Events | Quick-Time-Events (18) | Steam's English name; the other is its German one |
| 9 | Tag | Real-time | Echtzeit (3), [Pacing] Real-time (6) | Steam's German name, GOG prefix |
| 7 | Tag | Classic | Klassisch (7) | German; all seven are older games or "Classic" editions |
| 6 | Tag | First-person | [Perspektiven] First-person (6) | GOG prefix |
| 5 | Tag | Atmospheric | Atmosphärisch (5) | Steam's German name |
| 5 | Tag | Top-Down | [Perspektiven] Top-down view (1), [Perspektiven] Bird's-eye view (4) | GOG prefix; bird's-eye is top-down |
| 5 | Tag | Direct control | [Kontrollen] Direct control (5) | GOG prefix |
| 5 | Feature | Co-Operative | Co-Op (3), Koop (2), Online Co-Op (2), Online Co-Op Multiplayer (0), Online Multiplayer: Co-op (0), LAN Multiplayer: Co-op (0) | Co-op filter; IGDB's name; same as Online Co-Op → Co-op for tags |
| 4 | Tag | Multiplayer | Online multiplayer (4) | All four games already carry Multiplayer |
| 4 | Tag | Science | Wissenschaft (4) | Steam's German name |
| 4 | Tag | Isometric | Isometrisch (2), [Perspektiven] Isometric (2) | Steam's German name, GOG prefix |
| 4 | Tag | Point and select | [Kontrollen] Point and select (4) | GOG prefix |
| 4 | Feature | Player versus Player (PvP) | Pvp (4), Online-Pvp (4), Online Versus Multiplayer (0), Online Multiplayer: Versus (0), LAN Multiplayer: Versus (0) | Versus filter, same name as the tag |
| 3 | Genre | Racing | Racing / Driving (2), Rennspiele (1) | MobyGames name, German |
| 3 | Genre | MOBA (Multiplayer Online Battle Arena) | MOBA (3) | Abbreviation plus full name, both in the library already |
| 3 | Tag | Historical | Historisch (0), [Themen] Historical (1), historical events (1), history (1) | Steam's German name, GOG prefix, RAWG spellings |
| 3 | Tag | Magic | Magie (3) | Steam's German name |
| 3 | Tag | Third Person | [Perspektiven] Third-person (2), 3rd-Person Perspective (1) | GOG prefix, MobyGames name |
| 3 | Tag | Fantasy | [Themen] Fantasy (3) | GOG prefix |
| 3 | Tag | Horror | [Themen] Horror (3) | GOG prefix |
| 3 | Tag | Assassins | Assassin (3) | Steam has only Assassins |
| 3 | Tag | Football (Soccer) | Football (3), Soccer (3) | Both only on FIFA 17 and FIFA 19 |
| 3 | Feature | Single Player | Einzelspieler (3) | German |
| 2 | Genre | Platform | Platformer (2) | RAWG name for IGDB's Platform |
| 2 | Tag | Space | Weltraum (0), [Themen] Space (2) | Steam's German name, GOG prefix |
| 2 | Tag | Adventure | Abenteuer (2) | Steam's German name |
| 2 | Tag | Puzzle | Rätsel (1), puzzles (1) | Steam's German name, plural |
| 2 | Tag | Open World | Offene Spielwelt (2) | German |
| 2 | Tag | Stealth | Schleichen (2) | German |
| 2 | Tag | Realistic | [Kunst Stil] Realistic (2) | GOG prefix |
| 2 | Tag | World War II | ww2 (1), wwii (1), world-war-2 (1), world-war-two (1), second-world-war (1), [Themen] World War II (1) | RAWG spellings, GOG prefix |
| 2 | Tag | Exploration | explore (2) | RAWG word |
| 2 | Tag | Procedural Generation | Games with randomly generated environments (2) | MobyGames name |
| 2 | Tag | Submarine | Setting: Military Submarine / U-Boat (2) | MobyGames name |
| 2 | Feature | Multiplayer | Mehrspieler (2), Online Multiplayer (0) | German; generic online multiplayer |
| 2 | Feature | Ray Tracing | Video: Ray tracing (2) | PCGamingWiki prefix |
| 1 | Genre | Adventure | Abenteuer (1) | German |
| 1 | Genre | Card & Board Game | Card (1) | RAWG name |
| 1 | Tag | Turn-based | Rundenbasiert (0), [Pacing] Turn-based (1) | Steam's German name, GOG prefix |
| 1 | Tag | Board Game | Brettspiel (1) | Steam's German name |
| 1 | Tag | Dark | Düster (1) | Steam's German name |
| 1 | Tag | Comedy | Humor (1) | Steam's German name for Comedy |
| 1 | Tag | Logic | Logik (1) | Steam's German name |
| 1 | Tag | Puzzle Platformer | Rätsel-Plattformer (1) | Steam's German name |
| 1 | Tag | Great Soundtrack | Toller Soundtrack (1) | German |
| 1 | Tag | Choices Matter | Entscheidungen Zählen (1) | German |
| 1 | Tag | Difficult | Schwierig (1) | German |
| 1 | Tag | Survival | Überleben (1) | German |
| 1 | Tag | Cyberpunk | [Themen] Cyberpunk (1) | GOG prefix |
| 1 | Tag | Cartoon | [Kunst Stil] Cartoon (1) | GOG prefix |
| 1 | Tag | Stylized | [Kunst Stil] Stylized (1) | GOG prefix |
| 1 | Tag | World War I | ww1 (1) | RAWG spelling |
| 1 | Tag | Tanks | Tank (1) | Singular |
| 1 | Tag | Spaceships | spaceship (1) | Singular |
| 1 | Tag | Horses | horse (1) | Singular |
| 1 | Tag | Noir | noire (1) | RAWG spelling |
| 1 | Tag | Offroad | Off-roading (1) | Same meaning |
| 1 | Tag | Sokoban | Soko-Ban / Sokoban variants (1) | MobyGames name |
| 1 | Tag | Trading Card Game | collectible-card-game (1) | RAWG spelling |
| 1 | Tag | Dragons | Fantasy creatures: Dragons (1) | MobyGames prefix |
| 1 | Tag | Gambling | Gameplay feature: Gambling (1) | MobyGames prefix |
| 1 | Tag | Female Protagonist | Protagonist: Female (1) | MobyGames name |
| 1 | Feature | Massively Multiplayer Online (MMO) | MMO (1) | Abbreviation |
| 1 | Feature | Full Controller Support | Volle Controllerunterstützung (1) | German |
| 1 | Feature | Cloud Saves | Cloud-Speicherstände (1) | German |
| 1 | Feature | Family Sharing | Familienbibliothek (1) | German |
| 0 | Tag | Singleplayer | Einzelspieler (0) | Steam's German name |
| 0 | Tag | Looter Shooter | Looter-Shooter (0) | Steam's German name |
| 0 | Tag | Pixel Graphics | Pixel-Art (0) | Steam's German name |
| 0 | Tag | Escape Room | Escape Game (0) | Steam's German name |
| 0 | Tag | Base Building | Basenbau (0) | Steam's German name |
| 0 | Tag | Family Friendly | Familienfreundlich (0) | Steam's German name |
| 0 | Tag | Cooking | Kochen (0) | Steam's German name |
| 0 | Tag | War | Krieg (0) | Steam's German name |
| 0 | Tag | Nudity | Nacktheit (0) | Steam's German name |
| 0 | Tag | Post-apocalyptic | Postapokalyptisch (0) | Steam's German name |
| 0 | Tag | Vampires | Vampire (0) | Steam's German name |
| 0 | Feature | Local Co-Op | Shared/Split Screen Co-Op (0), Local Multiplayer: Co-op (0), Offline Co-Op Multiplayer (0) | Same as the tag rule |
| 0 | Feature | Cross-Platform Multiplayer | Plattformübergreifender Mehrspieler (0) | Steam's German name |
| 0 | Feature | Partial Controller Support | Teilweise Controllerunterstützung (0) | German |
| 0 | Feature | Achievements | -Errungenschaften (0) | German |
| 0 | Feature | Leaderboards | -Bestenlisten (0) | German |
| 0 | Feature | VR | VR Supported (0), Unterstützt VR (0) | Same meaning, German |
| 0 | Feature | VR Only | Nur VR (0) | German |
| 0 | Feature | VR Collectibles | VR-Sammelgegenstände (0) | German |

## 3. Doubtful rules (in the proposed config, take out what you disagree with)

| Games | Type | Target | Values (games each) | Reason |
|---:|---|---|---|---|
| 7 | Tag | Story Rich | Spannende Geschichte (4), Story (3) | "Spannende Geschichte" means "exciting story" (Steam's German for Story Rich is "Komplexe Handlung"); RAWG's "Story" may only mean "has a story" |
| 2 | Tag | Female Protagonist | Protagonist: Female (option) (2) | Diablo II, Jazz Jackrabbit 2: a female character is one choice |
| 2 | Tag | Detective | [Themen] Detective/mystery (2) | Holds two meanings, Detective and Mystery |
| 2 | Tag | Hunting | hunt (2) | RAWG word |
| 1 | Genre | Shooter | FPS (1) | Subgenre; IGDB has no FPS genre, and the next IGDB download likely fixes the one game anyway |
| 1 | Tag | Casual | Leicht (1) | Means "easy"; Steam has no Easy tag |
| 1 | Tag | Singleplayer | Solo (1) | Order & Chaos Duels; may mean a solo mode of a PvP game |
| 1 | Tag | Racing | race (1) | RAWG word |
| 1 | Tag | Driving | drive (1) | RAWG word |
| 1 | Tag | Fighting | fight (1) | RAWG word; may mean combat, not the fighting-game genre |
| 1 | Tag | Dialogue Heavy | dialogue (1), Conversation (1) | RAWG words; may only mean "has dialogue" |
| 1 | Tag | Perma Death | Gameplay feature: Optional permadeath / permanent death (1) | Optional only |

## 4. "Remove unwanted" list

The add-on stores this list in `UnwantedItems`. Its JSON format is unverified, so `merge-config.proposed.json` leaves it empty: enter it in the add-on's settings.

| Type | Values | Status |
|---|---|---|
| Genre | RPG elements | agreed |
| Tag | Steam Achievements, Steam Cloud, Steam Trading Cards, steam-trading-cards, Full controller support, console, offline, online, random, Training | agreed |
| Genre | 1st-person (3), Behind view (3), Werkzeuge (3), Fantasy (2), First-Person (1), Historisch (1), Echtzeit (1), Stealth (1), Add-on (1), Compilation (1) | proposed: not genres, and a merge into tags would mix types |
| Tag | Partial Controller Support (4), [GOG] Game with issues (4), Nur Auf GOG (2), achievements (2), cloud saves (2), No Cloud Saves (2), stats (2), Steam Workshop (2), Captions available, Commentary available, Cross-Platform Multiplayer, In-App Purchases, Remote Play on TV, Steam Turn Notifications, Valve Anti-Cheat enabled (1 each) | proposed: store features, not tags |
| Feature | Einblendungen (1), Spieldemo (1) | proposed: unclear meaning, demo marker |

Leave **[DH] Hidden** (11 games) alone: an add-on sets it, not a metadata source (looks like Duplicate Hider, unverified).

Tags with no match and 1-2 games each (MobyGames `Setting: …`, `Game Engine: …`, `… releases`, RAWG words like beer, cube, wood) stay as they are.

## 5. Games with RAWG fallback genres

Genres Action (17 games) and Casual (2) mean that RAWG filled in because IGDB missed the game. They get no rule: fix these games by hand. RPG and Simulation can no longer be found this way, because the saved rules already renamed them.

| Game | Genres |
|---|---|
| ARK: Survival Evolved | Action, Adventure, Massively Multiplayer, Indie, Role-playing (RPG) |
| Battlefield 1 | Action, 1st-person, Behind view, Shooter, Stealth |
| Battlefield V Trial | Action, Adventure, First-Person, Shooter |
| DOOM I Enhanced | Action, FPS |
| Dreamscaper | Action, Adventure, Role-playing (RPG) |
| DSX | Action, Abenteuer, Indie, Werkzeuge, Genre |
| Fortnite | Action, Behind view, Shooter |
| Medal of Honor(TM) Multiplayer | Action |
| Plants vs Zombies Garden Warfare | Action, Shooter |
| Plants vs Zombies Garden Warfare 2 | Action, Shooter |
| Plants vs Zombies: Battle for Neighborville | Action, Strategy, Casual |
| SteamVR | Action, Racing / Driving, 1st-person |
| The Witcher 3 REDkit | Action, Fantasy, Role-playing (RPG) |
| Tom Clancy’s The Division 2 Trial | Action, Shooter |
| Wolfenstein: The New Order German Edition | Action, Shooter |
| Wreckfest Throw-A-Santa + Sneak Peek 2.0 | Action, Indie, Rennspiele, Sport, Genre |
| Zuma's Revenge | Action, Casual, Puzzle |

DSX, SteamVR and The Witcher 3 REDkit are tools, not games.

## 6. Option: rename abbreviations that stand alone

These values have no second spelling, so they get no rule. If you want them searchable by full name too, each needs one rename rule: tags FPS (183), Action RPG (127), PvE (43), 4X (35), CRPG (32), JRPG (16), MMORPG (7), FMV (6), VR (50), Turn-Based Strategy (101) → "Turn-based strategy (TBS)", Turn-Based Tactics (62), Real Time Tactics (42).

## Applying the rules

`merge-config.proposed.json` is the saved `config.json` with only `MergeRules` replaced: 124 rules, the 8 saved rules that need no change kept as they are (developer, publisher and series rules, tag Co-op, genre Strategy, genre Real Time Strategy (RTS)). Type codes come from the installed add-on: Feature = 1, Genre = 2, Tag = 4.

1. Close Playnite fully.
2. Back up `%AppData%\Playnite\ExtensionsData\485ab5f0-bfb1-4c17-93cc-20d8338673be\config.json`.
3. Copy `merge-config.proposed.json` over it, or enter the rules by hand.
4. Start Playnite, select all games, run Metadata Utilities → "Merge metadata" once.

## Files

- `rules.txt`: every rule (class, type, target, values, reason); edit here, then run `python3 -I build.py`
- `build.py`: checks the rules, writes `merge-config.proposed.json` and the rule tables
- `reader/`, `dump/`: LiteDB 4.1.4 reader (built in the `mcr.microsoft.com/dotnet/sdk:8.0` container) and the JSON dumps
- `analyze.py`, `steam_match.py`, `steam/`: value counts, Steam name checks and Steam's English and German tag lists
- `enumreader/`, `addon/`: reads the add-on's type codes from a copy of its DLL
