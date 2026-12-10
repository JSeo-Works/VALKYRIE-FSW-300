# Valkyrie FSW-300 (Rev 6.8) — Blender & PBR Texture Pack

> 📦 **Download:** Grab `valkyrie-fsw300-rev6.8-blender-pbr-pack.zip` from [**GitHub Releases**](https://github.com/JSeo-Works/VALKYRIE-FSW-300/releases/latest) to obtain all five `.glb` files and 7 PBR texture maps below.

## 1. 1-Click Instant Import (Recommended — No Add-ons or Scripts Required)

All five `.glb` (glTF 2.0) files inside the Release pack are **100% self-contained**, embedding **2K Albedo (`2048×2048`) + 1K Tangent Normal & MetallicRoughness (`1024×1024`) PBR textures**, **11 multi-slot PBR materials**, **34° crease-angle normals**, **heat-anodized burnt-titanium F/A-18 twin nozzles**, and **glowing afterburner cores**:

- `valkyrie_fsw300_modular_pbr.glb` — **Stealth RAM Charcoal** (10-part modular kit + display stand)
- `valkyrie_fsw300_onepiece_pbr.glb` — **Stealth RAM Charcoal** (1-piece monocoque airframe)
- `valkyrie_fsw300_arctic_aggressor_pbr.glb` — **Arctic Aggressor** (glacier white / ice-blue / polar-slate splinter camo + ice-sapphire canopy)
- `valkyrie_fsw300_crimson_ace_pbr.glb` — **Crimson Ace** (obsidian matte black + twin dorsal crimson stripes + brushed gold chevrons + liquid-gold canopy)
- `valkyrie_fsw300_desert_viper_pbr.glb` — **Desert Viper** (desert sand / coyote brown / olive-drab splinter camo + amber-gold canopy)

**How to Open in Blender 3.x / 4.x:**
1. Open Blender → `File → Import → glTF 2.0 (.glb/.gltf)`
2. Select any `.glb` file from the extracted Release archive.
3. Switch the viewport shading mode (top-right) to **Material Preview** or **Rendered** to immediately inspect the 2K stealth paneling, iridescent canopy, and burnt-titanium nozzles.

## 2. Automated Full Cycles Studio `.blend` Builder (Blender 4.0+)

Extract both `valkyrie-fsw300-rev6.8-stl-pack.zip` and `valkyrie-fsw300-rev6.8-blender-pbr-pack.zip` into the same root folder, then run:

```bash
blender --background --python blender/build_blender_scene.py
```

This automatically generates a packed `blender/valkyrie_fsw300_studio.blend` file with dark-hangar lighting, three studio cameras, and Cycles renders.

## 3. Included PBR Texture Maps (`textures/` inside PBR ZIP)

- `valkyrie_stealth_livery_2k.png` — `2048×2048` Stealth RAM Charcoal base livery
- `valkyrie_livery_arctic_aggressor_2k.png` — `2048×2048` Arctic Aggressor splinter camo
- `valkyrie_livery_crimson_ace_2k.png` — `2048×2048` Crimson Ace obsidian/crimson/gold livery
- `valkyrie_livery_desert_viper_2k.png` — `2048×2048` Desert Viper tactical splinter camo
- `valkyrie_panel_bump_2k.png` — `2048×2048` Height / bump map (recessed panel seams & maintenance hatches)
- `valkyrie_panel_normal_2k.png` — `1024×1024` Tangent-space normal map (packed inside `.glb`)
- `valkyrie_metal_rough_2k.png` — `1024×1024` glTF 2.0 packed Roughness (G) / Metallic (B) map (packed inside `.glb`)
