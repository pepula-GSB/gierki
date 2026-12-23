# -*- coding: utf-8 -*-
# SB4Life: robi z postaci grywalnego bohatera (ruchy manekina przeniesione na jej szkielet) i ustawia ją jako gracza na mapie.
# Chcesz chodzić kimś innym? Zmień KTO na: Pepula, Kamyk, Bastula, Sordyl, Wladys, PCK albo Matew i uruchom skrypt jeszcze raz.
import os
import re
import time
import traceback
import unreal

KTO = "Pepula"
WZROST = {"Pepula": 180, "Kamyk": 182, "Bastula": 160, "Sordyl": 185, "Wladys": 175, "PCK": 185, "Matew": 185}

HERE = os.path.dirname(os.path.abspath(__file__))
LEVEL = "/Game/SB4Life/SB4Life_StareBielsko"
DEST = "/Game/SB4Life/Gracz/" + KTO
WSP = "/Game/SB4Life/Gracz/Wspolne"
QUINN = "/Game/Characters/Mannequins/Meshes/SKM_Quinn_Simple"
ABP = "/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed"
BP = "/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter"
GM = "/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode"
LOG = os.path.join(HERE, "gracz_log.txt")

lib = unreal.EditorAssetLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
S, T = unreal.RetargetSourceOrTarget.SOURCE, unreal.RetargetSourceOrTarget.TARGET


def log(s):
    unreal.log("SB4Life gracz: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def nowy(nazwa, gdzie, klasa, fabryka):
    if lib.does_asset_exist(gdzie + "/" + nazwa):
        lib.delete_asset(gdzie + "/" + nazwa)
    return tools.create_asset(nazwa, gdzie, klasa, fabryka)


def lancuchy(kosci):
    """grupy kości pod nazwami, których używa szkielet manekina"""
    def k(n):
        for b in kosci:
            if re.sub(r"_\d+$", "", b).split("_")[-1] == n:
                return b
        raise RuntimeError("Nie ma kości " + n)
    o = [("Spine", k("Spine"), k("Spine2")), ("Neck", k("Neck"), k("Neck")), ("Head", k("Head"), k("Head"))]
    for s in ("Left", "Right"):
        o += [(s + "Clavicle", k(s + "Shoulder"), k(s + "Shoulder")), (s + "Arm", k(s + "Arm"), k(s + "Hand")), (s + "Leg", k(s + "UpLeg"), k(s + "Foot")), (s + "Foot", k(s + "ToeBase"), k(s + "ToeBase"))]
        for f in ("Thumb", "Index", "Middle", "Ring", "Pinky"):
            o.append((s + f, k(s + "Hand" + f + "1"), k(s + "Hand" + f + "3")))
    return o, k("Hips")


def main():
    open(LOG, "w").close()
    plik = os.path.join(HERE, "Gracz_%s.glb" % KTO)     # ten sam wygląd co NPC, ale szkielet bez skali 0,01
    if not os.path.exists(plik):
        raise RuntimeError("Brak pliku: " + plik)
    if lib.does_directory_exist(DEST):
        lib.delete_directory(DEST)
    t = unreal.AssetImportTask()
    t.filename = plik
    t.destination_path = DEST + "/Model"
    t.automated = True
    t.replace_existing = True
    t.save = True
    tools.import_asset_tasks([t])
    siatki = [a for a in (lib.load_asset(p) for p in lib.list_assets(DEST + "/Model", recursive=True, include_folder=False)) if isinstance(a, unreal.SkeletalMesh)]
    if not siatki:
        raise RuntimeError("Nie wczytał się model gracza.")
    siatka = siatki[0]
    g = siatka.get_bounds()
    log("model %s, wysokość %.0f cm" % (siatka.get_name(), g.box_extent.z * 2))
    quinn = lib.load_asset(QUINN)
    # 1. opis obu szkieletów
    zr = nowy("IK_Manekin", WSP, unreal.IKRigDefinition, unreal.IKRigDefinitionFactory())
    cz = unreal.IKRigController.get_controller(zr)
    cz.set_skeletal_mesh(quinn)
    log("manekin: " + str(cz.apply_auto_generated_retarget_definition()))
    zrodlo = dict((str(c.chain_name), (str(cz.get_retarget_chain_start_bone(c.chain_name)), str(cz.get_retarget_chain_end_bone(c.chain_name)))) for c in cz.get_retarget_chains())
    log("łańcuchy manekina: " + str(zrodlo) + " korzeń " + str(cz.get_retarget_root()))
    ce = nowy("IK_" + KTO, DEST, unreal.IKRigDefinition, unreal.IKRigDefinitionFactory())
    cc = unreal.IKRigController.get_controller(ce)
    cc.set_skeletal_mesh(siatka)
    kosci = [str(x) for x in siatka.get_editor_property("skeleton").get_reference_pose().get_bone_names()]
    lan, biodra = lancuchy(kosci)
    log("korzeń postaci: %s" % cc.set_retarget_root(biodra))
    for n, a, b in lan:
        cc.add_retarget_chain(n, a, b, "")
    log("łańcuchy postaci: " + ", ".join(str(c.chain_name) for c in cc.get_retarget_chains()))
    # 2. przenoszenie ruchów
    rt = nowy("RTG_Manekin_" + KTO, DEST, unreal.IKRetargeter, unreal.IKRetargetFactory())
    r = unreal.IKRetargeterController.get_controller(rt)
    r.set_ik_rig(S, zr)
    r.set_ik_rig(T, ce)
    r.set_preview_mesh(S, quinn)
    r.set_preview_mesh(T, siatka)
    if r.get_num_retarget_ops() == 0:
        r.add_default_ops()
    r.assign_ik_rig_to_all_ops(S, zr)
    r.assign_ik_rig_to_all_ops(T, ce)
    r.auto_map_chains(unreal.AutoMapChainType.FUZZY, True)
    log("kroki: " + ", ".join(str(r.get_op_name(i)) for i in range(r.get_num_retarget_ops())))
    log("pary: " + ", ".join("%s<-%s" % (n, r.get_source_chain(n)) for n, _, _ in lan))
    r.auto_align_all_bones(T)
    lib.save_loaded_asset(zr)
    lib.save_loaded_asset(ce)
    lib.save_loaded_asset(rt)
    unreal.IKRetargetBatchOperation.duplicate_and_retarget([lib.find_asset_data(ABP)], quinn, siatka, rt, "", "", KTO + "_", "", DEST + "/Ruchy", False, True, True)
    sc = [p.split(".")[0] for p in lib.list_assets(DEST + "/Ruchy", recursive=True, include_folder=False)]   # lista z samego narzędzia pomija Blueprint
    log("przeniesione: %d" % len(sc))
    abp = [p for p in sc if "ABP_" in p]
    if not abp:
        raise RuntimeError("Nie powstał animacyjny Blueprint.")
    for p in sc:
        lib.save_asset(p)
    klasa_abp = lib.load_blueprint_class(abp[0])
    # 3. gracz
    bp = DEST + "/BP_Gracz_" + KTO
    if lib.does_asset_exist(bp):
        lib.delete_asset(bp)
    b = lib.duplicate_asset(BP, bp)
    d = unreal.get_default_object(lib.load_blueprint_class(bp))
    m = d.get_editor_property("mesh")
    m.set_skeletal_mesh_asset(siatka)
    m.set_editor_property("animation_mode", unreal.AnimationMode.ANIMATION_BLUEPRINT)
    m.set_editor_property("anim_class", klasa_abp)
    pol = max(60.0, WZROST[KTO] / 2.0)
    d.get_editor_property("capsule_component").set_editor_property("capsule_half_height", pol)
    m.set_editor_property("relative_location", unreal.Vector(0, 0, -pol))
    d.get_editor_property("character_movement").set_editor_property("max_walk_speed", 200.0)      # spokojny chód; bieg na Shift robi BP_Bieganie
    unreal.BlueprintEditorLibrary.compile_blueprint(b)
    lib.save_loaded_asset(b)
    # wspinanie przez płoty: animacja jest w pliku postaci
    ws = WSP + "/BP_Wspinanie"
    pl = [a for a in (lib.load_asset(p) for p in lib.list_assets(DEST + "/Model", recursive=True, include_folder=False)) if isinstance(a, unreal.AnimSequence) and a.get_name().endswith(("Plot", "_Anim"))]
    if lib.does_asset_exist(ws) and pl:
        unreal.get_default_object(lib.load_blueprint_class(ws)).set_editor_property("Anim", pl[0])
        lib.save_loaded_asset(lib.load_asset(ws))
    log("animacja wspinania: " + (pl[0].get_name() if pl else "BRAK"))
    # 4. tryb gry i mapa
    gm = WSP + "/BP_TrybGry_SB4Life"
    g = lib.load_asset(gm) if lib.does_asset_exist(gm) else lib.duplicate_asset(GM, gm)
    gk = lib.load_blueprint_class(gm)
    unreal.get_default_object(gk).set_editor_property("default_pawn_class", lib.load_blueprint_class(bp))
    unreal.BlueprintEditorLibrary.compile_blueprint(g)
    lib.save_loaded_asset(g)
    w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if w.get_path_name().split(".")[0] != LEVEL:
        levels.load_level(LEVEL)
        w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    w.get_world_settings().set_editor_property("default_game_mode", lib.load_blueprint_class(gm))
    for a in actors.get_all_level_actors():
        n = a.get_actor_label()
        if n.startswith("NPC_"):
            a.set_actor_hidden_in_game(n == "NPC_" + KTO)      # żeby w grze nie było dwóch takich samych
    levels.save_current_level()
    log("gotowe: gracz to " + KTO)


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
