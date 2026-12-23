# -*- coding: utf-8 -*-
# SB4Life: robi BP_Brama - skrzydło bramy albo furtki, które otwiera się na przytrzymanie E. Uruchom raz, przed wczytaniem mapy.
# Skrypt robi części i zmienne; połączenia są w pliku BP_Brama_graf.txt i wkleja się je w zakładce "Event Graph" (Ctrl+V).
import os
import time
import traceback
import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "brama_log.txt")
GDZIE, NAZWA = "/Game/SB4Life/Bramy", "BP_Brama"
lib = unreal.EditorAssetLibrary
bel = unreal.BlueprintEditorLibrary


def log(s):
    unreal.log("SB4Life brama: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def struktura(s):
    return bel.get_struct_type(s.static_struct())


def bieganie():
    """BP_Bieganie: pusty obiekt, który pilnuje chodu i biegu na Shift; połączenia są w BP_Bieganie_graf.txt"""
    p = "/Game/SB4Life/Gracz/Wspolne/BP_Bieganie"
    if lib.does_asset_exist(p):
        bp = lib.load_asset(p)
    else:
        f = unreal.BlueprintFactory()
        f.set_editor_property("parent_class", unreal.Actor)
        bp = unreal.AssetToolsHelpers.get_asset_tools().create_asset("BP_Bieganie", "/Game/SB4Life/Gracz/Wspolne", unreal.Blueprint, f)
        bel.compile_blueprint(bp)
        lib.save_loaded_asset(bp)
    unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([bp])
    log("bieganie: gotowe do wklejenia grafu")


def main():
    open(LOG, "w").close()
    bieganie()
    p = GDZIE + "/" + NAZWA
    if lib.does_asset_exist(p):
        log("BP_Brama już jest, nic nie zmieniam")
        unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([lib.load_asset(p)])
        return
    f = unreal.BlueprintFactory()
    f.set_editor_property("parent_class", unreal.Actor)
    bp = unreal.AssetToolsHelpers.get_asset_tools().create_asset(NAZWA, GDZIE, unreal.Blueprint, f)
    sub = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    korzen = sub.k2_gather_subobject_data_for_blueprint(bp)[0]
    for klasa, nazwa in ((unreal.SceneComponent, "Zawias"), (unreal.StaticMeshComponent, "Skrzydlo"), (unreal.TextRenderComponent, "Napis")):
        h, blad = sub.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=korzen, new_class=klasa, blueprint_context=bp))
        if not unreal.SubobjectDataBlueprintFunctionLibrary.is_handle_valid(h):
            raise RuntimeError("Nie dodała się część %s: %s" % (nazwa, blad))
        sub.rename_subobject(h, unreal.Text(nazwa))
        o = unreal.SubobjectDataBlueprintFunctionLibrary.get_object(sub.k2_find_subobject_data_from_handle(h))
        if nazwa == "Skrzydlo":
            o.set_editor_property("mobility", unreal.ComponentMobility.MOVABLE)
            o.set_collision_profile_name("BlockAllDynamic")
        if nazwa == "Napis":
            o.set_editor_property("text", unreal.Text("Przytrzymaj E"))
            o.set_editor_property("world_size", 16.0)
            o.set_editor_property("horizontal_alignment", unreal.HorizTextAligment.EHTA_CENTER)
            o.set_editor_property("text_render_color", unreal.Color(r=255, g=255, b=255, a=255))
            o.set_editor_property("visible", False)
            o.set_editor_property("cast_shadow", False)
            o.set_collision_profile_name("NoCollision")
    t = bel.get_basic_type_by_name
    for nazwa, typ in (("LocB", struktura(unreal.Vector)), ("RotB", struktura(unreal.Rotator)), ("Srodek", struktura(unreal.Vector)), ("Zasieg", t("real")), ("Alfa", t("real")), ("Trzyma", t("real")), ("Otwarta", t("bool"))):
        if not bel.add_member_variable(bp, nazwa, typ):
            raise RuntimeError("Nie dodała się zmienna " + nazwa)
        bel.set_blueprint_variable_instance_editable(bp, nazwa, True)
    bel.compile_blueprint(bp)
    lib.save_loaded_asset(bp)
    log("gotowe: części i zmienne. Teraz graf.")
    unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([bp])


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
