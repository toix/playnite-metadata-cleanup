# Playnite metadata cleanup

A ready-made config for the Playnite add-on **Metadata Utilities**. It tidies the genres, tags and features in your Playnite library, so filters show one clean entry per meaning instead of many spellings:

- **Merges spellings and duplicates:** "Roguelite" becomes "Roguelike", German Steam names become English ones, "ww2" and "wwii" become "World War II", and so on.
- **Removes clutter:** store notes such as "Steam Achievements" or "Steam Cloud", engine names, edition labels such as "EA Classics releases", loose RAWG words such as "beer", and every age rating except PEGI.
- **Adds play-mode tags** for couch gaming, using data from the add-on Cooperative Modes Importer: "Local Co-Op", "Local Multiplayer", "Co-op Campaign" and more.

Everything runs again by itself whenever Playnite downloads metadata, so new games stay clean too.

## Before you start

You need:
- **Playnite** for Windows.
- The add-on **Metadata Utilities** (by HerrKnarz). In Playnite: main menu → **Add-ons…** → **Browse** → search "Metadata Utilities" → install → restart Playnite.
- Optional, for the co-op tags: the add-on **Cooperative Modes Importer** (by darklinkpower), installed the same way.
- Recommended: the metadata sources the rules were built for, see [Metadata sources that fit the rules](#metadata-sources-that-fit-the-rules).

**Important:** this config replaces your whole Metadata Utilities config. Merge rules, unwanted lists or actions you made yourself are gone afterwards (step 3 keeps a backup). The merges and removals change your library's genres, tags, features and age ratings. To get removed values back, restore your old config (see Undo) and download metadata again.

## Install, step by step

### 1. Download the config

Open [`dist/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/config.json`](dist/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/config.json) on GitHub and click the **Download raw file** button (the arrow pointing down, top right of the file view). Your browser saves it as `config.json`, usually into your Downloads folder.

If your Downloads folder already holds a `config.json`, the browser saves the new one as `config (1).json`. Delete the old one first and download again, so the name is exactly `config.json`.

### 2. Close Playnite completely

Closing the window isn't enough: Playnite keeps running in the system tray (the small icons next to the clock). Right-click the Playnite icon there → **Exit**. Playnite overwrites the config if it is still running.

### 3. Open the add-on's folder and back up the old config

1. Press **Windows key + R**, paste this line and press Enter:
   ```
   %AppData%\Playnite\ExtensionsData\485ab5f0-bfb1-4c17-93cc-20d8338673be
   ```
   A folder opens. It contains a file named `config.json`.
   - If Windows says the folder doesn't exist, there's nothing to back up: use the ZIP way in step 4, which creates the folder.
   - Portable Playnite (installed in its own folder instead of `%AppData%`): open `ExtensionsData\485ab5f0-bfb1-4c17-93cc-20d8338673be` inside your Playnite folder instead.
2. Rename the `config.json` in that folder to `config.backup.json`. That's your backup.

### 4. Put the downloaded file in its place

Move `config.json` from your Downloads folder into the folder from step 3. No renaming needed.

**Other way, with the whole project as ZIP** (green **Code** button on GitHub → **Download ZIP**):
1. Unpack the ZIP and back up the old config as in step 3.
2. Press **Windows key + R**, paste `%AppData%\Playnite` and press Enter. A folder window opens.
3. In the unpacked project, open the `dist` folder and drag the folder `ExtensionsData` into that window.
4. If Windows asks, choose **Replace the file in the destination**.

### 5. Start Playnite and check

Start Playnite and open main menu → **Add-ons…** → **Extensions settings** → **Generic** → **Metadata Utilities**. Its tabs list the merge rules, the unwanted values and the conditional actions. If the lists are empty, close Playnite, delete the new `config.json`, rename `config.backup.json` back to `config.json` and start again from step 1.

### 6. Clean up your library once

The config only works on its own for games that get new metadata. To clean the games you already have, run it once by hand:

1. In your library, clear all filters so every game shows, click into the game list and press **Ctrl+A** to select all games.
2. Right-click a selected game → **Metadata Utilities** → **Merge metadata**. Wait until it's done.
3. Right-click again → **Metadata Utilities** → **Remove unwanted metadata**.
4. Right-click again → **Metadata Utilities** → **Conditional actions**, and click each entry once.
5. Hidden games aren't selected by Ctrl+A. Tick **Hidden** in the filter panel, which shows only your hidden games, press **Ctrl+A** in the game list and repeat steps 2 to 4. Then untick **Hidden** again.

A message "Removed the following unused metadata items:" may appear; that's expected: no game uses these values any more. Done: from now on Playnite keeps the library clean on every metadata download.

## Filters you can use afterwards

| You want | Filter panel |
|---|---|
| Games for several players on one PC, split screen or shared screen | Tag **Local Multiplayer** |
| Couch co-op | Tag **Local Co-Op** |
| Couch co-op for 3 or more players | Feature **Local Co-Op: 3+ Players** |
| Co-op campaign | Tag **Co-op Campaign** |
| Any co-op | Tag **Co-op** |
| Versus | Tag **Player versus Player (PvP)** |
| Couch racing | Genre **Racing** and tag **Local Multiplayer** |

Save a combination with the disk icon at the top of the filter panel, so it's one click next time. The co-op filters work best with Cooperative Modes Importer installed.

## Metadata sources that fit the rules

The rules know the spellings these sources deliver. Other sources still work, but bring spellings no rule covers. So install and set up these sources:

| Source name in Playnite | Add-on to install (main menu → Add-ons… → Browse) | Setup |
|---|---|---|
| IGDB | none, built into Playnite | none |
| Steam Store | **Universal Steam Metadata** (by Josef Nemec); also finds data for games from other stores | none |
| Steam Tags | **Steam Tags Importer** (by Jeshibu) | none |
| RAWG | **RAWG Metadata Provider** (by Jeshibu) | needs an API key, free for personal use: on [rawg.io/apidocs](https://rawg.io/apidocs) click **Get API Key**, sign in or create an account and copy the key. Paste it in main menu → **Add-ons…** → **Extensions settings** → **Metadata Sources** → **RAWG Metadata Provider** |
| PCGamingWiki | **PCGamingWiki Metadata Provider** (by Jeshibu & sharkusmanch) | none |

Then set the order per field in main menu → **Settings…** → **Metadata**, which applies to newly imported games, and again in main menu → **Library** → **Download Metadata…** when you update games in bulk:

| Field | Sources, in this order |
|---|---|
| Genres | IGDB, RAWG |
| Features | IGDB, Steam Store, PCGamingWiki |
| Tags | Steam Store, Steam Tags, RAWG |

Playnite takes each field from the first source in the list that has a value for that field. Keep IGDB first for features: IGDB uses the same feature names for every game, whatever store it comes from.

## Undo

Close Playnite completely (step 2), open the folder from step 3, delete `config.json` and rename `config.backup.json` back to `config.json`. Values already merged or removed stay as they are; downloading metadata again brings removed ones back.

## For developers

How the rules are built, checked and installed (WSL, Docker, Python): [AGENTS.md](AGENTS.md) and the docs it links, starting with [docs/workflow.md](docs/workflow.md).
