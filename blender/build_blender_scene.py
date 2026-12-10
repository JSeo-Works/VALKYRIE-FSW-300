#!/usr/bin/env python3
"""
Valkyrie FSW-300 (Rev 6.8) — Studio-Grade Blender Scene, PBR Materials & 2K Tactical Texture Generator
Builds `blender/valkyrie_fsw300_studio.blend` with:
  - All 10 real Rev 6.8 modular STLs + 1-piece monocoque STL
  - Packed 2048x2048 stealth panel-line, sawtooth RAM hatch & squadron marking livery texture
  - Multi-slot PBR materials: Matte RAM Charcoal, Brushed Titanium LERX, High-Vis Tactical Orange,
    F-22 Gold-Amber Iridescent Canopy, Heat-Anodized Burnt-Titanium F/A-18 12-Petal Nozzles,
    Soot-Blackened Corrugated Liner, Glowing Afterburner Flameholder Core, Matte Carbon Stand
  - Dark Stealth Hangar Studio Lighting + 3 Ready-to-Render Cameras + Cycles CPU Denoised Renders
"""

import math
import os
import struct
import sys

# Step 1: Generate crisp 2048x2048 Tactical Stealth Livery & Panel-Line Texture with PIL
def generate_livery_texture(tex_dir):
    from PIL import Image, ImageDraw, ImageFilter

    os.makedirs(tex_dir, exist_ok=True)
    W, H = 2048, 2048

    # Coordinate mapping: u = x_stl / 285.0 (0..1), v_bl = (y_stl + 150.0) / 300.0 (0..1)
    # PIL y_img = (1.0 - v_bl) * H  (so +Y is top of image, -Y is bottom, X runs left->right)
    def xy_to_px(x_mm, y_mm):
        u = x_mm / 285.0
        v = (y_mm + 150.0) / 300.0
        return (int(round(u * W)), int(round((1.0 - v) * H)))

    # Base stealth RAM charcoal with subtle tonal panel variation
    base = Image.new("RGB", (W, H), (34, 38, 46))
    draw = ImageDraw.Draw(base)

    # Subtle large stealth RAM tonal blocks (F-22 / F-35 light-dark composite sheen zones)
    ram_panels = [
        # Nose radome slightly darker matte grey
        [(0, -25), (38, -25), (38, 25), (0, 25)],
        # Dorsal center spine RAM panel
        [(106, -12), (242, -12), (242, 12), (106, 12)],
        # Twin dorsal engine bay access covers
        [(142, 12), (234, 12), (234, 29), (142, 29)],
        [(142, -29), (234, -29), (234, -12), (142, -12)],
        # Main wing mid-chord composite inspection boxes (left & right)
        [(148, 56), (118, 128), (138, 134), (186, 62)],
        [(148, -56), (186, -62), (138, -134), (118, -128)],
    ]
    shades = [(29, 33, 40), (40, 45, 55), (37, 42, 51), (37, 42, 51), (39, 44, 54), (39, 44, 54)]
    for poly, col in zip(ram_panels, shades):
        draw.polygon([xy_to_px(x, y) for x, y in poly], fill=col)

    # Crisp dark stealth panel seams + lighter dielectric RAM edge tape (iconic F-35 look!)
    tape_col = (54, 60, 72)
    seam_col = (16, 19, 24)

    def draw_seam(pts, width=4, tape=True):
        pxs = [xy_to_px(x, y) for x, y in pts]
        if tape:
            draw.line(pxs, fill=tape_col, width=width + 6, joint="curve")
        draw.line(pxs, fill=seam_col, width=width, joint="curve")

    # Nose radome sawtooth stealth seam (zig-zag around X=34..38)
    saw_nose = []
    for k in range(-6, 7):
        y = k * 3.0
        x = 35.5 + (2.5 if (k % 2 == 0) else -2.0)
        saw_nose.append((x, y))
    draw_seam(saw_nose, width=4, tape=True)

    # Fuselage longitudinal spine & dorsal nacelle panel lines
    for sgn in (-1, 1):
        draw_seam([(38, sgn * 10), (106, sgn * 12), (134, sgn * 14), (242, sgn * 13.8)], width=3, tape=True)
        draw_seam([(134, sgn * 14), (134, sgn * 32)], width=4, tape=True)
        draw_seam([(154, sgn * 14), (154, sgn * 36)], width=3, tape=True)
        draw_seam([(208, sgn * 14), (208, sgn * 35)], width=3, tape=True)
        draw_seam([(242, sgn * 3.5), (242, sgn * 28)], width=4, tape=True)
        # Sawtooth avionics bay hatches behind cockpit
        hatch = [(158, sgn * 16), (178, sgn * 16), (183, sgn * 22), (178, sgn * 28), (158, sgn * 28), (153, sgn * 22), (158, sgn * 16)]
        draw_seam(hatch, width=3, tape=True)

        # Forward-swept wing structural spar & aileron/flaperon control surface lines!
        draw_seam([(158, sgn * 48), (112, sgn * 144)], width=3, tape=True)   # Front spar
        draw_seam([(198, sgn * 46), (130, sgn * 144)], width=4, tape=True)   # Trailing flaperon hinge
        # Wing chordwise rib lines
        for t in (0.28, 0.56, 0.80):
            y_r = sgn * (48.0 + t * 98.0)
            le_x = 156.0 + t * (104.0 - 156.0)
            te_x = 216.0 + t * (138.0 - 216.0)
            draw_seam([(le_x + 4, y_r), (te_x - 3, y_r)], width=3, tape=False)

        # Tactical high-vis orange chevron & stripe accent on wing mid-span (clean low-vis + orange accent!)
        # Leading-edge tactical orange stripe (crisp & sleek!)
        le_stripe = [
            (151.0, sgn * 56.0), (109.0, sgn * 142.0),
            (112.5, sgn * 143.5), (154.5, sgn * 57.5),
        ]
        draw.polygon([xy_to_px(x, y) for x, y in le_stripe], fill=(238, 96, 14))

        # Subtle tactical double-chevron squadron insignia on mid-wing (low-vis titanium silver!)
        for dc in (0.0, 6.5):
            ch = [
                (148.0 + dc, sgn * 82.0),
                (140.0 + dc, sgn * 96.0),
                (144.0 + dc, sgn * 107.0),
                (147.5 + dc, sgn * 105.5),
                (144.0 + dc, sgn * 96.0),
                (151.5 + dc, sgn * 83.5),
            ]
            draw.polygon([xy_to_px(x, y) for x, y in ch], fill=(128, 138, 154))

        # Subtle orange maintenance warning diamond on dorsal spine
        dm = [(122, sgn * 6.5), (126, sgn * 9.0), (130, sgn * 6.5), (126, sgn * 4.0)]
        draw.polygon([xy_to_px(x, y) for x, y in dm], fill=(235, 98, 18))

    # Build matching bump/height map for recessed panel grooves!
    bump = Image.new("L", (W, H), 140)
    bdraw = ImageDraw.Draw(bump)
    def draw_bump_seam(pts, width=4):
        pxs = [xy_to_px(x, y) for x, y in pts]
        bdraw.line(pxs, fill=40, width=width, joint="curve")

    draw_bump_seam(saw_nose, 4)
    for sgn in (-1, 1):
        draw_bump_seam([(38, sgn * 10), (106, sgn * 12), (134, sgn * 14), (242, sgn * 13.8)], 3)
        draw_bump_seam([(134, sgn * 14), (134, sgn * 32)], 4)
        draw_bump_seam([(154, sgn * 14), (154, sgn * 36)], 3)
        draw_bump_seam([(208, sgn * 14), (208, sgn * 35)], 3)
        draw_bump_seam([(242, sgn * 3.5), (242, sgn * 28)], 4)
        hatch = [(158, sgn * 16), (178, sgn * 16), (183, sgn * 22), (178, sgn * 28), (158, sgn * 28), (153, sgn * 22), (158, sgn * 16)]
        draw_bump_seam(hatch, 3)
        draw_bump_seam([(158, sgn * 48), (112, sgn * 144)], 3)
        draw_bump_seam([(198, sgn * 46), (130, sgn * 144)], 4)
        for t in (0.28, 0.56, 0.80):
            y_r = sgn * (48.0 + t * 98.0)
            le_x = 156.0 + t * (104.0 - 156.0)
            te_x = 216.0 + t * (138.0 - 216.0)
            draw_bump_seam([(le_x + 4, y_r), (te_x - 3, y_r)], 3)

    bump = bump.filter(ImageFilter.GaussianBlur(radius=1.0))

    col_path = os.path.join(tex_dir, "valkyrie_stealth_livery_2k.png")
    bump_path = os.path.join(tex_dir, "valkyrie_panel_bump_2k.png")
    base.save(col_path, optimize=True)
    bump.save(bump_path, optimize=True)
    print(f"Generated 2K stealth textures: {col_path}, {bump_path}")
    return col_path, bump_path


def run_blender_build():
    import bpy
    import bmesh
    from mathutils import Vector, Euler

    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(repo, "blender")
    tex_dir = os.path.join(out_dir, "textures")
    os.makedirs(tex_dir, exist_ok=True)
    col_tex_path, bump_tex_path = generate_livery_texture(tex_dir)

    # Clear default scene completely
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    # Configure Cycles CPU + OpenImageDenoise (high quality, clean noise-free renders!)
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 64
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.use_denoising = True
    try:
        scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    except Exception:
        pass
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 6

    # Filmic / AgX cinematic color management
    try:
        scene.view_settings.view_transform = 'AgX'
        scene.view_settings.look = 'AgX - Punchy'
    except Exception:
        scene.view_settings.view_transform = 'Filmic'
        try:
            scene.view_settings.look = 'High Contrast'
        except Exception:
            pass
    scene.view_settings.exposure = 0.15

    # Helper to safely set Principled BSDF inputs across Blender 4.0+
    def set_bsdf(bsdf, name, val):
        if name in bsdf.inputs:
            bsdf.inputs[name].default_value = val

    # Load packed 2K textures
    img_col = bpy.data.images.load(col_tex_path, check_existing=True)
    img_col.colorspace_settings.name = 'sRGB'
    img_bump = bpy.data.images.load(bump_tex_path, check_existing=True)
    img_bump.colorspace_settings.name = 'Non-Color'

    # -------------------------------------------------------------------------
    # BUILD STUDIO PBR MATERIALS
    # -------------------------------------------------------------------------
    def make_mat(name):
        m = bpy.data.materials.new(name=name)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputMaterial')
        out.location = (650, 0)
        bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
        bsdf.location = (320, 0)
        nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
        return m, nt, bsdf, out

    # 0. Mat_Stealth_RAM_Charcoal (2K Livery + Procedural Micro-Carbon Roughness + AO Crevices + Panel Bump)
    mat_stealth, nt, bsdf, _ = make_mat("Mat_Stealth_RAM_Charcoal")
    uv = nt.nodes.new('ShaderNodeTexCoord'); uv.location = (-750, 100)
    tex_c = nt.nodes.new('ShaderNodeTexImage'); tex_c.image = img_col; tex_c.location = (-420, 260)
    tex_b = nt.nodes.new('ShaderNodeTexImage'); tex_b.image = img_bump; tex_b.location = (-420, -240)
    nt.links.new(uv.outputs['UV'], tex_c.inputs['Vector'])
    nt.links.new(uv.outputs['UV'], tex_b.inputs['Vector'])

    # Ambient Occlusion multiplies subtle dark grime into panel corners & joints!
    ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 8; ao.inputs['Distance'].default_value = 0.12
    ao.location = (-420, 500)
    mix_ao = nt.nodes.new('ShaderNodeMix'); mix_ao.data_type = 'RGBA'; mix_ao.blend_type = 'MULTIPLY'
    mix_ao.inputs['Factor'].default_value = 0.42; mix_ao.location = (-60, 260)
    nt.links.new(tex_c.outputs['Color'], mix_ao.inputs[6])
    nt.links.new(ao.outputs['Color'], mix_ao.inputs[7])
    nt.links.new(mix_ao.outputs[2], bsdf.inputs['Base Color'])

    # Micro-noise RAM coating roughness variation (0.36..0.50) + fine grain bump
    noise = nt.nodes.new('ShaderNodeTexNoise'); noise.location = (-420, -20)
    noise.inputs['Scale'].default_value = 42.0
    noise.inputs['Detail'].default_value = 8.0
    noise.inputs['Roughness'].default_value = 0.65
    nt.links.new(uv.outputs['Object'], noise.inputs['Vector'])

    mr = nt.nodes.new('ShaderNodeMapRange'); mr.location = (-120, -20)
    mr.inputs['From Min'].default_value = 0.25; mr.inputs['From Max'].default_value = 0.75
    mr.inputs['To Min'].default_value = 0.34; mr.inputs['To Max'].default_value = 0.50
    nt.links.new(noise.outputs['Fac'], mr.inputs['Value'])
    nt.links.new(mr.outputs['Result'], bsdf.inputs['Roughness'])

    # Combine panel bump + micro grit bump
    b_micro = nt.nodes.new('ShaderNodeBump'); b_micro.location = (-120, -220)
    b_micro.inputs['Strength'].default_value = 0.04; b_micro.inputs['Distance'].default_value = 0.002
    nt.links.new(noise.outputs['Fac'], b_micro.inputs['Height'])
    b_panel = nt.nodes.new('ShaderNodeBump'); b_panel.location = (90, -220)
    b_panel.inputs['Strength'].default_value = 0.22; b_panel.inputs['Distance'].default_value = 0.004
    nt.links.new(tex_b.outputs['Color'], b_panel.inputs['Height'])
    nt.links.new(b_micro.outputs['Normal'], b_panel.inputs['Normal'])
    nt.links.new(b_panel.outputs['Normal'], bsdf.inputs['Normal'])

    set_bsdf(bsdf, 'Metallic', 0.24)
    set_bsdf(bsdf, 'Specular IOR Level', 0.55)
    set_bsdf(bsdf, 'Coat Weight', 0.14)
    set_bsdf(bsdf, 'Coat Roughness', 0.28)

    # 1. Mat_Titanium_LERX_Silver (Brushed Satin Titanium Alloy on LERX Shoulders & Cowls)
    mat_silver, nt, bsdf, _ = make_mat("Mat_Titanium_LERX_Silver")
    tc = nt.nodes.new('ShaderNodeTexCoord'); tc.location = (-600, 0)
    mp = nt.nodes.new('ShaderNodeMapping'); mp.location = (-420, 0)
    mp.inputs['Scale'].default_value = (12.0, 95.0, 95.0)  # Longitudinal brushed streaks
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    ns = nt.nodes.new('ShaderNodeTexNoise'); ns.location = (-220, 0)
    ns.inputs['Scale'].default_value = 18.0; ns.inputs['Detail'].default_value = 6.0
    nt.links.new(mp.outputs['Vector'], ns.inputs['Vector'])
    mr2 = nt.nodes.new('ShaderNodeMapRange'); mr2.location = (20, -40)
    mr2.inputs['To Min'].default_value = 0.20; mr2.inputs['To Max'].default_value = 0.32
    nt.links.new(ns.outputs['Fac'], mr2.inputs['Value'])
    nt.links.new(mr2.outputs['Result'], bsdf.inputs['Roughness'])
    bmp = nt.nodes.new('ShaderNodeBump'); bmp.location = (60, -200)
    bmp.inputs['Strength'].default_value = 0.04; bmp.inputs['Distance'].default_value = 0.001
    nt.links.new(ns.outputs['Fac'], bmp.inputs['Height'])
    nt.links.new(bmp.outputs['Normal'], bsdf.inputs['Normal'])
    set_bsdf(bsdf, 'Base Color', (0.44, 0.48, 0.54, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.86)
    set_bsdf(bsdf, 'Coat Weight', 0.18)
    set_bsdf(bsdf, 'Coat Roughness', 0.18)

    # 2. Mat_Tactical_Orange (Experimental Stealth Fighter High-Vis Accent)
    mat_orange, nt, bsdf, _ = make_mat("Mat_Tactical_Orange")
    set_bsdf(bsdf, 'Base Color', (0.94, 0.24, 0.02, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.15)
    set_bsdf(bsdf, 'Roughness', 0.24)
    set_bsdf(bsdf, 'Coat Weight', 0.65)
    set_bsdf(bsdf, 'Coat Roughness', 0.10)

    # 3. Mat_Canopy_Gold_Iridescent (F-22 Raptor ITO Gold-Amber Stealth Bubble Canopy)
    mat_canopy, nt, bsdf, _ = make_mat("Mat_Canopy_Gold_Iridescent")
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.location = (-340, 120)
    lw.inputs['Blend'].default_value = 0.35
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.location = (-100, 120)
    cr.color_ramp.elements[0].position = 0.0
    cr.color_ramp.elements[0].color = (0.72, 0.22, 0.015, 1.0)   # Deep amber center
    e_mid = cr.color_ramp.elements.new(0.55)
    e_mid.color = (0.98, 0.48, 0.04, 1.0)                         # Vivid fighter gold
    cr.color_ramp.elements[-1].position = 1.0
    cr.color_ramp.elements[-1].color = (1.0, 0.80, 0.28, 1.0)     # Iridescent gold rim highlight
    nt.links.new(lw.outputs['Facing'], cr.inputs['Fac'])
    nt.links.new(cr.outputs['Color'], bsdf.inputs['Base Color'])
    set_bsdf(bsdf, 'Metallic', 0.52)
    set_bsdf(bsdf, 'Roughness', 0.05)
    set_bsdf(bsdf, 'IOR', 1.58)
    set_bsdf(bsdf, 'Coat Weight', 1.0)
    set_bsdf(bsdf, 'Coat Roughness', 0.02)

    # 4. Mat_Nozzle_Actuator_Gunmetal (Machined Titanium Actuator Collar Ring)
    mat_collar, nt, bsdf, _ = make_mat("Mat_Nozzle_Actuator_Gunmetal")
    set_bsdf(bsdf, 'Base Color', (0.28, 0.30, 0.34, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.92)
    set_bsdf(bsdf, 'Roughness', 0.24)
    set_bsdf(bsdf, 'Coat Weight', 0.15)

    # 5. Mat_Nozzle_Burnt_Titanium (Heat-Cycled Blue / Bronze / Gunmetal F/A-18 12-Petal Feathers!)
    mat_nozzle, nt, bsdf, _ = make_mat("Mat_Nozzle_Burnt_Titanium")
    tc = nt.nodes.new('ShaderNodeTexCoord'); tc.location = (-780, 100)
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); sep.location = (-580, 100)
    nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
    # Object X in scaled BU: nozzle runs X_stl=271..284 -> X_obj = (X_stl - 142)*0.01 = 1.29 .. 1.42
    mr_x = nt.nodes.new('ShaderNodeMapRange'); mr_x.location = (-380, 140)
    mr_x.inputs['From Min'].default_value = 1.28; mr_x.inputs['From Max'].default_value = 1.43
    nt.links.new(sep.outputs['X'], mr_x.inputs['Value'])

    cr_heat = nt.nodes.new('ShaderNodeValToRGB'); cr_heat.location = (-120, 160)
    cr_heat.color_ramp.elements[0].position = 0.0
    cr_heat.color_ramp.elements[0].color = (0.22, 0.23, 0.27, 1.0)   # Gunmetal hinge base
    e1 = cr_heat.color_ramp.elements.new(0.32)
    e1.color = (0.38, 0.28, 0.18, 1.0)                                # Heat-tempered bronze-gold
    e2 = cr_heat.color_ramp.elements.new(0.65)
    e2.color = (0.19, 0.21, 0.34, 1.0)                                # Anodized heat-violet/indigo
    cr_heat.color_ramp.elements[-1].position = 1.0
    cr_heat.color_ramp.elements[-1].color = (0.10, 0.14, 0.22, 1.0)   # Scorched blued-steel serrated tip
    nt.links.new(mr_x.outputs['Result'], cr_heat.inputs['Fac'])
    nt.links.new(cr_heat.outputs['Color'], bsdf.inputs['Base Color'])

    ns_n = nt.nodes.new('ShaderNodeTexNoise'); ns_n.location = (-380, -120)
    ns_n.inputs['Scale'].default_value = 55.0; ns_n.inputs['Detail'].default_value = 8.0
    nt.links.new(tc.outputs['Object'], ns_n.inputs['Vector'])
    mr_nr = nt.nodes.new('ShaderNodeMapRange'); mr_nr.location = (-120, -120)
    mr_nr.inputs['To Min'].default_value = 0.18; mr_nr.inputs['To Max'].default_value = 0.36
    nt.links.new(ns_n.outputs['Fac'], mr_nr.inputs['Value'])
    nt.links.new(mr_nr.outputs['Result'], bsdf.inputs['Roughness'])
    set_bsdf(bsdf, 'Metallic', 0.96)
    set_bsdf(bsdf, 'Coat Weight', 0.25)
    set_bsdf(bsdf, 'Coat Roughness', 0.15)

    # 6. Mat_Nozzle_Inner_Soot (Carbon-Soot Matte Ceramic/Titanium Corrugated Inner Liner)
    mat_soot, nt, bsdf, _ = make_mat("Mat_Nozzle_Inner_Soot")
    set_bsdf(bsdf, 'Base Color', (0.045, 0.042, 0.048, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.35)
    set_bsdf(bsdf, 'Roughness', 0.68)

    # 7. Mat_Afterburner_Core_Glow (Subtle Warm Jet Flameholder Afterburner Emissive Ring!)
    mat_ab, nt, bsdf, _ = make_mat("Mat_Afterburner_Core_Glow")
    set_bsdf(bsdf, 'Base Color', (0.12, 0.05, 0.02, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.5)
    set_bsdf(bsdf, 'Roughness', 0.4)
    set_bsdf(bsdf, 'Emission Color', (1.0, 0.34, 0.05, 1.0))
    set_bsdf(bsdf, 'Emission Strength', 6.5)

    # 8. Mat_Intake_Dark_Duct (Deep Stealth Matte Black S-Duct Interior)
    mat_duct, nt, bsdf, _ = make_mat("Mat_Intake_Dark_Duct")
    set_bsdf(bsdf, 'Base Color', (0.025, 0.028, 0.035, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.10)
    set_bsdf(bsdf, 'Roughness', 0.78)

    # 9. Mat_Coupler_Brushed_Ti
    mat_coupler, nt, bsdf, _ = make_mat("Mat_Coupler_Brushed_Ti")
    set_bsdf(bsdf, 'Base Color', (0.58, 0.61, 0.66, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.92)
    set_bsdf(bsdf, 'Roughness', 0.25)

    # 10. Mat_Display_Stand_Carbon
    mat_stand, nt, bsdf, _ = make_mat("Mat_Display_Stand_Carbon")
    set_bsdf(bsdf, 'Base Color', (0.045, 0.050, 0.062, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.20)
    set_bsdf(bsdf, 'Roughness', 0.35)
    set_bsdf(bsdf, 'Coat Weight', 0.35)

    ALL_MATS = [
        mat_stealth,  # 0
        mat_silver,   # 1
        mat_orange,   # 2
        mat_canopy,   # 3
        mat_collar,   # 4
        mat_nozzle,   # 5
        mat_soot,     # 6
        mat_ab,       # 7
        mat_duct,     # 8
        mat_coupler,  # 9
        mat_stand,    # 10
    ]

    # -------------------------------------------------------------------------
    # FAST DIRECT BINARY STL LOADER (Exact Vertices + Weld + Planar UV + Auto Material Slots)
    # -------------------------------------------------------------------------
    SCALE = 0.01       # 1 BU = 100mm (30cm jet = 3.00 BU wingspan)
    X_CTR = 142.0      # Center aircraft around X=0
    Z_LIFT = 0.42      # Hover cleanly above studio floor Z=0 (or sits nicely for hero shots!)

    def import_stl_part(name, stl_path, collection, offset_mm=(0.0, 0.0, 0.0), role="body"):
        with open(stl_path, "rb") as f:
            data = f.read()
        ntri = struct.unpack_from("<I", data, 80)[0]
        ox, oy, oz = offset_mm

        vmap = {}
        verts = []
        faces = []
        raw_mm = []
        pos = 84
        for _ in range(ntri):
            pos += 12
            tri = []
            for _k in range(3):
                x, y, z = struct.unpack_from("<fff", data, pos)
                pos += 12
                xm, ym, zm = x + ox, y + oy, z + oz
                # Weld exact quantized STL vertices (0.001mm precision)
                key = (int(round(xm * 1000.0)), int(round(ym * 1000.0)), int(round(zm * 1000.0)))
                vi = vmap.get(key)
                if vi is None:
                    vi = len(verts)
                    vmap[key] = vi
                    verts.append(((xm - X_CTR) * SCALE, ym * SCALE, zm * SCALE + Z_LIFT))
                    raw_mm.append((xm, ym, zm))
                tri.append(vi)
            pos += 2
            if tri[0] != tri[1] and tri[1] != tri[2] and tri[2] != tri[0]:
                faces.append(tuple(tri))

        mesh = bpy.data.meshes.new(name + "_Mesh")
        mesh.from_pydata(verts, [], faces)
        mesh.update()

        # Assign all 11 studio materials to the mesh
        for m in ALL_MATS:
            mesh.materials.append(m)

        # Create crisp top-down planar UV map matching our 2K tactical livery texture!
        uv_layer = mesh.uv_layers.new(name="UVMap")
        for poly in mesh.polygons:
            poly.use_smooth = True
            # Compute polygon centroid in original mm space for exact material zoning
            cx = cy = cz = 0.0
            for li in poly.loop_indices:
                vi = mesh.loops[li].vertex_index
                xm, ym, zm = raw_mm[vi]
                cx += xm; cy += ym; cz += zm
                uv_layer.data[li].uv = (xm / 285.0, (ym + 150.0) / 300.0)
            n = len(poly.loop_indices)
            cx /= n; cy /= n; cz /= n
            ay = abs(cy)
            nx, ny, nz = poly.normal.x, poly.normal.y, poly.normal.z

            # Assign exact material slot per zone!
            slot = 0
            if role == "canopy":
                slot = 3  # F-22 Gold-Amber Canopy
                if abs(cx - 68.0) < 1.6 and cz > 15.0:
                    slot = 0  # Subtle stealth canopy arch frame!
            elif role == "coupler":
                slot = 9
            elif role == "stand":
                slot = 10
            elif role == "wing":
                slot = 0
                if ay < 47.0 and cx < 162.0:
                    slot = 1  # Brushed titanium LERX root
                if ay > 144.8:
                    slot = 2  # High-vis orange wingtip cap!
            elif role == "vtail":
                slot = 0
                if cz > 51.5:
                    slot = 2  # High-vis orange V-tail flat top!
            else:
                # Fuselage (front / rear / onepiece)
                slot = 0
                # Integrated canopy on onepiece
                if role == "onepiece" and 38.0 < cx < 105.0 and ay < 9.2 and cz > 14.3:
                    slot = 3
                # Brushed titanium LERX shoulder cheeks & intake cowl sides
                if 76.0 < cx < 162.0 and 18.5 < ay < 39.0 and cz > -10.5:
                    slot = 1
                # Compact canard orange tips
                if ay > 44.5 and 98.0 < cx < 118.0:
                    slot = 2
                # Rear horizontal stabilizer orange outer tips
                if ay > 60.5 and cx > 250.0:
                    slot = 2
                # Onepiece wingtip & V-tail tips
                if role == "onepiece":
                    if ay > 144.8:
                        slot = 2
                    if cz > 51.5 and cx > 220.0:
                        slot = 2
                # Enlarged Ø18.2mm F/A-18 Twin Turkey-Feather Nozzles (center Y=±12.6, Z=+0.2)
                r_noz = math.hypot(ay - 12.6, cz - 0.20)
                if cx > 268.0 and r_noz < 9.45 and ay > 3.2:
                    if cx < 271.5 and r_noz > 7.4:
                        slot = 4  # Machined gunmetal actuator collar
                    elif r_noz > 6.85:
                        slot = 5  # Heat-anodized burnt-titanium 12-petal turkey feathers!
                    elif cx < 271.8 and r_noz < 6.45:
                        slot = 7  # Glowing afterburner flameholder ring!
                    else:
                        slot = 6  # Carbon-soot corrugated inner liner!
                # Deep stealth matte black inside open S-duct bores
                elif 79.0 < cx < 268.5 and 6.0 < ay < 28.0 and -10.8 < cz < 5.5:
                    if abs(nx) < 0.45 and (ny * (1.0 if cy >= 0 else -1.0) < -0.15 or (cx > 240.0 and r_noz < 7.2)):
                        slot = 8

            poly.material_index = slot

        # Crisp stealth creases: auto-smooth at 34 degrees
        if hasattr(mesh, "use_auto_smooth"):
            mesh.use_auto_smooth = True
            mesh.auto_smooth_angle = math.radians(34.0)

        obj = bpy.data.objects.new(name, mesh)
        collection.objects.link(obj)
        return obj

    # Create clean organized Outliner collections
    col_mod = bpy.data.collections.new("01_Valkyrie_Modular_10Part")
    col_one = bpy.data.collections.new("02_Valkyrie_Onepiece")
    col_std = bpy.data.collections.new("03_Display_Stand")
    col_env = bpy.data.collections.new("04_Studio_Lighting_Cameras")
    for c in (col_mod, col_one, col_std, col_env):
        scene.collection.children.link(c)

    # Import all 10 real Rev 6.8 modular STLs
    mod_parts = [
        ("01_Fuselage_Front",   "stl/modular/01_fuselage_front.stl",   (0, 0, 0),          "body"),
        ("02_Fuselage_Rear",    "stl/modular/02_fuselage_rear.stl",    (0, 0, 0),          "body"),
        ("03_Canopy_Gold",      "stl/modular/03_canopy_orange.stl",    (0, 0, 0),          "canopy"),
        ("04_Wing_Left",        "stl/modular/04_wing_left.stl",        (0, 0, 0),          "wing"),
        ("05_Wing_Right",       "stl/modular/05_wing_right.stl",       (0, 0, 0),          "wing"),
        ("06_VTail_Left",       "stl/modular/06_vtail_left.stl",       (0, 0, 0),          "vtail"),
        ("07_VTail_Right",      "stl/modular/07_vtail_right.stl",      (0, 0, 0),          "vtail"),
        ("08_Ballast_Cap",      "stl/modular/08_ballast_cap.stl",      (72.0, 0, -11.2),   "body"),
        ("10_Fuselage_Coupler", "stl/modular/10_fuselage_coupler.stl", (0, 0, 0),          "coupler"),
    ]
    for nm, rel, off, role in mod_parts:
        import_stl_part(nm, os.path.join(repo, rel), col_mod, off, role)

    # Import display stand into its own collection (toggleable in Outliner!)
    stand_obj = import_stl_part("09_Display_Stand", os.path.join(repo, "stl/modular/09_display_stand.stl"),
                                col_std, (148.0, 0.0, -112.0), "stand")
    stand_obj.hide_viewport = True
    stand_obj.hide_render = True

    # Import 1-piece monocoque into its own collection (toggleable in Outliner!)
    op_obj = import_stl_part("Valkyrie_Onepiece_Monocoque",
                             os.path.join(repo, "stl/onepiece/valkyrie_fsw300_onepiece.stl"),
                             col_one, (0, 0, 0), "onepiece")
    op_obj.hide_viewport = True
    op_obj.hide_render = True

    # -------------------------------------------------------------------------
    # DARK STEALTH HANGAR STUDIO FLOOR + PROCEDURAL REFLECTIVE CONCRETE/GRID
    # -------------------------------------------------------------------------
    bpy.ops.mesh.primitive_plane_add(size=36.0, location=(0.0, 0.0, 0.0))
    floor = bpy.context.active_object
    floor.name = "Studio_Hangar_Floor"
    for c in list(floor.users_collection):
        c.objects.unlink(floor)
    col_env.objects.link(floor)

    mat_floor, nt, bsdf, _ = make_mat("Mat_Hangar_Floor")
    tc = nt.nodes.new('ShaderNodeTexCoord'); tc.location = (-600, 0)
    ns_f = nt.nodes.new('ShaderNodeTexNoise'); ns_f.location = (-360, 0)
    ns_f.inputs['Scale'].default_value = 3.5; ns_f.inputs['Detail'].default_value = 8.0
    nt.links.new(tc.outputs['Object'], ns_f.inputs['Vector'])
    mr_f = nt.nodes.new('ShaderNodeMapRange'); mr_f.location = (-100, 0)
    mr_f.inputs['To Min'].default_value = 0.14; mr_f.inputs['To Max'].default_value = 0.34
    nt.links.new(ns_f.outputs['Fac'], mr_f.inputs['Value'])
    nt.links.new(mr_f.outputs['Result'], bsdf.inputs['Roughness'])
    set_bsdf(bsdf, 'Base Color', (0.020, 0.024, 0.032, 1.0))
    set_bsdf(bsdf, 'Metallic', 0.18)
    set_bsdf(bsdf, 'Specular IOR Level', 0.65)
    floor.data.materials.append(mat_floor)

    # -------------------------------------------------------------------------
    # CINEMATIC STUDIO WORLD + 4-POINT DRAMATIC FIGHTER LIGHTING
    # -------------------------------------------------------------------------
    world = bpy.data.worlds.new("Stealth_Studio_World")
    scene.world = world
    world.use_nodes = True
    wnt = world.node_tree
    wnt.nodes.clear()
    wout = wnt.nodes.new('ShaderNodeOutputWorld'); wout.location = (400, 0)
    wbg = wnt.nodes.new('ShaderNodeBackground'); wbg.location = (160, 0)
    wbg.inputs['Strength'].default_value = 0.55
    wtc = wnt.nodes.new('ShaderNodeTexCoord'); wtc.location = (-500, 0)
    wsep = wnt.nodes.new('ShaderNodeSeparateXYZ'); wsep.location = (-320, 0)
    wcr = wnt.nodes.new('ShaderNodeValToRGB'); wcr.location = (-100, 0)
    wcr.color_ramp.elements[0].position = 0.0
    wcr.color_ramp.elements[0].color = (0.012, 0.016, 0.025, 1.0)
    e_hor = wcr.color_ramp.elements.new(0.22)
    e_hor.color = (0.045, 0.062, 0.095, 1.0)
    wcr.color_ramp.elements[-1].position = 0.85
    wcr.color_ramp.elements[-1].color = (0.020, 0.030, 0.052, 1.0)
    wnt.links.new(wtc.outputs['Generated'], wsep.inputs['Vector'])
    wnt.links.new(wsep.outputs['Z'], wcr.inputs['Fac'])
    wnt.links.new(wcr.outputs['Color'], wbg.inputs['Color'])
    wnt.links.new(wbg.outputs['Background'], wout.inputs['Surface'])

    def aim_at(obj, target):
        direction = Vector(target) - obj.location
        obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()

    def add_area_light(name, loc, target, energy, size, color, size_y=None):
        ldata = bpy.data.lights.new(name=name, type='AREA')
        ldata.energy = energy
        ldata.color = color
        if size_y is not None:
            ldata.shape = 'RECTANGLE'
            ldata.size = size
            ldata.size_y = size_y
        else:
            ldata.shape = 'DISK'
            ldata.size = size
        lobj = bpy.data.objects.new(name, ldata)
        col_env.objects.link(lobj)
        lobj.location = Vector(loc)
        aim_at(lobj, target)
        return lobj

    # Overhead long studio softbox strip (creates sleek aircraft specular highlight down the spine!)
    add_area_light("Light_Overhead_Strip", (0.1, -0.3, 3.6), (0.0, 0.0, 0.42), 260.0, 4.2, (0.95, 0.97, 1.0), size_y=1.1)
    # Front-Left Key Softbox (sculpts nose, gold canopy & forward-swept wing)
    add_area_light("Light_Key_FrontLeft", (-3.0, -3.2, 2.3), (-0.1, 0.0, 0.44), 320.0, 2.4, (1.0, 0.94, 0.88))
    # Rear-Right Cool Rim Light (makes stealth chines, V-tails & burnt-titanium nozzles POP!)
    add_area_light("Light_Rim_Cyan_Rear", (3.2, 2.6, 1.7), (0.5, 0.0, 0.45), 240.0, 2.0, (0.58, 0.80, 1.0))
    # Warm Rear Nozzle Fill (highlights the 12-petal F/A-18 turkey-feather relief!)
    add_area_light("Light_Nozzle_Warm_Fill", (2.6, -1.6, 0.85), (1.30, 0.0, 0.42), 95.0, 1.2, (1.0, 0.78, 0.56))
    # Subtle twin orange afterburner point lights right inside the nozzle throats!
    for sgn, tag in ((-1, "L"), (1, "R")):
        pdata = bpy.data.lights.new(name=f"Light_Afterburner_{tag}", type='POINT')
        pdata.energy = 12.0
        pdata.color = (1.0, 0.36, 0.06)
        pdata.shadow_soft_size = 0.04
        pobj = bpy.data.objects.new(f"Light_Afterburner_{tag}", pdata)
        col_env.objects.link(pobj)
        pobj.location = Vector((1.34, sgn * 0.126, Z_LIFT + 0.002))

    # -------------------------------------------------------------------------
    # 3 READY-TO-RENDER STUDIO CAMERAS
    # -------------------------------------------------------------------------
    def add_camera(name, loc, target, lens=55.0):
        cdata = bpy.data.cameras.new(name)
        cdata.lens = lens
        cdata.clip_start = 0.01
        cdata.clip_end = 100.0
        cobj = bpy.data.objects.new(name, cdata)
        col_env.objects.link(cobj)
        cobj.location = Vector(loc)
        aim_at(cobj, target)
        return cobj

    cam_hero = add_camera("Cam_Hero_Front34", (-2.65, -2.55, 1.48), (0.05, 0.0, 0.44), lens=50.0)
    cam_rear = add_camera("Cam_Rear_Nozzles", (2.65, 1.45, 0.92), (0.68, 0.0, 0.46), lens=58.0)
    cam_top  = add_camera("Cam_Top_Planform", (0.02, 0.0, 5.20), (0.02, 0.0, 0.42), lens=58.0)
    cam_top.rotation_euler = Euler((0.0, 0.0, -math.pi / 2.0), 'XYZ')

    scene.camera = cam_hero

    # Pack all external 2K textures inside the .blend so it's 100% portable on any PC!
    bpy.ops.file.pack_all()
    blend_path = os.path.join(out_dir, "valkyrie_fsw300_studio.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)
    print(f"Saved packed studio Blender file: {blend_path}")

    # Render 2 cinematic studio previews (Front 3/4 Hero + Rear F/A-18 Afterburner Nozzles!)
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'

    renders_dir = os.path.join(repo, "renders")
    os.makedirs(renders_dir, exist_ok=True)

    scene.camera = cam_hero
    scene.render.filepath = os.path.join(renders_dir, "blender_studio_hero_front.png")
    bpy.ops.render.render(write_still=True)

    scene.camera = cam_rear
    scene.render.filepath = os.path.join(renders_dir, "blender_studio_rear_nozzles.png")
    bpy.ops.render.render(write_still=True)

    # Restore hero camera as default and re-save
    scene.camera = cam_hero
    bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)
    print("Blender Cycles studio renders complete!")


if __name__ == "__main__":
    run_blender_build()
