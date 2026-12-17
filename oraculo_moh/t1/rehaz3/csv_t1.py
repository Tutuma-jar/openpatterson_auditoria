# Tercera tanda de T1: pone al día las filas que pide T1R (segunda revisión). En las filas que cambia deja
# vacías revisada_por y revision_excepcion; las demás quedan como las dejó la revisora.
import csv
import sys

RUTA = sys.argv[1]
GC = "tools/nativo/tests/gte_cruzado.rs::libgte_del_port_frente_al_slus_del_disco"
T1 = "tools/oraculo/tests/t1_m13.rs::"

CAMBIOS = {
    # (funcion, id o None): campos
    ("ObjDef_Find", None): {
        "equivalente_port": "crates/assets/src/bsd/mod.rs:114 (obj_def_find); crates/assets/src/bsd/mod.rs:122 (obj_def)",
        "resultado": "arreglado",
        "prueba": T1 + "obj_def_find; " + T1 + "obj_def_find_menos_uno",
        "commit": "7307596",
        "excepcion": "",
        "notas": "Arreglado en T1: con el id −1 el C no busca y da −1 (objects.c:322); el port encontraba la "
        "ObjDef de relleno de id 0xFFFFFFFF (índice 3 en los 24 niveles). Ningún vector trae el −1: la rama "
        "se compara por lectura en obj_def_find_menos_uno, que fallaba antes (1_1: Some(3)). Efecto: las 2 "
        "clases de recogible con modelo −1 de cada nivel quedan sin modelo (escenario.rs, recogibles); el "
        "centro y el radio no cambian (15).",
    },
    ("TransposeMatrix", None): {
        "resultado": "igual",
        "prueba": GC,
        "commit": "",
        "excepcion": "",
        "notas": "Ya era la traspuesta antes de a3d2795 (gte_cruzado da 0 diferencias con el código de antes); "
        "ahora es gte::traspuesta.",
    },
    ("RotMatrixX", None): {
        "notas": "La llama Grenade_Create (projectile.c:1201) para el tiro de la granada del soldado: el port "
        "la hace en gte::rot_x dentro de gte::lanzamiento (a3d2795). [K: era V, pasa a T por no tener "
        "equivalente]",
    },
    ("Obj_UpdateMatrix", None): {
        "prueba": T1 + "obj_update_matrix",
        "notas": "Solo se compara con escala 1 (los 60 vectores la tienen): el port no tiene escala de "
        "objetos, divergencia declarada «Sin escala de objetos» (docs/divergencias.md); la prueba cuenta "
        "aparte las escaladas. El port guarda solo el giro (rot_matriz) y compone la traslación donde la usa.",
    },
    ("Obj_RotMatrix", None): {
        "prueba": T1 + "obj_rot_matrix; " + GC,
    },
    ("Obj_FindByType", None): {
        "equivalente_port": "crates/sim/src/enemigo.rs:1917 (por_tipo: órdenes de animación de los "
        "personajes, anim_cmd.c:674, 1019 y 1521); crates/sim/src/jugador.rs:311 (fin_fundido: player.c:166 "
        "busca el fundido de la muerte, TYPE_FADE, y el port cuenta sus pasos)",
        "notas": "por_tipo busca en la vista del port (jugadores, soldados, perros y granadas); un tipo que no "
        "está en ella (props) da «ninguno».",
    },
    ("TransMatrix", None): {
        "resultado": "igual",
        "prueba": T1 + "obj_update_matrix; " + T1 + "obj_rot_matrix",
        "excepcion": "",
        "notas": "Se compara su efecto en las dos llamadoras: m.t = la posición en Obj_UpdateMatrix "
        "(objects.c:269, que lee Attachment_Place) y 0 en Obj_RotMatrix (objects.c:303); en el port, la "
        "traslación de acople::colocar y la posición en enemigo.rs.",
    },
    ("ScaleMatrix", None): {
        "excepcion": "divergencia declarada «Sin escala de objetos» (docs/divergencias.md, 16029f5): el port no "
        "guarda obj->scale ni escala la matriz de los objetos (objects.c:271), que Obj_Collide usa para girar "
        "la velocidad de lo que choca (obj_collide.c:467-468); el choque con el cohete escalado (1,8) queda "
        "para la tanda de proyectiles y colisión",
    },
    ("RotMatrixY", None): {
        "equivalente_port": "ninguno",
        "notas": "En el C solo la llama la cámara; el radar del port (hud.rs) la hace en coma flotante, pero "
        "no hay llamada en el C del radar.",
        "excepcion": "pendiente de herramienta: la cámara (camera.c:420 en primera persona, 593 y 648 en la "
        "persecución, donde da el floorY) no entra en el volcado del nativo ni del port, como RotTransSV",
    },
    ("OuterProduct12", None): {
        "excepcion": "divergencia declarada «El punto de mira de las balas» (docs/divergencias.md): arma la "
        "vista (camera.c:728-729), y Player_UpdateAim la invierte para la mira (player.c:2013-2045); el port "
        "no invierte la vista",
    },
    ("InitRenderObject", None): {
        "excepcion": "lo que lee la lógica (render->alpha = 0x80 y semiTrans = 0, que mira Player_OnTouch en "
        "player.c:1252) lo pone el port al crear la animación (sim/src/anim.rs:457-458; lo lee mundo.rs:431) "
        "y se compara por su efecto en el empuje del jugador (or); el resto es reserva de memoria de la "
        "consola (divergencia «Sin el montón de la consola») y la malla y la pose para dibujar, que el port "
        "hace en app",
    },
    ("Obj_DefaultDraw", "src/level/objects.c:137"): {
        "excepcion": "divergencias declaradas «La pose de los soldados y perros se calcula en cada paso» "
        "(Obj_UpdatePose y Obj_UpdateBounds, objects.c:156-161) y «Nada se borra fuera de la vista» (la "
        "cuenta fuera de pantalla); lo demás monta la OT, que el port no tiene",
    },
    ("Obj_DrawModel", None): {
        "excepcion": "divergencias declaradas «Se dan por dibujados» (obj->drawn, que lee SYS_DRAWN, "
        "anim_cmd.c:1932) y «Nada se borra fuera de la vista» (la cuenta fuera de pantalla, "
        "objects.c:1838-1846); lo demás monta la OT, que el port no tiene",
    },
    ("Obj_DrawAll", None): {
        "excepcion": "divergencia declarada «Nada se borra fuera de la vista»: borra los OBJ_DELETE_OFFSCREEN y "
        "avisa a su entidad con MSG_OFFSCREEN (objects.c:1466-1472); lo demás recorre la lista para dibujar",
    },
}

filas = list(csv.DictReader(open(RUTA, encoding="utf-8")))
campos = list(filas[0].keys())
hechos = set()
for f in filas:
    if f["tanda"] != "T1":
        continue
    for (fn, fid), c in CAMBIOS.items():
        if f["funcion"] == fn and (fid is None or f["id"] == fid):
            assert (fn, fid) not in hechos, fn
            hechos.add((fn, fid))
            f.update(c)
            f["revisada_por"] = ""
            f["revision_excepcion"] = ""
falta = set(CAMBIOS) - hechos
assert not falta, falta
w = csv.DictWriter(open(RUTA, "w", encoding="utf-8", newline=""), fieldnames=campos, lineterminator="\n")
w.writeheader()
w.writerows(filas)
print(len(hechos), "filas cambiadas")
