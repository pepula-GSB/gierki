# -*- coding: utf-8 -*-
# SB4Life: HUD - minimapa, nazwa miejsca, zdrowie, promile i kasa. Uruchom po wczytaniu mapy i gracza.
# Połączenia są w BP_HUD_graf.txt i wkleja się je w Event Graph w BP_HUD (Ctrl+A, Delete, Ctrl+V, Compile, Save).
import json
import os
import time
import traceback
import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "hud_log.txt")
LEVEL = "/Game/SB4Life/SB4Life_StareBielsko"
DEST = "/Game/SB4Life/UI/HUD"
TRYB = "/Game/SB4Life/Gracz/Wspolne/BP_TrybGry_SB4Life"
TAG = "SB4Life_Miejsce"
OBRAZKI = ("T_HUD_mapa", "T_HUD_panel", "T_HUD_strzalka", "T_HUD_serce", "T_HUD_kieliszek", "T_HUD_miejsca", "T_HUD_licznik", "T_HUD_wskazowka")
lib = unreal.EditorAssetLibrary
bel = unreal.BlueprintEditorLibrary
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
tools = unreal.AssetToolsHelpers.get_asset_tools()


def log(s):
    unreal.log("SB4Life HUD: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def material():
    """mapka, która kręci się z kamerą: położenie i obrót podaje co klatkę BP_HUD przez MPC_HUD"""
    mel = unreal.MaterialEditingLibrary
    p = DEST + "/MPC_HUD"
    if lib.does_asset_exist(p):
        c = lib.load_asset(p)
    else:
        c = tools.create_asset("MPC_HUD", DEST, unreal.MaterialParameterCollection, unreal.MaterialParameterCollectionFactoryNew())
        v = []
        for n, w in (("Srodek", (0.5, 0.5, 0, 0)), ("Obrot", (0, -0.125, 0.178, 0))):
            q = unreal.CollectionVectorParameter()
            q.set_editor_property("parameter_name", n)
            q.set_editor_property("default_value", unreal.LinearColor(*w))
            v.append(q)
        c.set_editor_property("vector_parameters", v)
        lib.save_loaded_asset(c)
    p = DEST + "/M_HUD_mapa"
    m = lib.load_asset(p) if lib.does_asset_exist(p) else tools.create_asset("M_HUD_mapa", DEST, unreal.Material, unreal.MaterialFactoryNew())
    mel.delete_all_material_expressions(m)
    m.set_editor_property("material_domain", unreal.MaterialDomain.MD_UI)

    def e(k, x, y, **w):
        a = mel.create_material_expression(m, getattr(unreal, "MaterialExpression" + k), x, y)
        for n, z in w.items():
            a.set_editor_property(n, z)
        return a

    def l(a, b, *wej):
        if not any(mel.connect_material_expressions(a, "", b, n) for n in wej):
            raise RuntimeError("Nie łączy się %s -> %s %s, są: %s" % (a.get_name(), b.get_name(), wej, mel.get_material_expression_input_names(b)))

    od = e("Subtract", -1000, 0, const_b=0.5)
    l(e("TextureCoordinate", -1200, 0), od, "A")
    ob = e("CollectionParameter", -1200, 200, collection=c, parameter_name="Obrot")
    sr = e("CollectionParameter", -1200, 400, collection=c, parameter_name="Srodek")
    o = []
    for y, k in ((100, dict(r=True, g=True, b=False, a=False)), (250, dict(r=False, g=False, b=True, a=True))):
        ma = e("ComponentMask", -950, y, **k)
        l(ob, ma, "", "Input")
        d = e("DotProduct", -750, y)
        l(od, d, "A")
        l(ma, d, "B")
        o.append(d)
    ap = e("AppendVector", -550, 150)
    l(o[0], ap, "A")
    l(o[1], ap, "B")
    ma = e("ComponentMask", -950, 400, r=True, g=True, b=False, a=False)
    l(sr, ma, "", "Input")
    do = e("Add", -400, 200)
    l(ap, do, "A")
    l(ma, do, "B")
    t = e("TextureSample", -250, 200, texture=lib.load_asset(DEST + "/T_HUD_mapa"))
    l(do, t, "UVs", "Coordinates", "")
    po = e("Power", -50, 200, const_exponent=0.4545)       # HUD nie poprawia jasności materiału sam
    if not mel.connect_material_expressions(t, "RGB", po, "Base"):
        raise RuntimeError("Nie łączy się jasność mapki: %s" % mel.get_material_expression_input_names(po))
    if not mel.connect_material_property(po, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR):
        raise RuntimeError("Nie łączy się kolor mapki")
    mel.layout_material_expressions(m)
    mel.recompile_material(m)
    lib.save_loaded_asset(m)
    log("mapka obracana: gotowa")


def main():
    open(LOG, "w").close()
    zad = []
    for n in OBRAZKI:
        t = unreal.AssetImportTask()
        t.filename = os.path.join(HERE, "HUD", n + ".png")
        if not os.path.exists(t.filename):
            raise RuntimeError("Brak pliku: " + t.filename)
        t.destination_path = DEST
        t.automated = True
        t.replace_existing = True
        t.save = True
        zad.append(t)
    tools.import_asset_tasks(zad)
    for n in OBRAZKI:
        a = lib.load_asset(DEST + "/" + n)
        if not isinstance(a, unreal.Texture2D):
            raise RuntimeError("Nie wczytał się obrazek " + n)
        a.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_EDITOR_ICON)
        a.set_editor_property("mip_gen_settings", unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS)
        a.set_editor_property("lod_group", unreal.TextureGroup.TEXTUREGROUP_UI)
        a.set_editor_property("address_x", unreal.TextureAddress.TA_CLAMP)
        a.set_editor_property("address_y", unreal.TextureAddress.TA_CLAMP)
        a.set_editor_property("never_stream", True)
        lib.save_loaded_asset(a)
    log("obrazki: %d" % len(OBRAZKI))
    material()
    p = DEST + "/BP_HUD"
    if lib.does_asset_exist(p):
        bp = lib.load_asset(p)
    else:
        f = unreal.BlueprintFactory()
        f.set_editor_property("parent_class", unreal.HUD)
        bp = tools.create_asset("BP_HUD", DEST, unreal.Blueprint, f)
        for nazwa, typ in (("Zdrowie", "real"), ("Promile", "real"), ("Kasa", "int")):
            if not bel.add_member_variable(bp, nazwa, bel.get_basic_type_by_name(typ)):
                raise RuntimeError("Nie dodała się zmienna " + nazwa)
            bel.set_blueprint_variable_instance_editable(bp, nazwa, True)
        bel.compile_blueprint(bp)
        unreal.get_default_object(lib.load_blueprint_class(p)).set_editor_property("Zdrowie", 1.0)
        lib.save_loaded_asset(bp)
    if lib.does_asset_exist(TRYB):
        unreal.get_default_object(lib.load_blueprint_class(TRYB)).set_editor_property("hud_class", lib.load_blueprint_class(p))
        bel.compile_blueprint(lib.load_asset(TRYB))
        lib.save_loaded_asset(lib.load_asset(TRYB))
        log("HUD podpięty do trybu gry")
    else:
        log("UWAGA: najpierw uruchom sb4life_gracz.py, nie ma trybu gry")
    w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if w.get_path_name().split(".")[0] != LEVEL:
        levels.load_level(LEVEL)
    for a in actors.get_all_level_actors():
        if a.actor_has_tag(TAG):
            actors.destroy_actor(a)
    with open(os.path.join(HERE, "HUD", "hud_miejsca.json"), encoding="utf-8") as f:
        m = json.load(f)
    for k, (i, x, y, r, z) in enumerate(m["p"]):
        a = actors.spawn_actor_from_class(unreal.TargetPoint, unreal.Vector(x, y, z), unreal.Rotator(roll=0, pitch=0, yaw=0))
        a.set_actor_label("Miejsce_%03d" % (k + 1))
        a.set_folder_path("SB4Life/miejsca")
        a.set_actor_scale3d(unreal.Vector(r / 100.0, i + 1, 1))       # X = zasięg w metrach, Y = numer tabliczki
        a.tags = [TAG]
    levels.save_current_level()
    unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([bp])
    log("gotowe: miejsc %d" % len(m["p"]))


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
