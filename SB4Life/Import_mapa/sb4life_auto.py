# -*- coding: utf-8 -*-
# SB4Life: auta. Wczytuje modele, robi BP_Auto (części i zmienne) i stawia czarne Bastillo przed bramą garażu Bastuli
# oraz srebrnego Pepulota przed bramą Pepuli. Każde auto ma swoją siatkę i swój napis z nazwą.
# Połączenia są w BP_Auto_graf.txt i wkleja się je w Event Graph w BP_Auto (Ctrl+A, Delete, Ctrl+V, Compile, Save).
# Sterowanie: F wsiada i wysiada, W/S gaz, hamulec i wsteczny, A/D skręt (albo strzałki), Spacja ręczny, mysz obraca kamerę.
import os
import time
import traceback
import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "auto_log.txt")
LEVEL = "/Game/SB4Life/SB4Life_StareBielsko"
DEST = "/Game/SB4Life/Auta"
BP = DEST + "/BP_Auto"
# nazwa, środek auta (cm, ziemia + 90 + zapas), obrót; auta stoją równolegle do drogi
AUTA = (("Bastillo", (-1210.1, -2082.1, 121.0 + 105.0), 66.92), ("Pepulot", (2564.4, -3120.1, 162.0 + 105.0), 132.32))
lib = unreal.EditorAssetLibrary
bel = unreal.BlueprintEditorLibrary
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
tools = unreal.AssetToolsHelpers.get_asset_tools()
sub = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
SDL = unreal.SubobjectDataBlueprintFunctionLibrary


def log(s):
    unreal.log("SB4Life auto: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def wczytaj(AUTO):
    MODEL = DEST + "/" + AUTO
    t = unreal.AssetImportTask()
    t.filename = os.path.join(HERE, "SB4Life_%s.glb" % AUTO)
    t.destination_path = MODEL
    t.automated = True
    t.replace_existing = True
    t.save = True
    o = unreal.AssetImportTask()
    o.filename = os.path.join(HERE, "Auta", "T_Auto_%s.png" % AUTO)
    o.destination_path = MODEL
    o.automated = True
    o.replace_existing = True
    o.save = True
    for q in (t, o):
        if not os.path.exists(q.filename):
            raise RuntimeError("Brak pliku: " + q.filename)
    tools.import_asset_tasks([t, o])
    sm = {}
    for p in lib.list_assets(MODEL, recursive=True, include_folder=False):
        a = lib.load_asset(p)
        if isinstance(a, unreal.StaticMesh) and a.get_name() in (AUTO + "_nadwozie", AUTO + "_kolo"):
            sm[a.get_name()] = a
    if len(sm) != 2:
        raise RuntimeError("Nie wczytały się siatki auta, są: %s" % sorted(sm))
    for a in sm.values():
        b = a.get_editor_property("body_setup")
        if b:
            b.set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX)
        lib.save_loaded_asset(a)
    tx = lib.load_asset(MODEL + "/T_Auto_" + AUTO)
    if not isinstance(tx, unreal.Texture2D):
        raise RuntimeError("Nie wczytał się napis T_Auto_" + AUTO)
    tx.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_EDITOR_ICON)
    tx.set_editor_property("mip_gen_settings", unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS)
    tx.set_editor_property("lod_group", unreal.TextureGroup.TEXTUREGROUP_UI)
    tx.set_editor_property("never_stream", True)
    lib.save_loaded_asset(tx)
    sm = {"nadwozie": sm[AUTO + "_nadwozie"], "kolo": sm[AUTO + "_kolo"]}
    b = sm["nadwozie"].get_bounding_box()
    log(AUTO + ": %.0f x %.0f x %.0f cm" % (b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z))
    return sm, tx


def czesc(bp, rodzic, klasa, nazwa):
    h, blad = sub.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=rodzic, new_class=klasa, blueprint_context=bp))
    if not SDL.is_handle_valid(h):
        raise RuntimeError("Nie dodała się część %s: %s" % (nazwa, blad))
    sub.rename_subobject(h, unreal.Text(nazwa))
    return h, SDL.get_object(sub.k2_find_subobject_data_from_handle(h))


def nowy_bp(sm, tx):
    f = unreal.BlueprintFactory()
    f.set_editor_property("parent_class", unreal.Pawn)
    bp = tools.create_asset("BP_Auto", DEST, unreal.Blueprint, f)
    korzen = sub.k2_gather_subobject_data_for_blueprint(bp)[0]
    hk, k = czesc(bp, korzen, unreal.BoxComponent, "Kolizja")       # zastępuje pusty korzeń: po nim auto się przesuwa i zatrzymuje
    k.set_editor_property("box_extent", unreal.Vector(212, 88, 58))
    k.set_collision_profile_name("BlockAllDynamic")
    k.set_collision_response_to_channel(unreal.CollisionChannel.ECC_CAMERA, unreal.CollisionResponseType.ECR_IGNORE)
    k.set_collision_response_to_channel(unreal.CollisionChannel.ECC_PHYSICS_BODY, unreal.CollisionResponseType.ECR_IGNORE)     # butelki i inne drobiazgi nie zatrzymują auta
    k.set_editor_property("hidden_in_game", True)
    _, n = czesc(bp, hk, unreal.StaticMeshComponent, "Nadwozie")
    n.set_editor_property("static_mesh", sm["nadwozie"])
    n.set_editor_property("relative_location", unreal.Vector(0, 0, -90))
    n.set_collision_profile_name("NoCollision")
    for nazwa, x, y in (("Kolo_PL", 122, -75), ("Kolo_PP", 122, 75), ("Kolo_TL", -138, -75), ("Kolo_TP", -138, 75)):
        _, c = czesc(bp, hk, unreal.StaticMeshComponent, nazwa)
        c.set_editor_property("static_mesh", sm["kolo"])
        c.set_editor_property("relative_location", unreal.Vector(x, y, -58.5))
        c.set_editor_property("relative_rotation", unreal.Rotator(roll=0, pitch=0, yaw=180 if y > 0 else 0))
        c.set_collision_profile_name("NoCollision")
    hr, r = czesc(bp, hk, unreal.SpringArmComponent, "Ramie")
    r.set_editor_property("relative_location", unreal.Vector(0, 0, 55))
    r.set_editor_property("relative_rotation", unreal.Rotator(roll=0, pitch=-12, yaw=0))
    r.set_editor_property("target_arm_length", 620.0)
    r.set_editor_property("socket_offset", unreal.Vector(0, 0, 60))
    r.set_editor_property("use_pawn_control_rotation", False)
    r.set_editor_property("do_collision_test", True)
    r.set_editor_property("enable_camera_lag", True)
    r.set_editor_property("camera_lag_speed", 9.0)
    r.set_editor_property("enable_camera_rotation_lag", True)
    r.set_editor_property("camera_rotation_lag_speed", 7.0)
    _, kam = czesc(bp, hr, unreal.CameraComponent, "Kamera")
    kam.set_editor_property("field_of_view", 80.0)
    _, t = czesc(bp, hk, unreal.TextRenderComponent, "Napis")
    t.set_editor_property("text", unreal.Text("Wsiądź (F)"))
    t.set_editor_property("world_size", 18.0)
    t.set_editor_property("horizontal_alignment", unreal.HorizTextAligment.EHTA_CENTER)
    t.set_editor_property("text_render_color", unreal.Color(r=255, g=255, b=255, a=255))
    t.set_editor_property("relative_location", unreal.Vector(0, 0, 95))
    t.set_editor_property("visible", False)
    t.set_editor_property("cast_shadow", False)
    t.set_collision_profile_name("NoCollision")
    rz = bel.get_basic_type_by_name
    wek = bel.get_struct_type(unreal.Vector.static_struct())
    zm = [("Jedzie", rz("bool")), ("Reczny", rz("bool"))]
    zm += [(q, rz("real")) for q in ("V", "Vpop", "Gaz", "Skret", "Wk", "Yaw", "Slizg", "Stok", "Przechyl", "Obrot", "BujP", "BujR", "OdWejscia", "OdMyszy", "KamYaw", "KamPitch", "Mysz")]
    zm += [(q, wek) for q in ("Ruch", "OstPoz", "Miejsce")]
    zm += [("Postac", bel.get_object_reference_type(unreal.Character.static_class())), ("Obraz", bel.get_object_reference_type(unreal.Texture2D.static_class())), ("Nazwa", rz("string"))]
    for nazwa, typ in zm:
        if not bel.add_member_variable(bp, nazwa, typ):
            raise RuntimeError("Nie dodała się zmienna " + nazwa)
        if nazwa in ("Obraz", "Nazwa", "Mysz"):
            bel.set_blueprint_variable_instance_editable(bp, nazwa, True)
    bel.compile_blueprint(bp)
    lib.save_loaded_asset(bp)
    return bp


def main():
    open(LOG, "w").close()
    modele = {a[0]: wczytaj(a[0]) for a in AUTA}
    sm, tx = modele["Bastillo"]
    bp = lib.load_asset(BP) if lib.does_asset_exist(BP) else nowy_bp(sm, tx)
    d = unreal.get_default_object(lib.load_blueprint_class(BP))
    for k, v in (("Mysz", 0.5), ("Obraz", tx), ("Nazwa", "Bastillo"), ("KamPitch", -12.0)):
        d.set_editor_property(k, v)
    d.set_editor_property("use_controller_rotation_yaw", False)
    d.set_editor_property("auto_possess_player", unreal.AutoReceiveInput.DISABLED)
    lib.save_loaded_asset(bp)
    w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if w.get_path_name().split(".")[0] != LEVEL:
        levels.load_level(LEVEL)
    nazwy = [q[0] for q in AUTA]
    for a in actors.get_all_level_actors():
        if a.get_actor_label() in nazwy:
            actors.destroy_actor(a)
    for nazwa, miejsce, yaw in AUTA:
        m, t = modele[nazwa]
        a = actors.spawn_actor_from_class(lib.load_blueprint_class(BP), unreal.Vector(*miejsce), unreal.Rotator(roll=0, pitch=0, yaw=yaw))
        a.set_actor_label(nazwa)
        a.set_folder_path("SB4Life/auta")
        rc = a.get_editor_property("root_component")
        if not isinstance(rc, unreal.BoxComponent):
            raise RuntimeError("Korzeniem auta nie jest Kolizja (BoxComponent) - w BP_Auto przeciągnij Kolizja na DefaultSceneRoot i uruchom skrypt jeszcze raz")
        ile = 0
        for c in a.get_components_by_class(unreal.StaticMeshComponent):
            n = c.get_name()
            if n.startswith("Nadwozie"):
                c.set_static_mesh(m["nadwozie"])
                ile += 1
            elif n.startswith("Kolo_"):
                c.set_static_mesh(m["kolo"])
                ile += 1
        if ile != 5:
            raise RuntimeError("%s: podmieniono %d części zamiast 5" % (nazwa, ile))
        a.set_editor_property("Obraz", t)
        a.set_editor_property("Nazwa", nazwa)
        log("postawione: %s" % nazwa)
    levels.save_current_level()
    unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([bp])
    log("gotowe: Bastillo przed bramą garażu Bastuli, Pepulot przed bramą Pepuli")


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
