# -*- coding: utf-8 -*-
# SB4Life: wczytuje postacie: Kamyk, Bastula i Sordyl siedzą na rampie, PCK i Matew stoją obok, Władys u Bastuli, Pepula pod swoim domem. Uruchom PO sb4life_import.py (Tools > Execute Python Script...).
# Postaci, którą sam przestawisz, skrypt drugi raz nie rusza.
import hashlib
import os
import time
import traceback
import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
LEVEL = "/Game/SB4Life/SB4Life_StareBielsko"
DEST = "/Game/SB4Life/Postacie"
TAG = "SB4Life_Postac"
# x, y, z w cm, obrót, animacja (do wyboru: Siedzi, Stoi, Idzie, Siada, Zeskakuje, Rampa, Gotowy_do_bojki; Władys ma też Spacer)
MIEJSCA = {
    "Kamyk": (21315.6, -17450.5, -306.5, -20.53, "Rampa"),
    "Bastula": (21446.7, -17499.7, -306.5, -20.53, "Rampa"),
    "Sordyl": (21582.5, -17550.5, -306.5, -20.53, "Rampa"),
    "PCK": (21663.9, -17703.8, -306.5, 14.99, "Stoi"),
    "Matew": (21178.7, -17516.7, -306.5, -56.06, "Stoi"),
    "Pepula": (1078.6, -3422.7, 253.0, -26.74, "Stoi"),
    "Wladys": (-1520.0, -1910.0, 102.1, 0.0, "Spacer"),
}
# od której sekundy pętli zaczyna, żeby nie skakali wszyscy naraz
START = {"Kamyk": 0.0, "Bastula": 14.0, "Sordyl": 24.0, "PCK": 1.5, "Matew": 3.0}
LOG = os.path.join(HERE, "postacie_log.txt")

lib = unreal.EditorAssetLibrary
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)


def log(s):
    unreal.log("SB4Life postacie: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def main():
    open(LOG, "w").close()
    if not lib.does_asset_exist(LEVEL):
        raise RuntimeError("Najpierw uruchom sb4life_import.py (nie ma jeszcze mapy).")
    dirty = [p.get_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
    if any(LEVEL not in d for d in dirty):
        raise RuntimeError("Otwarty poziom ma niezapisane zmiany: %s. Zapisz go i uruchom skrypt jeszcze raz." % dirty)
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if world.get_path_name().split(".")[0] != LEVEL:
        levels.load_level(LEVEL)
    tasks = []
    kat = {}     # każda wersja postaci ma własny folder, bo przy podmianie w miejscu Unreal zostawia stare materiały
    for n in MIEJSCA:
        fn = os.path.join(HERE, "SB4Life_%s.glb" % n)
        if not os.path.exists(fn):
            raise RuntimeError("Brak pliku: " + fn)
        with open(fn, "rb") as f:
            kat[n] = DEST + "/" + n + "_" + hashlib.md5(f.read()).hexdigest()[:6]
        if lib.does_directory_exist(kat[n]) and lib.list_assets(kat[n], recursive=True, include_folder=False):
            continue
        t = unreal.AssetImportTask()
        t.filename = fn
        t.destination_path = kat[n]
        t.automated = True
        t.replace_existing = True
        t.save = True
        tasks.append(t)
    if tasks:
        unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
    stoja = dict((a.get_actor_label(), a) for a in actors.get_all_level_actors() if a.actor_has_tag(TAG))
    for n, (x, y, z, yaw, ruch) in MIEJSCA.items():
        pliki = [lib.load_asset(p) for p in lib.list_assets(kat[n], recursive=True, include_folder=False)]
        siatki = [a for a in pliki if isinstance(a, unreal.SkeletalMesh)]
        ruchy = [a for a in pliki if isinstance(a, unreal.AnimSequence)]
        log("%s: siatki %s, animacje %s" % (n, [a.get_name() for a in siatki], [a.get_name() for a in ruchy]))
        siedzi = [a for a in ruchy if ruch.lower() in a.get_name().lower()]
        if not siatki or not siedzi:
            raise RuntimeError("%s: brakuje siatki ze szkieletem albo animacji %s. Poziomu nie zapisano." % (n, ruch))
        a = stoja.get("NPC_" + n)
        if a is None:
            a = actors.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(x, y, z), unreal.Rotator(roll=0, pitch=0, yaw=yaw))
            a.set_actor_label("NPC_" + n)
            a.set_folder_path("SB4Life/postacie")
            a.tags = [TAG]
        c = a.get_component_by_class(unreal.SkeletalMeshComponent)
        c.set_skeletal_mesh_asset(siatki[0])
        c.set_editor_property("animation_mode", unreal.AnimationMode.ANIMATION_SINGLE_NODE)
        d = unreal.SingleAnimationPlayData()
        d.set_editor_property("anim_to_play", siedzi[0])
        d.set_editor_property("saved_looping", True)
        d.set_editor_property("saved_playing", True)
        d.set_editor_property("saved_position", START.get(n, 0.0))
        c.set_editor_property("animation_data", d)
        if ruch == "Spacer":
            c.set_editor_property("bounds_scale", 12.0)   # cała trasa jest w animacji, postać odchodzi od swojego punktu
    levels.save_current_level()
    for n in MIEJSCA:            # stara wersja leżała wprost w folderze z imieniem
        if lib.does_directory_exist(DEST + "/" + n):
            lib.delete_directory(DEST + "/" + n)
    log("gotowe: %d postacie na mapie" % len(MIEJSCA))


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
