# Rules and filters

The principles behind the rule set, the filters they serve, and the decisions per tag pair. `rules.txt` lists every rule with its reason; the installed config is the source of truth.

## Principles

| Principle | Example |
|---|---|
| Merge only within one type, never genre into tag or tag into feature: a reimport from changed sources must land on the same values | Tag "Simulation" stays a tag; genre "Simulator" stays a genre |
| Same meaning is one value | Roguelite → Roguelike, Comedy → Funny |
| A value that holds two facts stays its own value | Co-op Campaign, Local Co-Op, Action Roguelike, Roguelike Deckbuilder |
| Bigger count wins, hidden games included | Character Action Game (8) → Spectacle fighter (9) |
| No pure renames: a rule needs at least two spellings in use. The target is the name the current source delivers, so the fewest games get renamed | Tag "RTS" stays "RTS"; feature "Split Screen" stays IGDB's name |
| A real merge of an abbreviation and its full name may get a combined name, so both search terms find it | Science Fiction (Sci-Fi), Player versus Player (PvP), Role-playing (RPG), Local Co-Op: 3+ Players |
| Every spelling a current source delivers or delivered is a source of its rule, letter case included | Sci-Fi, Sci-fi, Science Fiction, [Themen] Sci-fi → Science Fiction (Sci-Fi) |
| A narrower tag inside a broader one is not merged; a conditional action adds the broader tag and keeps the narrow one | Turn-Based Combat adds Turn-based |
| Values that are no filter material go on the unwanted list instead of into a rule | store features, engine names, "… releases", single RAWG words, every non-PEGI age rating, RAWG fallback genres Action, Casual, Massively Multiplayer |
| Genre targets use IGDB's names; tag targets use Steam's English names unless a rule above says otherwise | Simulator, Sport, Platform |

## Deciding: merge, copy or keep

1. List the games where the two tags disagree.
2. If the disagreeing games fit both tags equally, the tags are synonyms: **merge** into the bigger one.
3. If every game of tag A also fits tag B, but B has games that don't fit A, A is narrower: **copy** with a conditional action "A adds B".
4. If the disagreeing games show different meanings, **keep** both. Tag definitions: SteamDB and Steam250 tag pages; Valve publishes none.

Decisions made this way:

| Pair | Decision | Reason |
|---|---|---|
| Roguelite, Roguelike | merge into Roguelike | 93 % overlap; players use both for the same games |
| Comedy, Funny; Dark Comedy, Dark Humor; Cartoon, Cartoony; Narrative, Narration, Story Rich; Wholesome, Cozy; party, party-game; nostalgia, Retro; Character Action Game, Spectacle fighter | merge into the last (bigger) | same meaning |
| Action Roguelike → Roguelike; Turn-Based Combat → Turn-based; Military → War | copy | narrower tag inside the broader one |
| Old School, Retro | keep | Retro is the look (8/16-bit), Old School the design (Shadow Warrior, Wolfenstein: The New Order) |
| Investigation, Detective | keep | clue gathering (Botany Manor) versus playing a detective (Batman Arkham) |
| Futuristic, Science Fiction (Sci-Fi) | keep | near-future style (Watch Dogs, Beat Saber) versus the sci-fi genre |
| FPS, Third-Person Shooter, 2D/3D Platformer, Survival Horror, Psychological Horror, Puzzle Platformer, Action RPG | keep | subgenres; high overlap with the parent is expected |
| Building / Base Building, Hack and Slash / Beat 'em up, Shoot 'Em Up / Bullet Hell, Gore / Violent, Choices Matter / Multiple Endings, Real-time / Real-Time with Pause | keep | different meanings |
| [GOG] Game with issues | keep, not on the unwanted list | marks GOG games with known problems; useful as a filter |

## Play-mode filters

Conditional actions copy the co-op add-on's features into tags, so the tags are complete for every store.

| Filter | Use | Games (2026-12-31, incl. hidden) |
|---|---|---:|
| Local play, split or shared screen | tag Local Multiplayer | 210 |
| Couch co-op | tag Local Co-Op | 188 |
| Couch co-op, 3+ players | feature Local Co-Op: 3+ Players | 68 |
| Couch co-op, exactly 2 players | feature Local Co-Op: 2 Players | 83 |
| 3+ players locally, co-op or versus (Steam) | tag 4 Player Local | 50 |
| Co-op campaign | tag Co-op Campaign | 225 |
| Any co-op | tag Co-op | 511 |
| Versus | tag Player versus Player (PvP) | 109 |

Combine with a genre for e.g. couch racing: Genre Racing plus tag Local Multiplayer (26 visible games).

Conditional actions installed:

| Action | If the game has | Adds tag |
|---|---|---|
| Co-op campaign tag from co-op data | feature Co-Op Extras: Co-Op Campaign | Co-op Campaign |
| Local play tags from co-op data | feature Local Co-Op: 2 Players, Local Co-Op: 3+ Players or Co-Op Extras: Splitscreen | Local Co-Op, Local Multiplayer |
| Co-op tag from co-op data | feature Co-Operative, Online Co-Op: *N* Players or Local Co-Op: … | Co-op |
| Turn-based tag from Turn-Based Combat | tag Turn-Based Combat | Turn-based |
| War tag from Military | tag Military | War |
| Roguelike tag from Action Roguelike | tag Action Roguelike | Roguelike |

"4 Player Local" gets no action: after the merge, "Local Co-Op: 3+ Players" also holds 3-player games.
