# -*- coding: utf-8 -*-
# SB4Life: robi BP_Wspinanie - Spacja przy płocie przerzuca postać na drugą stronę. Uruchom po sb4life_gracz.py.
# Skrypt robi zmienne i stawia obiekt na mapie; połączenia są w BP_Wspinanie_graf.txt i wkleja się je w Event Graph (Ctrl+V).
import os
import time
import traceback
import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "wspinanie_log.txt")
LEVEL = "/Game/SB4Life/SB4Life_StareBielsko"
WSP = "/Game/SB4Life/Gracz/Wspolne"
lib = unreal.EditorAssetLibrary
bel = unreal.BlueprintEditorLibrary
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)


def log(s):
    unreal.log("SB4Life wspinanie: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def main():
    open(LOG, "w").close()
    gracz = unreal.get_default_object(lib.load_blueprint_class(WSP + "/BP_TrybGry_SB4Life")).get_editor_property("default_pawn_class").get_name()
    kto = gracz.replace("BP_Gracz_", "").replace("_C", "")
    pl = [a for a in (lib.load_asset(p) for p in lib.list_assets("/Game/SB4Life/Gracz/%s/Model" % kto, recursive=True, include_folder=False)) if isinstance(a, unreal.AnimSequence) and a.get_name().endswith(("Plot", "_Anim"))]
    if not pl:
        raise RuntimeError("Postać %s nie ma animacji wspinania. Wgraj nowy Gracz_%s.glb i uruchom sb4life_gracz.py" % (kto, kto))
    p = WSP + "/BP_Wspinanie"
    if lib.does_asset_exist(p):
        bp = lib.load_asset(p)
    else:
        f = unreal.BlueprintFactory()
        f.set_editor_property("parent_class", unreal.Actor)
        bp = unreal.AssetToolsHelpers.get_asset_tools().create_asset("BP_Wspinanie", WSP, unreal.Blueprint, f)
        t = bel.get_basic_type_by_name
        wek = bel.get_struct_type(unreal.Vector.static_struct())
        for nazwa, typ in [("Trwa", t("bool")), ("Slot", t("bool")), ("Anim", bel.get_object_reference_type(unreal.AnimSequenceBase.static_class()))] + [(n, t("real")) for n in ("Czas", "Czas0", "KoniecZ", "StartZ", "ZiemiaZ")] + [(n, wek) for n in ("Start", "Punkt", "Kier")]:
            if not bel.add_member_variable(bp, nazwa, typ):
                raise RuntimeError("Nie dodała się zmienna " + nazwa)
            bel.set_blueprint_variable_instance_editable(bp, nazwa, True)
        bel.compile_blueprint(bp)
    d = unreal.get_default_object(lib.load_blueprint_class(p))
    d.set_editor_property("Anim", pl[0])
    d.set_editor_property("Slot", True)
    lib.save_loaded_asset(bp)
    for a in actors.get_all_level_actors():
        if a.get_actor_label() == "Wspinanie":
            actors.destroy_actor(a)
    a = actors.spawn_actor_from_class(lib.load_blueprint_class(p), unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=0, yaw=0))
    a.set_actor_label("Wspinanie")
    a.set_folder_path("SB4Life")
    unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
    log("gotowe: %s, animacja %s (%.2f s)" % (kto, pl[0].get_name(), pl[0].get_play_length()))
    unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([bp])


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
