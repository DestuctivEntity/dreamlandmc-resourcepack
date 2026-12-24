# DreamLandMC Resource Pack

Java Edition resource pack for **DreamLandMC** (`play.dreamlandmc.net` / Paper 1.21.10).

## Contents

- **Compass / clock fix** for custom Multiverse dimensions.
  - Based on [ShaneBeee/CompassClockFix](https://github.com/ShaneBeee/CompassClockFix) (MIT).
  - See `LICENSE-CompassClockFix`.
- **Charred Rotten Flesh** custom item texture (`custom_model_data` 1001).
- **3D Mjölnir** custom model with carved enchanting-table-style glyphs (`custom_model_data` 1002).
- **DreamLand logo banner** as a custom bitmap font glyph (`dreamland:banner`, char `\uE000`) used by the TAB header plugin (`DreamLandTab`).

## Forced pack

This pack is forced on the server: Java clients must accept/download it to join. Bedrock clients
are forced through Geyser once the Bedrock pack is added.

## Build

```powershell
python build_pack.py
```

This creates `pack.zip` in the repository root and prints its SHA-1 for `server.properties`:

```properties
resource-pack=https://destuctiventity.github.io/dreamlandmc-resourcepack/pack.zip
resource-pack-sha1=<sha1>
resource-pack-prompt=DreamLandMC resource pack (custom items + compass/clock fix)
require-resource-pack=true
```

## GitHub Pages

Settings -> Pages -> Build and deployment -> Deploy from a branch -> `main` / `/ (root)`.

Direct pack URL:

```text
https://destuctiventity.github.io/dreamlandmc-resourcepack/pack.zip
```

## Bedrock pack

`bedrock/` contains the Bedrock Edition resource pack source (custom item icons, custom entity
models/animations for the six DreamLand custom mobs, manifest and en_US.lang). Build it with:

```powershell
python build_bedrock_pack.py
```

This produces `DreamLandMC_Bedrock.mcpack`, which is deployed to the live Geyser
`plugins/Geyser-Spigot/packs/` folder. Geyser item mappings live in `bedrock-mappings.json`
(deployed as `plugins/Geyser-Spigot/custom_mappings/dreamland_items.json`).
