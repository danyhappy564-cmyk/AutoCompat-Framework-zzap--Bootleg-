<p align="center">
  <a href="README.md"><img alt="한국어" src="https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-%ED%95%9C%EA%B5%AD%EC%96%B4%EB%A1%9C%20%EB%B3%B4%EA%B8%B0-6e7681?style=for-the-badge"></a>
  <a href="README.en.md"><img alt="English (this page)" src="https://img.shields.io/badge/English-This%20page-1f6feb?style=for-the-badge"></a>
</p>

# AutoCompat Framework — SPT 4.1 port (zzap--Bootleg-)

### ⚠️ IMPORTANT NOTICE / DISCLAIMER

- **Original Author:** Solid-Rhoads
- **Original Repository:** AutoCompat-Framework
- **Original Link:** https://github.com/Solid-Rhoads/AutoCompat-Framework
- **License:** MIT (Copyright (c) 2025 Solid-Rhoads — see `LICENSE`)

1. **Reflection & Take-Downs:** I deeply reflect on the ECOT incident. As an AI-assisted "vibe coder," I will immediately delete files if the original authors ask.
2. **No Re-Distribution:** These ported builds are unverified, temporary fixes. Please do NOT re-upload or share them anywhere else.
3. **Do Not Pester Original Authors:** Never report bugs or pester original modders regarding issues from my unofficial ports.
4. **Full Credit & Respect:** I will always credit original creators on GitHub and prioritize their decisions above all else.
5. **Support Original Creators:** Instead of using my ports, please visit the original authors' Forge pages to leave kind words or tips.

---

## Changelog

The full changelog (2 entries) is in the [`changelog/`](changelog/) folder, 10 per file (higher number = newer, latest: [`CHANGELOG-001.md`](changelog/CHANGELOG-001.md)). Per-release summaries: [Releases](../../releases).

## What this mod does

Using several weapon, attachment, and ammunition mods can lead to situations where a scope or round from mod B will not fit a weapon from mod A.
This mod scans all modded items once at server startup and **automatically adds them to slot allowlists.**

- Adds modded ammunition of the same caliber to modded weapon chambers (Chambers) and magazines (Cartridges)
- Allows cloned modded attachments in slots that accept their vanilla originals
- (Optional) Inherits the vanilla attachment's list of incompatible parts for its clones
- (Optional) Forces combinations explicitly specified in `ManualAdd`

Clone originals are found in this order: ① a vanilla item with the same name ② (`modFileParsing`) `itemTplToClone`/`clone` in JSON files inside other mod folders.

## Installation

1. Extract the build (`release/AutoCompatFramework-*.zip`) into `SPT_Runtime\user\mods\AutoCompatFramework`.
2. Settings are in `config\config.jsonc` (explained in comments).
3. If the server console shows `AutoCompatFramework Summary`, the mod has run. If a combination does not work, enable `verboseLogging: true` and check the server log.

## Differences from the original (4.1 port)

| Item | Original (3.11, TS) | This port (4.1, C#) |
|---|---|---|
| Execution time | `postDBLoad` | `PostLoad + 100000` — after other mods have created all their items/slots (no new items are created, so DB integrity checks do not apply) |
| Vanilla ID list | Based on 3.11 | **Regenerated for 4.1.6** (the old list misidentifies 29 new 4.1 vanilla items as modded items) |
| `modFileParsing` | Rereads every mod JSON for each item whose original cannot be found | Reads and indexes **everything only once** (same result, much faster) |
| Cache | Manually delete the folder after changing mods | **Automatically rebuilt** when the installed mod list changes (`cache/cache.json`) |
| `ManualAdd` | Could count an item as added without actually adding it if the target had no standard slot name | If the actual slot is missing, tries clone-based inference → `mod_tactical` → the first slot, and warns if none can be found |
| Logging | winston | SPT server log (with `verboseLogging` enabled, detailed lines also appear in the normal log) |

## Verification status (transparent)

- `dotnet build -c Release` succeeded with 0 warnings.
- **Compared results with the original TS code using the same data**: ran both against the real 4.1.6 `items.json` (4,673 items), plus 225 synthetic modded items and mock mod JSON files. Slot, conflict, and caliber results **matched** with `modFileParsing` on and off. With `ManualAdd`, only the intended differences listed above remained.
- **Confirmed startup on an actual SPT 4.1.6 server (container, headless)**: server logs confirmed mod loading (GUID/version recognition), dependency injection, config/data file reading, tracing cloned weapons/attachments/ammunition from other mods' JSON to add "1 round to a chamber / 1 attachment to a slot," cache saving, and a cache hit after restarting.
- In-game behavior (connecting a game client and compatibility with a real mod list) is **unverified** — I cannot run the game. If anything goes wrong, check the server console / `SPT_Runtime/user/logs`.

## Build

```
dotnet build -c Release
```

If `E:\SPT 4.1\SPT_Runtime\user\mods` exists, files are copied there automatically after building (change it with `-p:SptModsDir=경로`).
