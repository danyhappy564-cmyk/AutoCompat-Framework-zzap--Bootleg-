<p align="center">
  <a href="README.md"><img alt="한국어" src="https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-%ED%95%9C%EA%B5%AD%EC%96%B4%EB%A1%9C%20%EB%B3%B4%EA%B8%B0-6e7681?style=for-the-badge"></a>
  <a href="README.en.md"><img alt="English (this page)" src="https://img.shields.io/badge/English-This%20page-1f6feb?style=for-the-badge"></a>
</p>

# AutoCompat Framework (zzap--Bootleg-)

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

The full changelog (3 entries) is in the [`changelog/`](changelog/) folder, 10 per file (higher number = newer, latest: [`CHANGELOG-001.md`](changelog/CHANGELOG-001.md)). Per-release summaries: [Releases](../../releases).

Current baseline: **SPT 5.0**. Server only.

The source of the previous SPT 4.1 version is on the [`4.1` branch](https://github.com/danyhappy564-cmyk/AutoCompat-Framework-zzap--Bootleg-/tree/refs/heads/4.1).

## What this mod does

Using several weapon, attachment, and ammunition mods can lead to situations where a scope or round from mod B will not fit a weapon from mod A.
This mod scans all modded items once at server startup and **automatically adds them to slot allowlists.**

- Adds modded ammunition of the same caliber to modded weapon chambers (Chambers) and magazines (Cartridges)
- Allows cloned modded attachments in slots that accept the base-game originals
- (Optional) Inherits the original attachment's list of incompatible parts for its clones
- (Optional) Forces combinations explicitly specified in `ManualAdd`

Clone originals are found in this order: ① a base-game item with the same name ② (`modFileParsing`) `itemTplToClone`/`clone` in JSON files inside other mod folders.

## Installation

Extract `AutoCompatFramework-2.0.0.zip` from the release into your SPT folder.

| File | Location |
|---|---|
| `AutoCompatFramework.dll`, `config/`, `data/` | `SPT_Runtime/user/mods/AutoCompatFramework/` |

If the server console shows `AutoCompatFramework Summary`, the mod has run.

## Settings (`config/config.jsonc`)

| Key | Default | Meaning |
|---|---|---|
| `enabled` | `true` | Enables the mod |
| `verboseLogging` | `false` | Writes every addition to the server log |
| `modFileParsing` | `true` | Looks in other mods' JSON files when a clone original cannot be found (read once per server start) |
| `inheritBaseConflicts` | `false` | Applies the original part's conflict list to its clones |
| `inheritCloneConflicts` | `false` | Also applies conflict lists from other clones |
| `VoidConflicts` | 1 entry | Items that never inherit conflicts |
| `ManualAdd` | Empty | Combinations you specify yourself (`attachmentIds`, `targetItemIds`) |
| `whitelist` / `blacklist` | Empty / filled | Ignores proprietary slot limits / leaves items out entirely |

The cache (`cache/cache.json`) is rebuilt automatically when the installed mod list changes. If a combination does not work, enable `verboseLogging` and check the server log.

## Differences from the original

- The original is TypeScript; this repository is a C# rewrite of the same logic.
- The base-game item list (`data/vanillaItems.json`) was regenerated from SPT 5.0 data. With an old list, the new 5.0 weapons, attachments, and ammunition would be mistaken for modded items.
- If a `ManualAdd` target has no slot with a standard name, the mod tries clone-based inference → `mod_tactical` → the first slot, and logs a warning if none can be found.

## Build

```
dotnet build AutoCompatFramework.csproj -c Release
```

This creates `release/AutoCompatFramework-<version>.zip`. No game installation is needed to build.

Regenerate the base-game item list with `tools/vanilla_items.py <SPT_Data/database/templates/items.json> --write`.
