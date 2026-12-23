# -*- coding: utf-8 -*-
# SB4Life: przedmioty do podnoszenia i rzucania. Uruchom po sb4life_gracz.py.
# Wczytuje butelkę i odłamki, robi od nowa BP_Rzucanie (napis "Podnieś (E)", 8 odłamków, zmienne), stawia go na mapie i rozkłada kilka pustych butelek.
# Rzucona butelka rozbija się o wszystko; trafiona postać (NPC) przewraca się na ziemię.
# Połączenia są w BP_Rzucanie_graf.txt i wkleja się je w Event Graph w BP_Rzucanie (Ctrl+A, Delete, Ctrl+V, Compile, Save).
# Sterowanie: E podnosi przedmiot spod nóg, prawy przycisk myszy celuje, lewy rzuca (bez celowania rzuca przed siebie), G odkłada.
# Każdy obiekt ze znacznikiem (Tag) SB4Life_Przedmiot i włączoną fizyką da się podnieść. Butelkę skopiowaną w edytorze (Alt + przeciągnięcie) też.
import math
import os
import re
import time
import traceback
import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "rzucanie_log.txt")
LEVEL = "/Game/SB4Life/SB4Life_StareBielsko"
WSP = "/Game/SB4Life/Gracz/Wspolne"
BP = WSP + "/BP_Rzucanie"
MODEL = "/Game/SB4Life/Przedmioty/Butelka"
TAG = "SB4Life_Przedmiot"
NPC = ("Kamyk", "Bastula", "Sordyl", "PCK", "Matew", "Pepula", "Wladys")      # kto po przewróceniu wstaje
TAG_POSTAC = "SB4Life_Postac"      # NPC z sb4life_postacie.py: trafiony butelką przewraca się
# nazwa, x, y (cm); wysokość skrypt bierze z terenu. Leżąca = na boku
BUTELKI = (
    ("Butelka_1", 21225.0, -17470.0, False),     # przy Matewie
    ("Butelka_2", 21250.0, -17560.0, True),
    ("Butelka_3", 21620.0, -17660.0, False),     # przy PCK
    ("Butelka_4", 21700.0, -17640.0, True),
    ("Butelka_5", -1420.0, -1985.0, False),      # u Bastuli, przy bramie
)
lib = unreal.EditorAssetLibrary
bel = unreal.BlueprintEditorLibrary
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
tools = unreal.AssetToolsHelpers.get_asset_tools()
sub = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
SDL = unreal.SubobjectDataBlueprintFunctionLibrary


def log(s):
    unreal.log("SB4Life rzucanie: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def wczytaj():
    t = unreal.AssetImportTask()
    t.filename = os.path.join(HERE, "Przedmioty", "SB4Life_Butelka.glb")
    t.destination_path = MODEL
    t.automated = True
    t.replace_existing = True
    t.save = True
    if not os.path.exists(t.filename):
        raise RuntimeError("Brak pliku: " + t.filename)
    tools.import_asset_tasks([t])
    sm = [a for a in (lib.load_asset(p) for p in lib.list_assets(MODEL, recursive=True, include_folder=False)) if isinstance(a, unreal.StaticMesh)]
    if not sm:
        raise RuntimeError("Nie wczytała się butelka")
    m = sm[0]
    es = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
    es.remove_collisions(m)
    es.add_simple_collisions(m, unreal.ScriptCollisionShapeType.CAPSULE)    # kapsuła: turla się jak butelka
    lib.save_loaded_asset(m)
    b = m.get_bounding_box()
    log("butelka %s: %.1f x %.1f x %.1f cm" % (m.get_name(), b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z))
    return m


def odlamki():
    t = unreal.AssetImportTask()
    t.filename = os.path.join(HERE, "Przedmioty", "SB4Life_Odlamki.glb")
    t.destination_path = MODEL + "/Odlamki"
    t.automated = True
    t.replace_existing = True
    t.save = True
    if not os.path.exists(t.filename):
        raise RuntimeError("Brak pliku: " + t.filename)
    tools.import_asset_tasks([t])
    sm = sorted([a for a in (lib.load_asset(p) for p in lib.list_assets(MODEL + "/Odlamki", recursive=True, include_folder=False)) if isinstance(a, unreal.StaticMesh)], key=lambda a: a.get_name())
    if len(sm) < 4:
        raise RuntimeError("Nie wczytały się odłamki, są: %s" % [a.get_name() for a in sm])
    es = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
    for a in sm:
        es.remove_collisions(a)
        es.add_simple_collisions(a, unreal.ScriptCollisionShapeType.BOX)
        lib.save_loaded_asset(a)
    log("odłamki: " + ", ".join(a.get_name() for a in sm))
    return sm


def ciezar(pa):
    """ciężar w tułowiu, lekkie ręce i nogi: przewrócona postać kładzie się na plecy albo brzuch, a nie zostaje na boku"""
    try:
        n = 0
        for bs in pa.get_editor_property("skeletal_body_setups"):
            b = re.sub(r"_\d+$", "", str(bs.get_editor_property("bone_name"))).split("_")[-1].split(":")[-1]
            sk = 3.0 if b in ("Hips", "Spine", "Spine1", "Spine2") else (1.0 if b in ("Neck", "Head") else 0.5)
            bi = bs.get_editor_property("default_instance")
            bi.set_editor_property("mass_scale", sk)
            bi.set_editor_property("angular_damping", 0.6)
            bs.set_editor_property("default_instance", bi)
            n += 1
        lib.save_loaded_asset(pa)
        log("%s: ciężar ustawiony na %d częściach" % (pa.get_name(), n))
    except Exception as e:
        log("%s: nie ustawiłem ciężaru (%s), zostaje samo obracanie na plecy/brzuch" % (pa.get_name(), e))


def postacie_do_przewracania():
    """NPC przewraca się jak szmaciana lalka: potrzebuje bryły fizycznej (Physics Asset) na swoim modelu"""
    ok, bez = [], []
    gm = unreal.get_default_object(lib.load_blueprint_class(WSP + "/BP_TrybGry_SB4Life"))
    kto = gm.get_editor_property("default_pawn_class").get_name().replace("BP_Gracz_", "").replace("_C", "")
    for a in actors.get_all_level_actors():
        n = a.get_actor_label()
        if not n.startswith("NPC_") and not a.actor_has_tag(TAG_POSTAC):
            continue
        tagi = [t for t in a.tags if str(t) != TAG_POSTAC]
        if n == "NPC_" + kto:            # tą postacią grasz, jej kopia NPC jest schowana: butelka ma przez nią przelatywać
            a.set_editor_property("tags", tagi)
            continue
        a.set_editor_property("tags", tagi + [unreal.Name(TAG_POSTAC)])
        c = a.get_component_by_class(unreal.SkeletalMeshComponent)
        if c is None:
            continue
        try:
            sk = c.get_editor_property("skeletal_mesh_asset")
        except Exception:
            sk = c.get_editor_property("skeletal_mesh")
        if sk is None:
            continue
        if sk.get_editor_property("physics_asset") is None:
            try:
                f = unreal.PhysicsAssetFactory()
                f.set_editor_property("target_skeletal_mesh", sk)
                pa = tools.create_asset("PA_" + sk.get_name(), sk.get_path_name().rsplit("/", 1)[0], unreal.PhysicsAsset, f)
                if pa:
                    sk.set_editor_property("physics_asset", pa)
                    lib.save_loaded_asset(pa)
                    lib.save_loaded_asset(sk)
            except Exception as e:
                log("%s: nie udało się zrobić Physics Asset: %s" % (a.get_actor_label(), e))
        pa = sk.get_editor_property("physics_asset")
        if pa:
            ciezar(pa)
        (ok if pa else bez).append(a.get_actor_label())
    log("przewracają się: %s" % ", ".join(ok))
    if bez:
        log("UWAGA: bez Physics Asset (nie przewrócą się): %s" % ", ".join(bez))


def dane_postaci(rz_aktor, npc, kto):
    """do BP_Rzucanie na mapie: dla każdej postaci jej aktor, animacje wstawania i stania, kości, kolizja, kierunek modelu, biodra w 1. klatce"""
    for n in NPC:
        a = npc.get("NPC_" + n)
        if a is None or n == kto:
            rz_aktor.set_editor_property("N_" + n, None)
            log("%s: %s" % (n, "tą postacią grasz" if n == kto else "nie ma jej na mapie"))
            continue
        c = a.get_component_by_class(unreal.SkeletalMeshComponent)
        try:
            sk = c.get_editor_property("skeletal_mesh_asset")
        except Exception:
            sk = c.get_editor_property("skeletal_mesh")
        kat = sk.get_path_name().rsplit("/", 1)[0]
        ruchy = [x for x in (lib.load_asset(p) for p in lib.list_assets(kat, recursive=True, include_folder=False)) if isinstance(x, unreal.AnimSequence)]
        def ruch(k):
            r = [x for x in ruchy if x.get_name().lower().endswith(k.lower())]
            if not r:
                raise RuntimeError("%s nie ma animacji %s. Wgraj nowy SB4Life_%s.glb i uruchom sb4life_postacie.py" % (n, k, n))
            return r[0]
        wp, wb, st = ruch("Wstaje_plecy"), ruch("Wstaje_brzuch"), ruch("Stoi")
        sz = sk.get_editor_property("skeleton")
        kosci = [str(x) for x in sz.get_reference_pose().get_bone_names()]
        def k(b):
            for q in kosci:
                if re.sub(r"_\d+$", "", q).split("_")[-1].split(":")[-1] == b:
                    return q
            raise RuntimeError("%s: nie ma kości %s" % (n, b))
        kh, kg, kl, kr, ks = k("Hips"), k("Head"), k("LeftUpLeg"), k("RightUpLeg"), k("Spine2")
        W = unreal.AnimPoseSpaces.WORLD
        try:
            ref = sz.get_reference_pose()
            st_, pa_ = ref.get_bone_pose(k("LeftFoot"), W).translation, ref.get_bone_pose(k("LeftToeBase"), W).translation
            yo = math.degrees(math.atan2(pa_.y - st_.y, pa_.x - st_.x))
            hp = []
            for an_ in (wp, wb):
                p = unreal.AnimPoseExtensions.get_anim_pose_at_time(an_, 0.0, unreal.AnimPoseEvaluationOptions()).get_bone_pose(kh, W).translation
                hp.append(unreal.Vector(p.x, p.y, 0))
        except Exception as e:           # zapas: modele patrzą wzdłuż +Y, biodra 35 cm za / przed punktem
            log("%s: nie odczytałem pozy (%s), biorę wartości zapasowe" % (n, e))
            yo, hp = 90.0, [unreal.Vector(0, -35, 0), unreal.Vector(0, 35, 0)]
        for nazwa, v in (("N_", a), ("WP_", wp), ("WB_", wb), ("ST_", st), ("KH_", unreal.Name(kh)), ("KG_", unreal.Name(kg)), ("KL_", unreal.Name(kl)), ("KR_", unreal.Name(kr)), ("KS_", unreal.Name(ks)),
                         ("PR_", unreal.Name(str(c.get_collision_profile_name()))), ("YO_", yo), ("HP_", hp[0]), ("HB_", hp[1])):
            rz_aktor.set_editor_property(nazwa + n, v)
        log("%s: wstaje (przód modelu %.0f°, biodra %s / %s)" % (n, yo, hp[0], hp[1]))


def czesc(bp, rodzic, klasa, nazwa):
    h, blad = sub.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=rodzic, new_class=klasa, blueprint_context=bp))
    if not SDL.is_handle_valid(h):
        raise RuntimeError("Nie dodała się część %s: %s" % (nazwa, blad))
    sub.rename_subobject(h, unreal.Text(nazwa))
    return h, SDL.get_object(sub.k2_find_subobject_data_from_handle(h))


def nowy_bp(odl):
    if lib.does_asset_exist(BP):
        lib.delete_asset(BP)
    f = unreal.BlueprintFactory()
    f.set_editor_property("parent_class", unreal.Actor)
    bp = tools.create_asset("BP_Rzucanie", WSP, unreal.Blueprint, f)
    korzen = sub.k2_gather_subobject_data_for_blueprint(bp)[0]
    _, t = czesc(bp, korzen, unreal.TextRenderComponent, "Napis")
    t.set_editor_property("text", unreal.Text("Podnieś (E)"))
    t.set_editor_property("world_size", 9.0)
    t.set_editor_property("horizontal_alignment", unreal.HorizTextAligment.EHTA_CENTER)
    t.set_editor_property("text_render_color", unreal.Color(r=255, g=255, b=255, a=255))
    t.set_editor_property("visible", False)
    t.set_editor_property("cast_shadow", False)
    t.set_collision_profile_name("NoCollision")
    for i in range(8):           # odłamki po rozbiciu: schowane, bez fizyki, dopóki butelka się nie rozbije
        _, o = czesc(bp, korzen, unreal.StaticMeshComponent, "Odl_%d" % i)
        o.set_editor_property("static_mesh", odl[i % len(odl)])
        o.set_collision_profile_name("PhysicsActor")
        for kanal in (unreal.CollisionChannel.ECC_PAWN, unreal.CollisionChannel.ECC_VISIBILITY, unreal.CollisionChannel.ECC_CAMERA):
            o.set_collision_response_to_channel(kanal, unreal.CollisionResponseType.ECR_IGNORE)
        o.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        o.set_editor_property("visible", False)
        o.set_editor_property("cast_shadow", False)
    rz = bel.get_basic_type_by_name
    zm = [("Trzymany", bel.get_object_reference_type(unreal.Actor.static_class())), ("Celuj", rz("bool")), ("Cel", rz("real")), ("Dl0", rz("real")),
          ("Off0", bel.get_struct_type(unreal.Vector.static_struct()))] + [(q, rz("name")) for q in ("Kosc", "KoscPalec", "KoscKciuk")]
    for nazwa, typ in zm:
        if not bel.add_member_variable(bp, nazwa, typ):
            raise RuntimeError("Nie dodała się zmienna " + nazwa)
        if nazwa.startswith("Kosc"):
            bel.set_blueprint_variable_instance_editable(bp, nazwa, True)
    an = bel.get_object_reference_type(unreal.AnimSequenceBase.static_class())
    wek = bel.get_struct_type(unreal.Vector.static_struct())
    for n in NPC:            # na każdą postać: kto, animacje, kości, kolizja, kierunek modelu, biodra na starcie wstawania, stan
        for nazwa, typ in [("N_", bel.get_object_reference_type(unreal.Actor.static_class())), ("WP_", an), ("WB_", an), ("ST_", an), ("KH_", rz("name")), ("KG_", rz("name")),
                           ("KL_", rz("name")), ("KR_", rz("name")), ("KS_", rz("name")), ("PR_", rz("name")), ("YO_", rz("real")), ("HP_", wek), ("HB_", wek), ("CzasL_", rz("real")), ("Faza_", rz("real")), ("Plecy_", rz("bool"))]:
            if not bel.add_member_variable(bp, nazwa + n, typ):
                raise RuntimeError("Nie dodała się zmienna " + nazwa + n)
            bel.set_blueprint_variable_instance_editable(bp, nazwa + n, True)
    zmienne_rzutu(bp)
    lib.save_loaded_asset(bp)
    return bp


def zmienne_rzutu(bp):
    """zmienne animacji rzutu; dokłada je też do BP_Rzucanie zrobionego wcześniejszą wersją skryptu"""
    rz = bel.get_basic_type_by_name
    wek = bel.get_struct_type(unreal.Vector.static_struct())
    for nazwa, typ in (("Rzuca", rz("bool")), ("CelujR", rz("bool")), ("CzasR", rz("real")), ("Anim", bel.get_object_reference_type(unreal.AnimSequenceBase.static_class())),
                       ("Leci", bel.get_object_reference_type(unreal.Actor.static_class())), ("PozPop", wek), ("VPop", wek), ("CzasLotu", rz("real")), ("CzasOdl", rz("real")),
                       ("OdlWid", rz("bool")), ("Traf", rz("bool")), ("Uderza", rz("bool"))) + tuple((q, wek) for q in ("TH", "TG", "TL", "TR")):
        if bel.add_member_variable(bp, nazwa, typ) and nazwa == "Anim":
            bel.set_blueprint_variable_instance_editable(bp, nazwa, True)
    bel.compile_blueprint(bp)


def kosci_reki():
    """kość prawej dłoni, środkowego palca i kciuka gracza (te same nazwy co w sb4life_gracz.py)"""
    gm = unreal.get_default_object(lib.load_blueprint_class(WSP + "/BP_TrybGry_SB4Life"))
    d = unreal.get_default_object(gm.get_editor_property("default_pawn_class"))
    m = d.get_editor_property("mesh")
    try:
        sk = m.get_editor_property("skeletal_mesh_asset")
    except Exception:
        sk = m.get_editor_property("skeletal_mesh")
    kosci = [str(x) for x in sk.get_editor_property("skeleton").get_reference_pose().get_bone_names()]

    def k(n):
        for b in kosci:
            if re.sub(r"_\d+$", "", b).split("_")[-1].split(":")[-1] == n:
                return b
        raise RuntimeError("Gracz nie ma kości " + n)
    kto = gm.get_editor_property("default_pawn_class").get_name().replace("BP_Gracz_", "").replace("_C", "")
    an = [a for a in (lib.load_asset(p) for p in lib.list_assets("/Game/SB4Life/Gracz/%s/Model" % kto, recursive=True, include_folder=False)) if isinstance(a, unreal.AnimSequence) and a.get_name().endswith("Rzut")]
    if not an:
        raise RuntimeError("Postać %s nie ma animacji rzutu. Wgraj nowy Gracz_%s.glb i uruchom sb4life_gracz.py" % (kto, kto))
    return k("RightHand"), k("RightHandMiddle1"), k("RightHandThumb1"), an[0]


def grunt(w, x, y):
    h = unreal.SystemLibrary.line_trace_single(w, unreal.Vector(x, y, 3000), unreal.Vector(x, y, -3000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
    if h is None:
        return None
    t = h.to_tuple()
    if not t[0]:
        return None
    return t[5].z


def main():
    open(LOG, "w").close()
    m = wczytaj()
    odl = odlamki()
    for a in actors.get_all_level_actors():         # BP robiony zawsze od nowa, więc najpierw zdejmij go z mapy
        if a.get_actor_label() == "Rzucanie":
            actors.destroy_actor(a)
    bp = nowy_bp(odl)
    dl, pa, kc, an = kosci_reki()
    d = unreal.get_default_object(lib.load_blueprint_class(BP))
    for k_, v in (("Kosc", dl), ("KoscPalec", pa), ("KoscKciuk", kc)):
        d.set_editor_property(k_, unreal.Name(v))
    d.set_editor_property("Anim", an)
    lib.save_loaded_asset(bp)
    log("ręka gracza: %s, %s, %s, animacja %s (%.2f s)" % (dl, pa, kc, an.get_name(), an.get_play_length()))
    w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if w.get_path_name().split(".")[0] != LEVEL:
        levels.load_level(LEVEL)
        w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    postacie_do_przewracania()
    jest = {a.get_actor_label(): a for a in actors.get_all_level_actors()}
    a = actors.spawn_actor_from_class(lib.load_blueprint_class(BP), unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=0, yaw=0))
    a.set_actor_label("Rzucanie")
    a.set_folder_path("SB4Life")
    gm = unreal.get_default_object(lib.load_blueprint_class(WSP + "/BP_TrybGry_SB4Life"))
    dane_postaci(a, jest, gm.get_editor_property("default_pawn_class").get_name().replace("BP_Gracz_", "").replace("_C", ""))
    for nazwa, x, y, lezy in BUTELKI:
        if nazwa in jest:            # przestawionej przez Ciebie nie rusza (skasowaną kładzie z powrotem)
            jest[nazwa].static_mesh_component.set_static_mesh(m)
            continue
        z = grunt(w, x, y)
        if z is None:
            log("%s: nie ma tam gruntu, pomijam" % nazwa)
            continue
        b = actors.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(x, y, z + (4.5 if lezy else 9.0)), unreal.Rotator(roll=0, pitch=90 if lezy else 0, yaw=(x * 7.0) % 360))
        b.set_actor_label(nazwa)
        b.set_folder_path("SB4Life/przedmioty")
        b.set_editor_property("tags", [unreal.Name(TAG)])
        c = b.static_mesh_component
        c.set_mobility(unreal.ComponentMobility.MOVABLE)
        c.set_static_mesh(m)
        c.set_collision_profile_name("PhysicsActor")
        for kanal in (unreal.CollisionChannel.ECC_PAWN, unreal.CollisionChannel.ECC_VISIBILITY, unreal.CollisionChannel.ECC_CAMERA):
            c.set_collision_response_to_channel(kanal, unreal.CollisionResponseType.ECR_IGNORE)     # postać nie potyka się o butelki, kamera i celowanie przez nie widzą
        c.set_simulate_physics(True)
        try:
            bi = c.get_editor_property("body_instance")
            bi.set_editor_property("use_ccd", True)      # szybko rzucona nie przeleci przez ścianę
            c.set_editor_property("body_instance", bi)
        except Exception as e:
            log("CCD nie ustawione: %s" % e)
        log("%s na wysokości %.0f" % (nazwa, z))
    levels.save_current_level()
    unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([bp])
    log("gotowe")


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
