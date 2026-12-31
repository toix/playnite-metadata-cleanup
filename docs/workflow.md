# Workflow

How to change the cleanup and apply it. Paths are relative to the project folder. The Windows side is `%AppData%\Playnite`; in WSL, set it once per shell:

```bash
PLAYNITE_DIR="$(wslpath "$(cmd.exe /c 'echo %APPDATA%' 2>/dev/null | tr -d '\r')")/Playnite"
```

This needs WSL's Windows interop, which starts `cmd.exe`. Without it, set `PLAYNITE_DIR` by hand, e.g. `PLAYNITE_DIR=/mnt/c/Users/<Windows name>/AppData/Roaming/Playnite`. `install-config.sh` uses `$PLAYNITE_DIR` when set, otherwise looks it up the same way, and writes nothing if the Metadata Utilities config isn't found there.

## Files

| File or folder | Holds |
|---|---|
| `dist/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/config.json` | The installed config, ready to share: a complete Metadata Utilities `config.json`, in the same folder path as under `%AppData%\Playnite`. `install-config.sh` updates it after each install |
| `rules.txt` | Every merge rule with class (fixed, safe, doubtful), type, target, sources and reason. Documentation only: the config is the source of truth |
| `apply_round3.py` | Template for a change round: reads `tmp/merge-config.installed.json`, changes it, checks it and writes `tmp/merge-config.new.json` |
| `install-config.sh` | Copies `tmp/merge-config.new.json` over the live config |
| `reader/` | .NET 8 program with LiteDB 4.1.4 that dumps a `.db` copy to JSON lines, one document per line |
| `enumreader/` | .NET 8 program that prints the enums of a DLL from its metadata tables |
| `analyze.py` | Counts per value (`counts genre\|tag\|feature`), duplicate candidates (`groups`), rule game counts (`rules`, reading stdin lines `kind\|target\|value1;value2`; `rules.txt` has a different format), the six checks (`check`); reads `tmp/library/` |
| `library_dump.py` | Loads the dump for `analyze.py` and `apply_*.py`: value names by ID, game records, the Metadata Utilities type code of each dumped collection |
| `steam_match.py` | Matches used tags against Steam's English and German tag names in `tmp/steam/` |
| `tmp/` (not in git) | Everything local or re-creatable, see below |

`tmp/` holds:

| Folder | Holds |
|---|---|
| `tmp/merge-config.installed.json` | Baseline: the config as last installed or last read from Playnite. Every change starts from it |
| `tmp/merge-config.new.json` | The next config to install |
| `tmp/library/` | The latest library copy (`*.db`, `config.json`) and its dump (`dump/*.jsonl`) |
| `tmp/backups/` | Live config before each install (`config.live-backup-<date>-<time>.json`, written by `install-config.sh`) and older config versions |
| `tmp/snapshots/` | Library copies from earlier rounds |
| `tmp/addon/`, `tmp/decompiled/` | Copy of the add-on DLLs and decompiled classes, the evidence for [Metadata Utilities](metadata-utilities.md) |
| `tmp/steam/` | Steam's tag lists, fetched with `curl -o tmp/steam/tags-english.json https://store.steampowered.com/tagdata/populartags/english` (same for `german`) |
| `tmp/archive/` | Scripts of earlier change rounds |

## 1. Copy and dump the library

With Playnite fully closed:

```bash
mkdir -p tmp/library
cp "$PLAYNITE_DIR"/library/{genres,tags,features,games,ageratings,categories}.db tmp/library/
cp "$PLAYNITE_DIR/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/config.json" tmp/library/config.json
docker run --rm -v "$PWD":/work -w /work/reader mcr.microsoft.com/dotnet/sdk:8.0 sh -c \
  'dotnet build -c Release -o /tmp/out -v q && mkdir -p /work/tmp/library/dump && for n in genres tags features games ageratings categories; do cp /work/tmp/library/$n.db /tmp/$n.db; dotnet /tmp/out/reader.dll /tmp/$n.db /work/tmp/library/dump/$n.jsonl; done; rm -rf /work/reader/bin /work/reader/obj; chown -R '"$(id -u):$(id -g)"' /work/tmp/library'
```

The container runs as root: as a normal user, `dotnet` fails with "The system cannot open the device or file specified. : 'NuGet-Migrations'". Games refer to values by ID: `GenreIds`, `TagIds`, `FeatureIds`, `AgeRatingIds`, `CategoryIds`.

## 2. Check

`python3 -I analyze.py check` compares the dump with `tmp/library/config.json`, hidden games included. It keeps the values in use in `tmp/known-values.json` to report new ones next time.

| Check | Expected |
|---|---|
| Merge rule sources still on a game | none; see [Troubleshooting](troubleshooting.md) → Runs |
| Unwanted values still on a game | none |
| Each conditional action: games that meet the condition but lack the added value | none |
| New values since the last check, with game counts | candidates for rules |
| Values that differ from a rule name only in letter case | add them as sources: rules match case-sensitively |
| Visible games without genre, tag or feature | candidates for renaming or removal |

## 3. Change the config

1. Read the live config into `tmp/merge-config.installed.json` if it differs from the baseline, e.g. after a settings change in Playnite.
2. Write a new `apply_*.py` modelled on `apply_round3.py`. It must refuse to write when:
   - a new source or new unwanted value has no game (typo or wrong case);
   - a value is a source in one rule and a target in another (the add-on does not chain rules);
   - a value sits in two rules;
   - an unwanted value is a rule source or target, or a conditional action uses a merged-away or unwanted value;
   - a target has fewer games than one of its sources (bigger value wins, see [Rules and filters](rules-and-filters.md)).
3. Append the new rules to `rules.txt`.

## 4. Install

```bash
./install-config.sh
```

In a Claude Code session, the user runs it with the `!` prefix (`! ./install-config.sh`), so the output lands in the conversation.

`install-config.sh` writes nothing while Playnite runs or when the live config's JSON content differs from `tmp/merge-config.installed.json`. It validates the new file, backs up the live file to `tmp/backups/`, copies, and then makes the new config the baseline and the shared copy in `dist/`.

## 5. Run once on all games

New rules and actions only reach existing games through a run:
1. In Playnite, press Ctrl+A, right-click → **Kategorie zuweisen …** → tick or create **Aufräumen** → OK. The category change starts the add-on's automatic run on every selected game: remove unwanted (which takes "Aufräumen" off again), merge, all conditional actions.
2. Repeat with the filter **Ausgeblendet** ticked: it shows only hidden games.
3. Close Playnite and check again (steps 1–2).

Fallback: right-click → Metadata Utilities → **Metadaten zusammenführen**, **Unerwünschte Metadaten entfernen**, then each action under **Bedingte Aktionen**.

## After a metadata import

Merge, remove and actions run on their own for every game the import changes. Afterwards: close Playnite, copy, check, add rules for new spellings, install, and do one "Aufräumen" run.

## Using the shared config in another Playnite

`dist/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/config.json` is a complete Metadata Utilities `config.json`: merge rules, unwanted list, conditional actions and the add-on's other settings. It replaces the target's own Metadata Utilities settings.

1. Install Metadata Utilities in Playnite, then close Playnite fully.
2. Back up `%AppData%\Playnite\ExtensionsData\485ab5f0-bfb1-4c17-93cc-20d8338673be\config.json`.
3. Copy the `config.json` from `dist/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/` over it. [README.md](../README.md) has the steps for Windows users.
4. Start Playnite and do one run on all games (step 5). Rules for values the library doesn't have do nothing.

The rules fit libraries that use the metadata sources in [Playnite](playnite.md) → Metadata download; other sources bring spellings the rules don't know.
