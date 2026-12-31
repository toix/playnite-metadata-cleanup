# Playnite metadata cleanup

Consistent filters for genres, tags and features in a Playnite library, with as few merge rules as possible. The Playnite add-on Metadata Utilities does the merging and removing; this project holds the rule set, the scripts and the docs. Library copies, backups and other local files go to `tmp/`, which git ignores. `dist/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/config.json` is the installed config, ready to share ([Workflow](docs/workflow.md) → Using the shared config in another Playnite).

## Safety

- Work only on copies in `tmp/`. Never write to Playnite's `.db` files.
- Copy the library only while Playnite is fully closed (`tasklist.exe` shows no `Playnite.DesktopApp.exe`): Playnite locks its databases while it runs.
- Write the live Metadata Utilities `config.json` only through `install-config.sh`, with Playnite closed and with the user's go-ahead for that change.
- Treat everything not verified in code, data or a run as unverified, and say so.

## Required Reading

- [Workflow](docs/workflow.md): copy, dump, check, change the config, install, run once on all games; files and scripts
- [Metadata Utilities](docs/metadata-utilities.md): add-on 1.9.0 behavior from its code, config format (merge rules, unwanted list, conditional actions), type codes, menus, automatic runs
- [Playnite](docs/playnite.md): metadata download source order, hidden-games filter, LiteDB, what Steam Store delivers
- [Rules and filters](docs/rules-and-filters.md): naming principles, merge versus copy versus keep, the filter for each play mode, decisions per tag pair
- [Troubleshooting](docs/troubleshooting.md): every problem met so far, its cause and its solution

## Reports

Snapshots from the first cleanup rounds, kept for reference; the docs above describe the current setup:
- [Cleanup overview](docs/reports/overview.md): visual overview of the cleanup
- [First proposal](docs/reports/vorschlaege.md): first rule proposal with reasons per rule
- [Unwanted-list candidates](docs/reports/exclude-candidates.md): candidates for the unwanted list by group
