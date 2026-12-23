# ✈️ Valkyrie FSW-300 — Forward-Swept Stealth Fighter 3D-Printable Glider

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](./LICENSE)
[![Revision](https://img.shields.io/badge/CAD%20Release-Rev%206.8%20Final-007ec6.svg)](#2-engineering-specifications)
[![Mesh QA](https://img.shields.io/badge/STL%20Audit-12%2F12%20Zero--Defect%20Watertight-2ea44f.svg)](#3-3d-printable-stl-files)
[![Aero Sim](https://img.shields.io/badge/Flight%20Sim-L%2FD%208.4%20%7C%20SM%20%2B9.2%25-ff6b00.svg)](#4-aerodynamics--flight-simulation)

> **An original ~30 cm sci-fi forward-swept stealth fighter designed from the ground up as a display-grade snap-fit 3D-printable model with true aerodynamic trim (`L/D = 8.4`) and open flow-through jet ducts — complete with 12 zero-defect watertight STLs, 4 custom PBR liveries (`.glb`), and an offline interactive browser 3D viewer.**
>
> *This project began with a simple wish from my son—who loves fighter jets and wanted an original one of his own.*

📦 **Download the Print & 3D Asset Packs:** All downloadable binaries—the **Standard FDM STL Pack (`.zip`)**, **PA12 SLS Powder-Free Pack (`.zip`)**, **Blender 4-Livery PBR Pack (`.zip`)**, **Offline 3D Viewer (`.html`)**, and **`SHA256SUMS.txt`**—are published under [**GitHub Releases**](https://github.com/JSeo-Works/VALKYRIE-FSW-300/releases/latest) so the repository tree stays lightweight and downloads remain cleanly versioned.

![Valkyrie FSW-300 Final Reference Hero](./images/final_rev68_reference_hero.jpg)

---

## 1. Design Highlights

- **Original Sci-Fi Stealth Silhouette:** `27.1°` forward-swept main wings with sculpted rounded `3.50 mm` LERX wing roots, forward canards, `24°` canted twin V-tails, recessed stealth side intakes, and oversized `Ø18.2 mm` 12-petal F/A-18–style turkey-feather twin nozzles blended seamlessly into twin cylindrical engine nacelles.
- **True Open Flow-Through Air Ducts:** Dual internal intake ducts run continuously from the chine-mounted side inlets straight through the fuselage and out the twin rear engine nozzles—reducing frontal drag and delivering genuine aerospace realism.
- **Aerodynamically Trimmed Airframe:**
  - Hollow airframe shell with reinforced solid nose cone for durability.
  - Low-Reynolds glider airfoil (`3.4%` camber with slight reflex and print-safe trailing edges).
  - Built-in 3-surface trim: `+2.8°` main wing incidence, `+1.2°` canards, `-4.8°` horizontal stabilizers, and `+5.0°` dihedral for self-stabilizing roll recovery.
  - **Flush Nose Ballast Pocket (`Ø24.8 mm × 5.8 mm`):** Drop in 2–3 standard coins (~5.4 g each, such as KRW 100 / US Quarter / EUR 20c) and close the flush belly cap to place the Center of Gravity (CG) inside the `+7.0% to +11.2%` static margin sweet spot.
- **Two Complete Editions Included:**
  - **10-Part Modular Snap-Fit Kit** (all parts `≤ 152 mm` for standard 220×220 FDM printers, featuring an internal fuselage coupler plug, blind alignment pins, and separate canopy for effortless two-tone printing with zero painting required).
  - **1-Piece Monocoque Airframe** (for large-format `300×300+ mm` FDM beds or SLS nylon printing).

![Valkyrie FSW-300 6-View Technical Blueprint](./images/final_rev68_reference_blueprint.jpg)

---

## 2. Engineering Specifications

| Specification | Value |
| :--- | :--- |
| **Designation** | Valkyrie FSW-300 (Rev 6.8 Final) |
| **Length × Wingspan × Height** | `286.0 mm × 299.4 mm × 72.1 mm` |
| **Wing Planform** | `27.1°` Forward-Swept Wing (`S_ref = 1.97 dm²`, `AR = 4.56`, `MAC = 74.5 mm`) + Canards + `24°` Canted V-Tail |
| **Propulsion Geometry** | Dual continuous flow-through internal ducts + Twin `Ø18.2 mm` 12-petal turkey-feather nozzles |
| **Mesh Integrity (All 12 STLs)** | `0` boundary edges · `0` non-manifold edges · `0` orientation flips · `0` self-intersections |
| **Modular Fit Clearance** | `0.15 – 0.25 mm` FDM snap-fit tolerance (`0` cross-part collisions across all 6 joints) |
| **Aerodynamic Performance** | `L/D = 8.4 : 1` · Static Margin `+7.0% to +11.2%` · `V_v = 0.045` (straight tracking) |
| **Desktop Display Stand** | Included (`15.25°` climb-attitude cradle, `0.01 – 0.04 mm` conformal belly saddle) |

![Valkyrie FSW-300 CAD 6-View Orthographic](./images/ortho_6view_cad.png)

---

## 3. 3D-Printable STL Files (Download via Releases)

> Download **`valkyrie-fsw300-rev6.8-stl-pack.zip`** from [**GitHub Releases**](https://github.com/JSeo-Works/VALKYRIE-FSW-300/releases/latest) (checksums in `SHA256SUMS.txt`).

Every STL file inside the archive has been quantitatively verified as **100% watertight, manifold, outward-oriented, and self-intersection-free**.

### A. 10-Part Modular Snap-Fit Kit (`stl/modular/`) — *Recommended for Standard FDM Printers*
All components fit comfortably on standard `220 × 220 mm` beds with minimal supports. Printing `03_canopy_orange.stl` separately in glossy/translucent orange or gold filament achieves an instant two-tone stealth finish straight off the build plate.

| File | Description | Exact Bounding Box (mm) | Suggested Color | Est. Mass (LW-PLA / PLA 15%) |
| :--- | :--- | :---: | :---: | :---: |
| `01_fuselage_front.stl` | Forward fuselage (nose, side intakes, canards, CG pocket, alignment pins) | `134.0 × 100.6 × 29.5` | Matte Dark Grey / Black | ~30.2 g / ~57.7 g |
| `02_fuselage_rear.stl` | Aft fuselage (wing/V-tail sockets, H-stabs, flow-through nacelles, F/A-18 nozzles) | `152.0 × 134.2 × 29.5` | Matte Dark Grey / Black | ~52.2 g / ~99.5 g |
| `03_canopy_orange.stl` | Hollow stealth bubble canopy (separate snap-in part) | `68.0 × 18.0 × 14.3` | Translucent / Gloss Orange | ~3.3 g / ~6.3 g |
| `04_wing_left.stl` | Port forward-swept main wing (integrated spar tab + sculpted LERX root) | `113.9 × 120.9 × 13.3` | Matte Gunmetal / Grey | ~3.8 g / ~7.3 g |
| `05_wing_right.stl` | Starboard forward-swept main wing (integrated spar tab + sculpted LERX root) | `113.9 × 120.9 × 13.3` | Matte Gunmetal / Grey | ~3.8 g / ~7.3 g |
| `06_vtail_left.stl` | Port canted V-tail stabilizer (with blind root tab) | `71.0 × 23.9 × 50.0` | Matte Dark Grey / Black | ~1.3 g / ~2.4 g |
| `07_vtail_right.stl` | Starboard canted V-tail stabilizer (with blind root tab) | `71.0 × 23.9 × 50.0` | Matte Dark Grey / Black | ~1.3 g / ~2.4 g |
| `08_ballast_cap.stl` | Flush belly coin-pocket cover | `25.6 × 25.6 × 2.3` | Accent Orange or Black | ~0.7 g / ~1.4 g |
| `10_fuselage_coupler.stl` | Internal structural joiner plug (locks `01` and `02` seamlessly) | `18.6 × 21.9 × 17.9` | Any | ~1.0 g / ~2.0 g |
| `09_display_stand.stl` | Desk display stand (`15.25°` climb angle) | `96.0 × 84.0 × 79.4` | Matte Black (20% infill) | ~61.6 g / ~117.5 g |

### B. 1-Piece Monocoque Version (`stl/onepiece/` inside FDM ZIP) — *For 300×300+ mm FDM Beds*

| File | Description | Exact Bounding Box (mm) | Est. Mass (LW-PLA / PLA 15%) |
| :--- | :--- | :---: | :---: |
| `valkyrie_fsw300_onepiece.stl` | Complete unified flow-through glider airframe (Rev 6.8) | `286.0 × 299.4 × 72.1` | ~88.5 g / ~168.8 g |
| `valkyrie_fsw300_ballast_cap.stl` | Flush belly coin-pocket cover | `25.6 × 25.6 × 2.3` | ~0.7 g / ~1.4 g |

### C. PA12 SLS Edition (`valkyrie-fsw300-rev6.8-sls-pack.zip`) — *Zero Trapped Powder + Reinforced `≥ 1.30 mm` Edges*
Designed specifically for powder-bed PA12 SLS printing (such as JLC3DP `3201PA-F Nylon`): every STL is verified as a **single connected shell (`0` sealed powder pockets)** with `0` self-intersections and `0` cross-part collisions, while trailing edges (`1.30 mm`) and tips (`1.65–1.75 mm`) are thickened to pass industrial SLS DFM checks cleanly.

- **9-Part Modular SLS Kit (`stl/modular_sls/`):** Complete 9-part airframe (stand excluded to keep SLS shipping compact) featuring powder-free `02_fuselage_rear_sls.stl` (`109.15 cm³`) and drop-in thickened `04/05_wing_*_thick.stl` + `06/07_vtail_*_thick.stl` (`203.9 g` empty PA12 mass; add **3–4 standard 100-won coins** in the 6.0 mm belly pocket for `SM = +4.5% to +7.0%`).
- **1-Piece SLS Airframe (`stl/onepiece/valkyrie_fsw300_onepiece_sls.stl`):** Single-shell `209.91 cm³` airframe routing the central lightening core through a smooth `Ø9.0 × 11.0 mm` powder-drain elbow hidden underneath `valkyrie_fsw300_ballast_cap.stl`.

### D. Physical PA12 SLS Build & Honest Field-Test Report (`3201PA-F` Charcoal Nylon)
Verified via a commercial 9-part PA12 SLS build (`3201PA-F` charcoal nylon airframe + contrasting white canopy):
- **Geometry & Dry-Fit (Pass):** Zero thermal warpage across the `299.4 mm` forward-swept wingspan, flush fore-aft panel seam around the internal 3-port coupler bulkhead, coplanar sculpted `3.50 mm` LERX wing roots, and unobstructed flow-through intake-to-nozzle ducts.
- **FDM-to-SLS Tolerance Note:** Because the `0.20–0.25 mm` per-side joint clearances were originally tuned for `0.4 mm` FDM nozzle swell, glass-bead-blasted PA12 SLS tabs exhibit a looser slip fit (`~0.5 mm` play). Apply 1–2 layers of thin tape along the wing and V-tail root tabs for a snug friction fit, or bond permanently with gel-type CA / epoxy adhesive.
- **Real-World Flight & Durability Findings (Honest Limitations — Read Before Printing as a Toy):**
  - **Ballistic Throw, Not True Gliding (in PA12 SLS):** At `~220 g` ballasted (`~112 g/dm²` wing loading — nearly `10×` a balsa chuck glider), even a firm adult throw travels mostly on ballistic momentum ("like throwing a sleek stone" where true aerodynamic gliding is hard to separate from throw velocity), and a young child's lower launch speed dives nose-first immediately. Treat the PA12 SLS edition primarily as a **display-grade physical prototype**; meaningful hand-launched gliding requires drastically lower mass/wing loading (e.g., ultra-lightweight foaming LW-PLA or foam with larger wing area).
  - **Thin-Surface Impact Fracture:** Despite thickening trailing edges to `1.30 mm`, the thin V-tails (`06/07`) and rear horizontal stabilizer tip snapped cleanly on hard ground impact right at the sharp `90°` blind-socket root stress risers (while the nose, canards, and main wings survived intact). Any future throwable revision needs thicker root cross-sections, generous fillets, and lower-mass wing loading.

![Physical PA12 SLS Assembled Build](./images/physical_sls_assembled_hero.jpg)

![Physical PA12 SLS 9-Part Modular Kit](./images/physical_sls_9parts_knolling.jpg)

![Post-Flight Test Durability Inspection](./images/physical_sls_flight_test_damage.jpg)

---

## 4. Aerodynamics & Flight Simulation

![Flight Simulation Report](./images/flight_simulation_report.png)

> **⚠️ Critical CG Setup:** Because of the aft twin-engine nacelle and internal duct walls, launching without nose ballast causes tail-heavy pitch-up (`SM = -1.9%`). Inserting **2 coins (~10.8 g) for LW-PLA** or **3 coins (~16.3 g) for Standard PLA / PA12 SLS** into the flush belly pocket locks the Static Margin into **`+7.0%` to `+11.2%`** with `L/D = 8.4` for crisp, high-speed hand-launched darts (`1.4 m` launch height).

| Configuration & Material | Airframe Mass | Nose Ballast | Total Mass | Static Margin | L/D Ratio | Trim Speed | Est. Glide (1.4 m toss) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Modular + LW-PLA (Foaming)** | 97.6 g | **2 coins (~10.8 g)** | **108.4 g** | +9.2% | 8.4 : 1 | **12.3 m/s** | **~7.2 m** | 🏆 **Best Overall (Lightest Modular)** |
| **1-Piece + LW-PLA (Foaming)** | 89.2 g | **2 coins (~10.8 g)** | **100.0 g** | +11.2% | 8.1 : 1 | **13.1 m/s** | **~6.7 m** | ⭐ **Most Stable Pitch Trim** |
| **Modular + Standard PLA (15%)** | 186.2 g | **3 coins (~16.3 g)** | **202.4 g** | +7.0% | 8.4 : 1 | **14.7 m/s** | **~8.8 m** | ✅ **Brisk Fast Dart (Easy Outsource)** |
| **1-Piece + Standard PLA (15%)** | 170.2 g | **3 coins (~16.3 g)** | **186.4 g** | +8.9% | 8.4 : 1 | **15.9 m/s** | **~8.2 m** | ✅ **Rigid High-Speed Throw** |
| **Modular + PA12 SLS Nylon** | 171.1 g | **3 coins (~16.3 g)** | **187.3 g** | +7.8% | 8.4 : 1 | **14.9 m/s** | **~8.3 m** | ✅ **Ultra-Durable Display + Flight** |
| Unballasted (Reference) | 97.6 g | 0 g | 97.6 g | -1.9% | 3.7 : 1 | — | Pitch-up / Stall | ❌ **Always Install Ballast** |

---

## 5. 3D Printing & Assembly Guide

### Recommended FDM Print Settings
- **Process:** **FDM strongly recommended** *(Avoid brittle standard SLA resin if you plan to throw the model—resin shatters on hard impact).*
- **Filament:** **LW-PLA** for the lowest wing loading, or **Matte PLA / PLA+** for crisp stealth panel aesthetics and durability.
- **Nozzle / Layer Height:** `0.4 mm` nozzle, `0.16 mm` (or `0.20 mm`) layer height.
- **Perimeters / Walls:** `2 walls` (`0.8 mm`).
- **Infill:** `10–15% Gyroid` for airframe parts; `20%` for `09_display_stand.stl` for weighted desk stability.

### Assembly & First Flight
1. **Dry-Fit Check:** All joints include `0.15–0.25 mm` tolerances. Lightly sand tabs with 400-grit sandpaper if your printer exhibits elephant's-foot expansion.
2. **Bonding Order (CA Gel Glue Recommended):** Insert `10_fuselage_coupler` to unite `01_fuselage_front` and `02_fuselage_rear` → insert `04`/`05` left & right main wings → insert `06`/`07` canted V-tails → seat `03_canopy_orange`.
3. **Ballast & Launch:** Place 2 coins (LW-PLA) or 3 coins (standard PLA) inside the forward belly pocket (add a tiny piece of tape to stop rattling) and close `08_ballast_cap`. Launch **level to slightly nose-down (`0°` to `-2°`)** with a firm, smooth forward toss over open grass.

---

## 6. Blender PBR Assets & 4 Custom Liveries (Download via Releases)

> Download **`valkyrie-fsw300-rev6.8-blender-pbr-pack.zip`** from [**GitHub Releases**](https://github.com/JSeo-Works/VALKYRIE-FSW-300/releases/latest) (see [`blender/README.md`](./blender/README.md) for setup details).

The archive contains **5 self-contained glTF 2.0 (`.glb`) files** with embedded **2K Albedo & Bump maps (`2048×2048`) + 1K Tangent Normal & MetallicRoughness maps (`1024×1024`)**, crisp `34°` crease-angle normals, iridescent cockpit canopies, heat-anodized burnt-titanium F/A-18 nozzles, and glowing afterburner cores—ready for instant 1-click import in Blender 3.x/4.x (`File → Import → glTF 2.0`) or Windows 3D Viewer.

![Valkyrie FSW-300 4-Livery Comparison Showcase](./images/blender_4liveries_showcase.png)

| Livery Edition | `.glb` File (inside PBR ZIP) | 2K Albedo Texture | Visual Theme |
| :--- | :--- | :--- | :--- |
| **Stealth RAM Charcoal** *(Modular & 1-Piece)* | `valkyrie_fsw300_modular_pbr.glb`<br>`valkyrie_fsw300_onepiece_pbr.glb` | `valkyrie_stealth_livery_2k.png` | Low-vis dark stealth RAM charcoal, sawtooth radome, orange tactical stripes, gold-amber canopy |
| **Arctic Aggressor** | `valkyrie_fsw300_arctic_aggressor_pbr.glb` | `valkyrie_livery_arctic_aggressor_2k.png` | Glacier white / ice-blue / polar-slate splinter camo, crimson markings, ice-sapphire canopy |
| **Crimson Ace** | `valkyrie_fsw300_crimson_ace_pbr.glb` | `valkyrie_livery_crimson_ace_2k.png` | Obsidian matte black, twin dorsal blood-crimson ace bands, brushed gold squadron chevrons |
| **Desert Viper** | `valkyrie_fsw300_desert_viper_pbr.glb` | `valkyrie_livery_desert_viper_2k.png` | Tactical desert sand / coyote brown / olive-drab splinter camo, amber-gold canopy |

For a full **Cycles studio lighting `.blend` scene** (3 cameras + dark hangar floor), extract both Release ZIPs into the same directory and run in Blender 4.0+:
```bash
blender --background --python blender/build_blender_scene.py
```

![Valkyrie FSW-300 PBR Studio Showcase](./images/blender_pbr_showcase.png)

---

## 7. Offline Interactive 3D Viewer

Download **`valkyrie-fsw300-rev6.8-offline-3d-viewer.html`** from [**GitHub Releases**](https://github.com/JSeo-Works/VALKYRIE-FSW-300/releases/latest) (or open [`viewer/valkyrie_3d_viewer.html`](./viewer/valkyrie_3d_viewer.html) locally) in any modern browser. It is 100% self-contained with zero external network dependencies and embeds all 10 real Rev 6.8 modular STL parts (`79,456` triangles) with an **Exploded View slider**, **Internal Cutaway mode**, **Through-Duct camera preset**, and **Display Stand toggle**.

---

## 8. What's Next — V2 `NGAD-350` 6th-Gen Stealth Glider *(Coming Soon)*

A failed first flight isn't the end of the runway—it's the design spec for **Mk.2**.  
Every real-world lesson from the `Valkyrie FSW-300` field test (plus my son's verdict that *swept-back wings look cooler*) is already driving a ground-up 6th-generation stealth redesign (**`NGAD-350`**, currently completing pre-print CAD & physics verification):

- **~3.3× Lower Wing Loading (Same PA12 SLS Process):** Expanding to a `350 mm` cranked-arrow Blended Wing Body (`3.75 dm²` wing area) and cutting ready-to-fly mass from `~220 g` down to **`~125–139 g` (`33–37 g/dm²`)** for genuine hand-launched gliding instead of ballistic stone flight.
- **Zero-Coin Out-of-the-Box Balance:** Eliminating external coin ballast pockets completely via natural nose/nacelle mass distribution (`SM +8.0%–8.3%` as-printed).
- **Zero Fragile Snap-In Tails:** Replacing thin `90°`-socket V-tails (`0.06×` impact SF) with toughened integral curved winglets (`A1`) or a filleted dorsal spine blade (`A2`), cutting landing root stress by **>40× (`SF >= 2.5×`)**.
- **True Straight-Through F-22 Ducts & 2D Nozzles:** Crisp angular F-22 caret intakes, straight-through twin daylight engine tunnels (`0` trapped SLS powder), projecting 2D vectoring nozzles, and **SLS-calibrated `0.12 mm` clearances** in both 1-piece and compact 2-piece split kits.

*Stay tuned for the upcoming `NGAD-350` physical build and outdoor rematch.* 🚀

---

## 9. License & Prior-Art Notice

Copyright © 2026 **JSeo-Works** ([github.com/JSeo-Works](https://github.com/orgs/JSeo-Works/repositories)).

This project is publicly released as original prior art under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (`CC BY-NC-SA 4.0`)** license. See [`LICENSE`](./LICENSE) for the full legal text.

- ✅ **Personal 3D printing, non-commercial sharing, and non-commercial remixes** are welcome with proper credit to **JSeo-Works** and under the same license.
- ❌ **Commercial use is strictly prohibited** — including selling 3D-printed models, reselling or repackaging digital STL/GLB/texture files on paid marketplaces, or using the design for commercial merchandise without prior written permission from JSeo-Works.
