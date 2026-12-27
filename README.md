# DreamLand Textures (DreamLandMC Resource Pack)

Resource pack for **DreamLandMC** (`play.dreamlandmc.net` / Paper 1.21.10), with a matching Bedrock
port for Geyser players. It layers Visible Ores 2.14 and DreamLand custom content on top of the
vanilla textures (Prime's HD Textures 32x base was removed on 2026-12-27).

## Layer order

1. **Vanilla textures** - not included in the pack (clients use their own vanilla 16x textures).
2. **Visible Ores 2.14** - its 16x textures (base ores, emissive masks and CTM frames) are
   edge-aware 2x upscaled to 32x with a palette-preserving Scale2x/EPX pass. OptiFine/Continuity
   uses the glow/CTM files; vanilla clients still get the 32x ore textures, models and
   blockstates for the 18 vanilla ore block types.
3. **DreamLand custom content** on top:
   - Compass / clock fix for custom Multiverse dimensions (based on [ShaneBeee/CompassClockFix](https://github.com/ShaneBeee/CompassClockFix), MIT - see `LICENSE-CompassClockFix`).
   - Custom items: Charred Rotten Flesh, 3D Mjolnir, Triple Shot Bow (with pulling frames), Wild Boss Spawn Egg.
   - DreamLand logo banner font (`dreamland:banner`, used by `DreamLandTab`).
   - Phantom eyes overlay, Infected luck icon, custom `en_us` names.
   - Spawn ambient music (`dreamland.music.spawn1`-`spawn7`, 8 Bit Universe tracks, Ogg Vorbis
     stereo 44.1 kHz re-encoded at quality 1 / ~75 kbps on 2026-12-27 to shrink the pack):
     1. Smells Like Teen Spirit (293s), 2. Chop Suey (206s), 3. Say Something (224s),
     4. Counting Stars (256s), 5. XO Tour Llif3 (188s), 6. Evil Morty's Theme (147s),
     7. Pumped Up Kicks (233s).
   - Five animated Spawn portal textures (`dreamland:portal_emerald`, `iron`, `diamond`, `redstone`, `gold`), palette-swapped from the vanilla nether portal to match their block frames.
   - BetterModel custom mob models/textures under `assets/bettermodel/`.

**Removed from the pack:** Prime's HD Textures 32x base (reverted to vanilla textures; the
2026-12-27 trim removed 3,415 Java files - block/item/entity/GUI textures, the title-screen
panorama, OptiFine glass/grass/dirt CTM, Prime blockstates/models, LambdaBetterGrass assets and
splash texts - plus 1,013 Bedrock block/item texture overrides), and the The Offspring ("The Kids
Aren't Alright") and Lady GaGa ("Just Dance") music tracks. **Re-covered is not included.**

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

This creates `pack.zip` in the repository root and prints its SHA-1 for `server.properties`.
Publish `pack.zip` to this repository's GitHub Pages `main` branch before updating the LIVE
`server.properties` SHA. The DEV instance uses its own `dreamlandmc-resourcepack-dev` Pages repo.

## Bedrock pack

`bedrock/` is the Bedrock Edition resource pack source:
- Visible Ores 2.14 upscaled 32x ore textures mapped to Bedrock block paths (21 ore textures overlaid on vanilla blocks).
- DreamLand custom item icons and the six custom mob models/animations.
- Five animated custom portal entities (`dreamland:portal_emerald`, etc.) using the same 32-frame portal strips.
- Spawn ambient music definitions (`sound_definitions.json`) and `sounds/music/spawn_music_*.ogg`
  (7 tracks: `dreamland.music.spawn1`-`spawn7`).

Build it with:

```powershell
python build_bedrock_pack.py
```

This produces `DreamLandMC_Bedrock.mcpack`, deployed to the live Geyser
`plugins/Geyser-Spigot/packs/` folder. Geyser item mappings live in `bedrock-mappings.json`
(deployed as `plugins/Geyser-Spigot/custom_mappings/dreamland_items.json`).

Java-only assets (OptiFine configs, Java blockstates/models, GUI sprites, individual particles,
entity textures, and Re-covered) are intentionally not part of the Bedrock port.

## Credits

- **Visible Ores 2.14** - original Visible Ores pack author; 16x textures upscaled to 32x for this pack.
- **CompassClockFix** - ShaneBeee (MIT), see `LICENSE-CompassClockFix`.
- DreamLandMC custom items, models, portals, sounds and Bedrock port - DreamLandMC.
- Spawn music - 8 Bit Universe covers.
