# DreamLand Textures (DreamLandMC Resource Pack)

32x Java Edition resource pack for **DreamLandMC** (`play.dreamlandmc.net` / Paper 1.21.10), with a matching Bedrock port for Geyser players.

## Layer order

1. **DreamLand Textures base** — Prime's HD Textures (32x) by Prime (1.21.10 build), renamed for DreamLandMC.
2. **Visible Ores 2.14** layered over the base. Its 16x textures (base ores, emissive masks and CTM frames) are edge-aware 2x upscaled to 32x with a palette-preserving Scale2x/EPX pass. OptiFine/Continuity uses the glow/CTM files; vanilla clients still get the 32x ore textures, models and blockstates.
3. **DreamLand custom content** on top:
   - Compass / clock fix for custom Multiverse dimensions (based on [ShaneBeee/CompassClockFix](https://github.com/ShaneBeee/CompassClockFix), MIT — see `LICENSE-CompassClockFix`).
   - Custom items: Charred Rotten Flesh, 3D Mjolnir, Triple Shot Bow (with pulling frames), Wild Boss Spawn Egg.
   - DreamLand logo banner font (`dreamland:banner`, used by `DreamLandTab`).
   - Phantom eyes overlay, Infected luck icon, custom `en_us` names.
   - Spawn ambient music (`dreamland.music.spawn1`–`spawn9`, including six 8 Bit Universe tracks).
   - Five animated Spawn portal textures (`dreamland:portal_emerald`, `iron`, `diamond`, `redstone`, `gold`), palette-swapped from the vanilla nether portal to match their block frames.
   - BetterModel custom mob models/textures under `assets/bettermodel/`.

**Re-covered is not included.**

## Java forced pack

This pack is forced on the server: Java clients must accept/download it to join.

```properties
resource-pack=https://destuctiventity.github.io/dreamlandmc-resourcepack/pack.zip
resource-pack-prompt=DreamLand Textures
resource-pack-sha1=<sha1>
require-resource-pack=true
```

## Build

```powershell
python build_pack.py
```

This creates `pack.zip` in the repository root and prints its SHA-1 for `server.properties`. Because DEV and LIVE share the GitHub Pages URL, update **both** `server.properties` files (and `server.properties.example`) to the new SHA after GitHub Pages serves it.

## Bedrock pack

`bedrock/` is the Bedrock Edition resource pack source:
- Prime's HD 32x block and item textures mapped to Bedrock texture paths (770 block + 270 item overrides), with the upscaled Visible Ores ore textures layered on top.
- DreamLand custom item icons and the six custom mob models/animations.
- Five animated custom portal entities (`dreamland:portal_emerald`, etc.) using the same 32-frame portal strips.
- Spawn ambient music definitions (`sound_definitions.json`) and `sounds/music/spawn_music_*.ogg`.

Build it with:

```powershell
python build_bedrock_pack.py
```

This produces `DreamLandMC_Bedrock.mcpack`, deployed to the live Geyser
`plugins/Geyser-Spigot/packs/` folder. Geyser item mappings live in `bedrock-mappings.json`
(deployed as `plugins/Geyser-Spigot/custom_mappings/dreamland_items.json`).

Java-only assets (OptiFine configs, Java blockstates/models, GUI sprites, individual particles, entity textures, and Re-covered) are intentionally not part of the Bedrock port.

## Credits

- **Prime's HD Textures (32x)** — Prime. Base of the DreamLand Textures pack.
- **Visible Ores 2.14** — original Visible Ores pack author; 16x textures upscaled to 32x for this pack.
- **Re-covered** — not included.
- **CompassClockFix** — ShaneBeee (MIT), see `LICENSE-CompassClockFix`.
- DreamLandMC custom items, models, portals, sounds and Bedrock port — DreamLandMC.
