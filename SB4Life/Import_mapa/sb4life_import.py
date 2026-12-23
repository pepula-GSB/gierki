# -*- coding: utf-8 -*-
# SB4Life: robi osobny poziom ze światłem i wczytuje teren, drogi, budynki i drzewa.
# Uruchom w edytorze: Tools > Execute Python Script...
# Pliki .glb muszą leżeć w tym samym folderze co ten skrypt. Kolejne uruchomienie podmienia mapę.
import hashlib
import json
import os
import struct
import time
import traceback
import unreal

HERE = os.path.dirname(os.path.abspath(__file__))
LEVEL = "/Game/SB4Life/SB4Life_StareBielsko"
DEST = "/Game/SB4Life/Mapa"
FILES = ["SB4Life_teren", "SB4Life_drogi", "SB4Life_budynki", "SB4Life_modele_1", "SB4Life_modele_2", "SB4Life_modele_3", "SB4Life_modele_4", "SB4Life_modele_5", "SB4Life_drzewa", "SB4Life_drzewa_paczka", "SB4Life_ploty", "SB4Life_bramy"]
CHECK = "Bud_020_dom"          # znany punkt do kontroli osi i skali
CHECK_XY = (21645, 2624)                # cm, X = wschód, Y = południe
TAG = "SB4Life_Mapa"
DRZEWA = os.path.join(HERE, "SB4Life_drzewa.json")   # położenie każdego drzewa i krzaka
# stare sklejone kawałki zieleni, które wracają na miejsce, gdy pierwszy raz wchodzą pojedyncze drzewa
SKLEJONE = ("Deski", "Liscie", "Swierk", "Sosna", "Kora", "Brzoza", "Galezie", "Kwiaty", "Jemiola", "Drzewa_")
LOG = os.path.join(HERE, "import_log.txt")
STAN = os.path.join(HERE, "import_stan.json")   # sumy plików z ostatniego wczytania, żeby nie powtarzać tych samych

lib = unreal.EditorAssetLibrary
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)


def log(s):
    unreal.log("SB4Life: " + s)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%H:%M:%S ") + s + "\n")


def glb_names(fn):
    with open(fn, "rb") as f:
        f.read(12)
        n, _ = struct.unpack("<II", f.read(8))
        return set(m["name"] for m in json.loads(f.read(n))["meshes"])


def md5(fn):
    with open(fn, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def meshes(path):
    out = []
    for p in lib.list_assets(path, recursive=True, include_folder=False):
        a = lib.load_asset(p)
        if isinstance(a, unreal.StaticMesh):
            out.append(a)
    return out


def find_fix(mesh):
    """Dobiera obrót i skalę tak, żeby znany budynek trafił na swoje miejsce."""
    b = mesh.get_bounding_box()
    cx, cy = (b.min.x + b.max.x) / 2, (b.min.y + b.max.y) / 2
    log("punkt kontrolny: %.0f, %.0f" % (cx, cy))
    for scale in (1, 100):
        for yaw, (x, y) in {0: (cx, cy), 90: (-cy, cx), 180: (-cx, -cy), 270: (cy, -cx)}.items():
            if abs(x * scale - CHECK_XY[0]) < 300 and abs(y * scale - CHECK_XY[1]) < 300:
                return yaw, scale
    return None


def light(cls, label, z, setup=None):
    a = actors.spawn_actor_from_class(cls, unreal.Vector(0, 0, z), unreal.Rotator(roll=0, pitch=0, yaw=0))
    a.set_actor_label(label)
    a.set_folder_path("SB4Life/Swiatlo")
    if setup:
        setup(a)
    return a


def sun(a):
    a.set_actor_rotation(unreal.Rotator(roll=0, pitch=-42, yaw=-135), False)
    c = a.get_component_by_class(unreal.DirectionalLightComponent)
    c.set_mobility(unreal.ComponentMobility.MOVABLE)
    c.set_editor_property("atmosphere_sun_light", True)
    c.set_editor_property("intensity", 8.0)


def sky(a):
    c = a.get_component_by_class(unreal.SkyLightComponent)
    c.set_mobility(unreal.ComponentMobility.MOVABLE)
    c.set_editor_property("real_time_capture", True)


def picture(a):
    a.set_editor_property("unbound", True)
    p = a.get_editor_property("settings")
    p.set_editor_property("override_auto_exposure_bias", True)
    p.set_editor_property("auto_exposure_bias", -0.5)
    a.set_editor_property("settings", p)


def mesh_of(a):
    c = a.get_component_by_class(unreal.StaticMeshComponent)
    return c.get_editor_property("static_mesh") if c else None


def moved(a, yaw, scale, at=(0, 0, 0), scale_z=None):
    """czy ktoś ręcznie przestawił obiekt mapy"""
    l, q, k = a.get_actor_location(), a.get_actor_rotation(), a.get_actor_scale3d()
    dy = (q.yaw - yaw + 180) % 360 - 180
    return max(abs(l.x - at[0]), abs(l.y - at[1]), abs(l.z - at[2])) > 0.2 or max(abs(q.roll), abs(q.pitch), abs(dy)) > 0.01 or max(abs(k.x - scale), abs(k.y - scale), abs(k.z - (scale if scale_z is None else scale_z))) > 0.001


def dokladna(m):
    """Unreal upraszcza kształt, po którym się chodzi (postać unosiła się nad drogą) - tu zostaje pełny"""
    try:
        sme = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
        u = sme.get_nanite_settings(m)
        if u.enabled and (u.fallback_percent_triangles < 1.0 or "PERCENT" not in str(u.fallback_target)):
            u.fallback_target = unreal.NaniteFallbackTarget.PERCENT_TRIANGLES
            u.fallback_percent_triangles = 1.0
            sme.set_nanite_settings(m, u, True)
            lib.save_loaded_asset(m)
    except Exception as e:
        log("bez dokładnej kolizji: %s (%s)" % (m.get_name(), e))


BIEG = "/Game/SB4Life/Gracz/Wspolne/BP_Bieganie"       # chód, a na Shift bieg
BRAMA = "/Game/SB4Life/Bramy/BP_Brama"       # otwieranie na przytrzymanie E, robi je sb4life_brama.py


def zlozona(m):
    """zderzenia według dokładnego kształtu, a nie bryły wokół"""
    b = m.get_editor_property("body_setup")
    if b and b.get_editor_property("collision_trace_flag") != unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE:
        b.set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
        lib.save_loaded_asset(m)


def brama(a, siatka, b, skala):
    """ustawia skrzydło: siatkę, ruch (przesunięcie i obrót), środek i zasięg"""
    a.get_component_by_class(unreal.StaticMeshComponent).set_static_mesh(siatka)
    a.set_editor_property("LocB", unreal.Vector(*b["l"]))
    a.set_editor_property("RotB", unreal.Rotator(roll=b["o"][0], pitch=b["o"][1], yaw=b["o"][2]))
    a.set_editor_property("Srodek", unreal.Vector(*b["c"]))
    a.set_editor_property("Zasieg", float(b["zas"]))
    a.get_component_by_class(unreal.TextRenderComponent).set_relative_location(unreal.Vector(b["c"][0], b["c"][1], b["c"][2] + 45), False, False)


MIEKKIE = ("Trawa_kepka", "Trawa_sucha", "Lisc", "Pnacze", "Kwiat", "Galazki", "Zywoplot_jasny")      # liście, kwiaty i kępy trawy nie zatrzymują postaci
PRZECHODNIE = ("Modul_Krzew_", "Modul_Hortensja")


def bez_lisci(m):
    """wyłącza zderzenia z liśćmi i trawą, które są częścią większego modelu"""
    sme = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
    mat = m.get_editor_property("static_materials")
    n = 0
    for i in range(m.get_num_sections(0)):
        w = mat[sme.get_lod_material_slot(m, 0, i)].get_editor_property("material_interface")
        nazwa = w.get_name() if w else ""
        if any(nazwa.startswith(("M_" + k, k)) for k in MIEKKIE) and sme.is_section_collision_enabled(m, 0, i):
            sme.enable_section_collision(m, False, 0, i)
            n += 1
    if n:
        lib.save_loaded_asset(m)
    return n


def pien(m, k):
    """drzewo: zamiast bryły wokół korony sama kapsuła na pniu; k = [x, y, promień, wysokość] w cm"""
    x, y, r, h = k
    e = unreal.KSphylElem()
    e.set_editor_property("center", unreal.Vector(x, y, h / 2.0))
    e.set_editor_property("radius", r)
    e.set_editor_property("length", max(1.0, h - 2 * r))
    g = unreal.KAggregateGeom()
    g.set_editor_property("sphyl_elems", [e])
    b = m.get_editor_property("body_setup")
    b.set_editor_property("agg_geom", g)
    b.set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX)
    ile = len(b.get_editor_property("agg_geom").get_editor_property("sphyl_elems"))
    if ile != 1:
        raise RuntimeError("kapsuł: %d" % ile)
    lib.save_loaded_asset(m)


def kolizje(loaded):
    with open(os.path.join(HERE, "SB4Life_kolizje.json")) as f:
        dane = json.load(f)
    pni = sekcji = przejsc = kamera = 0
    zle = []
    for m in loaded["SB4Life_drzewa"] + loaded["SB4Life_drzewa_paczka"]:
        if dane.get(m.get_name()):
            try:
                pien(m, dane[m.get_name()])
                pni += 1
            except Exception as e:
                zle.append("%s: %s" % (m.get_name(), e))
    for f, ms in loaded.items():
        if f.startswith("SB4Life_drzewa"):
            continue
        for m in ms:
            try:
                sekcji += bez_lisci(m)
            except Exception as e:
                zle.append("%s: %s" % (m.get_name(), e))
    for a in actors.get_all_level_actors():      # także drzewa skopiowane i przestawione ręcznie
        m = mesh_of(a)
        if not m or not m.get_name().startswith(("Drzewo_", "Plot_", "Modul_", "Brama_")):
            continue
        try:
            c = a.get_component_by_class(unreal.StaticMeshComponent)
            n = m.get_name()
            if (n in dane and dane[n] is None) or n.startswith(PRZECHODNIE):
                c.set_collision_profile_name("NoCollision")
                przejsc += 1
            elif not n.startswith(("Modul_Blaszak", "Modul_Zywoplot")):
                c.set_collision_profile_name("BlockAll")       # bez tego obiekt wraca do ustawień siatki i kamera znów się blokuje
                c.set_collision_response_to_channel(unreal.CollisionChannel.ECC_CAMERA, unreal.CollisionResponseType.ECR_IGNORE)
                kamera += 1
        except Exception as e:
            zle.append("%s: %s" % (a.get_actor_label(), e))
    log("kolizje: pnie %d, liście i trawa %d, krzaki do przejścia %d, kamera przechodzi przez %d" % (pni, sekcji, przejsc, kamera))
    if zle:
        log("UWAGA kolizje, błędów %d: %s" % (len(zle), "; ".join(zle[:5])))


def main():
    open(LOG, "w").close()
    log("start, Unreal " + unreal.SystemLibrary.get_engine_version())
    dirty = [p.get_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
    if any(LEVEL not in d for d in dirty):
        raise RuntimeError("Otwarty poziom ma niezapisane zmiany: %s. Zapisz go (Ctrl+S) i uruchom skrypt jeszcze raz." % dirty)

    stan = {}
    if os.path.exists(STAN):
        with open(STAN) as f:
            stan = json.load(f)
    stary_poziom = lib.does_asset_exist(LEVEL)
    usuniete = set()
    if stary_poziom:
        world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
        if world.get_path_name().split(".")[0] != LEVEL:
            levels.load_level(LEVEL)
        with_label = dict((a.get_actor_label(), a) for a in actors.get_all_level_actors() if a.actor_has_tag(TAG))
        uzyte = set(m.get_name() for m in (mesh_of(a) for a in actors.get_all_level_actors() if a.actor_has_tag(TAG)) if m)
        if uzyte:
            usuniete = set(m.get_name() for f in FILES for m in meshes(DEST + "/" + stan.get("_kat", {}).get(f, f)) if not f.startswith(("SB4Life_drzewa", "SB4Life_ploty", "SB4Life_bramy"))) - uzyte

    if not os.path.exists(os.path.join(HERE, "SB4Life_kolizje.json")):
        raise RuntimeError("Brak pliku SB4Life_kolizje.json")
    with open(DRZEWA) as f:
        miejsca = json.load(f)
    stare_drzewa = stan.get("_drzewa", {})
    pierwszy_raz = not stare_drzewa
    tasks = []
    nowe = {}
    kat = {}     # każda wersja pliku ma własny folder: przy podmianie w miejscu Unreal zostawia materiałom stare tekstury
    for f in FILES:
        fn = os.path.join(HERE, f + ".glb")
        if not os.path.exists(fn):
            raise RuntimeError("Brak pliku: " + fn)
        nowe[f] = md5(fn)
        kat[f] = f + "_" + nowe[f][:6]
        if meshes(DEST + "/" + kat[f]):
            log("bez zmian: " + f)
            continue
        t = unreal.AssetImportTask()
        t.filename = fn
        t.destination_path = DEST + "/" + kat[f]
        t.automated = True
        t.replace_existing = True
        t.save = True
        tasks.append(t)
    png = os.path.join(HERE, "SB4Life_logo.png")
    if os.path.exists(png) and not lib.does_asset_exist("/Game/SB4Life/UI/SB4Life_logo"):
        t = unreal.AssetImportTask()
        t.filename = png
        t.destination_path = "/Game/SB4Life/UI"
        t.automated = True
        t.save = True
        tasks.append(t)
    if tasks:
        unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
    loaded = {}
    for f in FILES:
        names = glb_names(os.path.join(HERE, f + ".glb"))
        if len(names) == 1:
            names = {f}             # plik z jedną siatką Unreal nazywa tak jak plik
        loaded[f] = []
        for m in meshes(DEST + "/" + kat[f]):
            if m.get_name() in names:
                loaded[f].append(m)
        if len(loaded[f]) != len(names):
            log("UWAGA: %s ma %d siatek, a powinno być %d" % (f, len(loaded[f]), len(names)))
            brak = sorted(names - set(m.get_name() for m in loaded[f]))
            raise RuntimeError("Brakuje siatek (%s): %s. Poziomu nie zmieniono." % (f, ", ".join(brak[:8])))
    log("siatki: " + ", ".join("%s %d" % (k, len(v)) for k, v in loaded.items()))
    ref = [m for m in loaded["SB4Life_budynki"] if CHECK in m.get_name()]
    if not ref:
        raise RuntimeError("Nie ma siatki " + CHECK + ". Przykładowe nazwy: " + ", ".join(m.get_name() for m in loaded["SB4Life_budynki"][:5]))
    fix = find_fix(ref[0])
    if fix is None:
        raise RuntimeError("Siatki mają inne osie lub skalę, niż oczekuję. Nic nie ustawiono.")
    yaw, scale = fix

    if not stary_poziom:
        levels.new_level(LEVEL)
        light(unreal.DirectionalLight, "Slonce", 5000, sun)
        light(unreal.SkyAtmosphere, "Atmosfera", 0)
        light(unreal.SkyLight, "Niebo", 5000, sky)
        light(unreal.ExponentialHeightFog, "Mgla", -3000)
        s = actors.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(0, -400, 250), unreal.Rotator(roll=0, pitch=0, yaw=90))
        s.set_folder_path("SB4Life")
    zostaja = {}
    reczne = {}
    kopie = []
    for a in actors.get_all_level_actors():
        if a.actor_has_tag(TAG):
            m = mesh_of(a)
            lab = a.get_actor_label()
            if lab in stare_drzewa:
                d = stare_drzewa[lab]
                if moved(a, d[3], d[4], d[:3], d[5]):
                    reczne[lab] = a
                else:
                    actors.destroy_actor(a)
                continue
            if m and m.get_name().startswith(("Drzewo_", "Plot_", "Modul_", "Brama_")):
                kopie.append(a)      # drzewo skopiowane przez użytkownika
                continue
            if m and moved(a, yaw, scale):
                l = a.get_actor_location()
                log("przestawione: %s o (%.0f, %.0f, %.0f) cm" % (m.get_name(), l.x, l.y, l.z))
                if pierwszy_raz and any(k in m.get_name() for k in SKLEJONE):
                    actors.destroy_actor(a)
                    continue
                zostaja.setdefault(m.get_name(), []).append(a)
            else:
                actors.destroy_actor(a)
    if zostaja:
        log("zostawiam przestawione ręcznie: " + ", ".join(sorted(zostaja)))
    if not any(a.get_actor_label() == "Obraz" for a in actors.get_all_level_actors()):
        light(unreal.PostProcessVolume, "Obraz", 0, picture)

    n = 0
    pominiete = []
    for f, ms in loaded.items():
        if f.startswith(("SB4Life_drzewa", "SB4Life_ploty", "SB4Life_bramy")):
            continue
        for m in ms:
            if True:
                body = m.get_editor_property("body_setup")
                if body and body.get_editor_property("collision_trace_flag") != unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE:
                    body.set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
                    lib.save_loaded_asset(m)
                dokladna(m)
            if m.get_name() in zostaja:
                for a in zostaja[m.get_name()]:
                    if mesh_of(a) != m:
                        a.get_component_by_class(unreal.StaticMeshComponent).set_static_mesh(m)
                continue
            if m.get_name() in usuniete:
                pominiete.append(m.get_name())
                continue
            a = actors.spawn_actor_from_object(m, unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=0, yaw=yaw))
            a.set_actor_scale3d(unreal.Vector(scale, scale, scale))
            a.set_actor_label(m.get_name())
            a.set_folder_path("SB4Life/" + f.replace("SB4Life_", ""))
            a.tags = [TAG]
            n += 1
    # drzewa i krzaki: każde osobno, uchwyt przy ziemi
    siatki = dict((m.get_name(), m) for f in ("SB4Life_drzewa", "SB4Life_drzewa_paczka", "SB4Life_ploty", "SB4Life_bramy") for m in loaded[f])
    for m in loaded["SB4Life_ploty"] + loaded["SB4Life_bramy"]:
        dokladna(m)
        zlozona(m)
    klasa = unreal.EditorAssetLibrary.load_blueprint_class(BRAMA) if lib.does_asset_exist(BRAMA) else None
    if klasa is None:
        log("UWAGA: nie ma BP_Brama, bramy staną nieruchome (najpierw uruchom sb4life_brama.py)")
    nowe["_drzewa"] = {}
    if any(d["m"] not in siatki for d in miejsca):
        raise RuntimeError("Brakuje siatek drzew albo płotów. Poziomu nie zapisano.")
    for d in miejsca:
        lab = d["n"]
        obrot = (d["x"], d["y"])
        miejsce = [obrot[0], obrot[1], d["z"], d["r"] + yaw, d["s"] * scale, d["t"] * scale]
        nowe["_drzewa"][lab] = miejsce
        if lab in reczne:
            c = reczne[lab].get_component_by_class(unreal.StaticMeshComponent)
            if mesh_of(reczne[lab]) != siatki[d["m"]]:
                c.set_static_mesh(siatki[d["m"]])
            nowe["_drzewa"][lab] = stare_drzewa[lab]
            continue
        if stary_poziom and lab in stare_drzewa and lab not in with_label:
            pominiete.append(lab)
            nowe["_drzewa"][lab] = stare_drzewa[lab]
            continue
        gdzie = (unreal.Vector(miejsce[0], miejsce[1], miejsce[2]), unreal.Rotator(roll=0, pitch=0, yaw=miejsce[3]))
        if "b" in d and klasa:
            a = actors.spawn_actor_from_class(klasa, *gdzie)
            brama(a, siatki[d["m"]], d["b"], miejsce[4])
        else:
            a = actors.spawn_actor_from_object(siatki[d["m"]], *gdzie)
        a.set_actor_scale3d(unreal.Vector(miejsce[4], miejsce[4], miejsce[5]))
        a.set_actor_label(lab)
        a.set_folder_path("SB4Life/ploty" if lab.startswith(("Plot_", "Modul_")) else "SB4Life/bramy" if lab.startswith("Brama_") else "SB4Life/drzewa")
        a.tags = [TAG]
        n += 1
    if reczne:
        log("drzewa i płoty przestawione ręcznie, zostają: " + ", ".join(sorted(reczne)))
    if pominiete:
        log("nie dodaję skasowanych ręcznie: " + ", ".join(pominiete))
    wszystkie = dict((m.get_name(), m) for v in loaded.values() for m in v)
    for a in kopie:             # drzewa skopiowane ręcznie: ta sama siatka, ale z nowej wersji
        m = wszystkie.get(mesh_of(a).get_name())
        if m and m != mesh_of(a):
            a.get_component_by_class(unreal.StaticMeshComponent).set_static_mesh(m)
    kolizje(loaded)
    if lib.does_asset_exist(BIEG) and not any(a.get_actor_label() == "Bieganie" for a in actors.get_all_level_actors()):
        a = actors.spawn_actor_from_class(lib.load_blueprint_class(BIEG), unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=0, yaw=0))
        a.set_actor_label("Bieganie")
        a.set_folder_path("SB4Life")
    levels.save_current_level()
    # stare wersje folderów; zostaje tylko to, czego wciąż używa coś przestawionego ręcznie
    aktualne = set(kat.values())
    trzymane = set(m.get_path_name() for m in (mesh_of(a) for a in actors.get_all_level_actors()) if m)
    foldery = {}
    for p in lib.list_assets(DEST, recursive=True, include_folder=False):
        foldery.setdefault(p[len(DEST) + 1:].split("/")[0], []).append(p)
    for k, ps in foldery.items():
        if k in aktualne:
            continue
        if any(t.startswith(DEST + "/" + k + "/") for t in trzymane):
            log("stary folder %s zostaje, bo używa go coś przestawionego ręcznie" % k)
            continue
        lib.delete_directory(DEST + "/" + k)
        log("usunięto stary folder %s (%d plików)" % (k, len(ps)))
    nowe["_kat"] = kat
    levels.save_current_level()
    with open(STAN, "w") as f:
        json.dump(nowe, f)
    try:
        unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(-2600, 2600, 1900), unreal.Rotator(roll=0, pitch=-28, yaw=-45))
    except Exception as e:
        log("kamera: %s" % e)
    log("gotowe: ustawiono %d obiektów (obrót %d, skala %d)" % (n, yaw, scale))


try:
    main()
except Exception:
    log("BŁĄD\n" + traceback.format_exc())
    raise
