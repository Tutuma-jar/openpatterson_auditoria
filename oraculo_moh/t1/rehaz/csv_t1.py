# Pone al día las filas de T1 en funciones.csv (segunda tanda de T1). Solo toca ejecucion, resultado, prueba,
# commit, excepcion y, en ratan2 y SquareRoot12, notas; deja vacías revisada_por y revision_excepcion.
import csv
import sys

RUTA = sys.argv[1]

GC = "tools/nativo/tests/gte_cruzado.rs::libgte_del_port_frente_al_slus_del_disco"
M13 = "tools/oraculo/tests/t1_m13.rs::"
ESTADO = "tools/replay oraculo::grabaciones/oraculo/*.estado"
PAUSA_T = "crates/app/src/pausa.rs::tests::igual_que_la_del_nativo"
PAUSA_EJ = "pausa_salir_1_1 (nativo_level --entrada tools/nativo/entradas/pausa_salir_1_1.txt): {} llamadas, primera en el paso {}"

C_GTE = "a3d2795"
C_PAUSA = "d186d3d"
C_V = "ea054de"
C_GRAB = "f3f0764"

P_DIBUJO = ("solo dibujo: monta la tabla de ordenación (primitivas y GPU de la PSX); el port no tiene OT ni GPU y el "
            "comparador P de N3 solo compara los Sound_Play (informes/N3.md)")
F32 = ("el port solo la hace en coma flotante para dibujar ({}), fuera de la simulación: no hay función de punto fijo "
       "que comparar con --sdk-prueba; no decide nada de la lógica")
SHELL_GFX = ("solo en la shell (shell/model.c, view.c), para dibujar los modelos .GFX de los menús; el port no los "
             "dibuja (menús 2D) y nativo_shell solo compara el estado de los menús (shell_1_1)")
HANDLES = ("divergencia declarada «Borrado inmediato y huecos de la tabla» (docs/divergencias.md): generación por hueco "
           "y borrado en el acto; los handles no entran en el volcado (los objetos se emparejan por tipo y orden)")
TIEMPO = "divergencia declarada «Nada depende del tiempo de CPU» (docs/divergencias.md)"
MONTON = ("divergencia declarada «Sin el montón de la consola» (docs/divergencias.md): el port no tiene montón; "
          "g_HeapFree, fuera de la traza, solo lo lee el truco de fuego rápido (player.c:1787), que no está (T3)")
LISTA = ("el port no tiene la lista enlazada de objetos: recorre la tabla (divergencia declarada «Borrado inmediato y "
         "huecos de la tabla»: lo que recorre la tabla va en otro orden)")
BORRADOS = ("pendiente: el volcado de N3 ya ve desaparecer proyectiles, recogibles, explosiones y objetos del escenario, "
            "pero en los escenarios difieren por causas de otras tandas (las balas del jugador viven un paso menos en "
            "el port, N3); no se puede dar por igual aquí")

# funcion|programa -> cambios. "excepcion" vacía si se da por igual o arreglado.
c = {}


def pon(f, prog="nativo_level", **k):
    c[f + "|" + prog] = k


# Error 1: «igual» sin comparación real.
for f in ["InitHeap", "HeapAlloc", "free"]:
    pon(f, resultado="", prueba="", excepcion=MONTON)
for f in ["Handle_Register", "Handle_MarkForDelete", "Handle_DeleteMarked", "Handle_IsStale", "Handle_IsObject",
          "Handle_Make", "Handle_Index", "Handle_Set", "Handle_Clear"]:
    pon(f, resultado="", prueba="", excepcion=HANDLES)
for f in ["ObjFromHandle", "inl_ObjFromHandle"]:
    pon(f, resultado="", prueba="", excepcion=(
        HANDLES + ". Además no mira la generación (el port sí, Tabla::get): medido con "
        "tools/nativo/parches/t1_handles.txt (e80946e), ningún handle caducado da el objeto nuevo de su hueco en los "
        "22 escenarios de 1 800 pasos; no se ve en el juego y no se arregla"))
for f in ["Obj_InViewDist", "Obj_TickOffscreen"]:
    pon(f, resultado="", prueba="",
        excepcion="divergencia declarada «Nada se borra fuera de la vista» (docs/divergencias.md)")
for f in ["Frame_IdleStep", "Frame_VSyncCallback"]:
    pon(f, resultado="", prueba="", excepcion=TIEMPO + (
        ": Frame_IdleStep atiende un mensaje por llamada y la cola de aparición solo en el turno 1; el port lo hace "
        "todo una vez por paso (paso_guiones)" if f == "Frame_IdleStep" else
        ": la interrupción de VSync cuenta tiempo real; el port va por pasos fijos"))
pon("Frame_IdleWork", resultado="", prueba="", excepcion=TIEMPO + (
    ": Frame_Sync la llama cuando sobra tiempo hasta el VSync (idle.c:73); en el arnés del nativo el VSync llega "
    "siempre tarde y no corre; el port vacía mensajes y cola una vez por paso"))
pon("Frame_Sync", resultado="igual", prueba=ESTADO, commit=C_GRAB, excepcion="")
pon("ResetLevelStats", resultado="igual", prueba=ESTADO, excepcion="")
pon("Decals_Reset", resultado="", prueba="", excepcion=(
    "pendiente: falta herramienta: las marcas de bala no entran en el volcado (ni en el del nativo ni en el del port)"))
for f in ["RotTrans", "RotTransSV"]:
    pon(f, resultado="", prueba="", excepcion=(
        "pendiente: falta herramienta: la cámara (g_pCameraObj del nativo, sim::camara del port) no entra en el "
        "volcado"))
for f in ["ObjList_Append", "ObjList_InsertAfterCamera", "ObjList_Remove"]:
    pon(f, resultado="", prueba="", excepcion=LISTA)
pon("inl_Cheat", resultado="", prueba="", excepcion=(
    "divergencia declarada «Pantallas de la shell que faltan» (docs/divergencias.md): sin trucos; inl_Cheat solo "
    "decide el alambre y la variante TAF, que el port no tiene"))
pon("FreeRenderObject", resultado="", prueba="", excepcion=(
    "memoria interna del original: el port no reserva RenderObj (el modelo va con la entidad); sin efecto en el "
    "volcado"))
pon("AiBlock_Alloc", resultado="", prueba="", excepcion=(
    "memoria interna del original: el port no reserva AiBlock (la IA va dentro del soldado); sin efecto en el volcado"))
pon("ObjDef_Get", resultado="", prueba="", excepcion=(
    "índice a puntero en la tabla de ObjDef: el port las resuelve al cargar (assets); la búsqueda por id, ObjDef_Find, "
    "sí se compara (t1_m13::obj_def_find)"))
for f in ["Obj_Delete", "ObjectDeleteHandler", "SimpleObjectDeleteHandler"]:
    pon(f, resultado="", prueba="", excepcion=BORRADOS)
pon("Level_ReadOptions", resultado="", prueba="", excepcion=(
    "sus efectos (munición de la misión, opciones del mando, g_LevelParams) no entran en el volcado; el port pasa la "
    "munición como dotación del jugador"))
pon("Level_ReadOptions", "nativo_level2p", resultado="", prueba="", excepcion=(
    "level2p_12_1 la corre en nativo_level2p, pero sus efectos (munición, opciones) no entran en el volcado"))

# Pausa y fin de nivel, con la entrada de N3.
pon("Pause_Update", resultado="arreglado", prueba=PAUSA_T, commit=C_PAUSA, excepcion="",
    ejecucion=PAUSA_EJ.format(472, "7 (fotograma)"))
pon("Pause_StrafeEdge", resultado="arreglado", prueba=PAUSA_T, commit=C_PAUSA, excepcion="",
    ejecucion=PAUSA_EJ.format(196, "353 (fotograma)"))
pon("Pause_YawEdge", resultado="arreglado", prueba=PAUSA_T, commit=C_PAUSA, excepcion="",
    ejecucion=PAUSA_EJ.format(195, "377 (fotograma)"))
for f, n in [("inl_CopyText", 2), ("SaveLayers", 5), ("ShowMain", 5), ("ShowConfirm", 2)]:
    pon(f, resultado="", prueba="", ejecucion=PAUSA_EJ.format(n, "con la pausa abierta"), excepcion=(
        P_DIBUJO + "; lo que decide qué se dibuja (opción elegida, confirmación) se compara en " + PAUSA_T))
pon("MuteVoices", resultado="", prueba="", ejecucion=PAUSA_EJ.format(5, "al abrir la pausa"), excepcion=(
    "apaga las voces de la SPU; el port no tiene SPU y el comparador P solo compara Sound_Play (en la pausa todo calla: "
    "divergencia declarada «En la pausa»)"))
pon("PauseSprites_Reset", resultado="", prueba="", ejecucion=PAUSA_EJ.format(1, 270), excepcion=(
    "solo dibujo: vacía los sprites del panel de la pausa (OT); el port no tiene OT"))
pon("Level_ShowEndScreen", resultado="", prueba="", ejecucion=PAUSA_EJ.format(1, 270), excepcion=P_DIBUJO)
pon("Level_Exit", resultado="", prueba="", ejecucion=PAUSA_EJ.format(1, 270), excepcion=(
    "corre al salir desde la pausa; sus efectos (apagar el nivel y volver a la shell) no entran en el volcado y el "
    "port los hace en app (volver_a_shell), fuera de la simulación"))
pon("ShutdownSystem", resultado="", prueba="", ejecucion=PAUSA_EJ.format(1, 270), excepcion=(
    "la llama Level_Exit al acabar el nivel (main_loop.c:487): apaga SPU, CD, GPU y mandos de la consola, que el port "
    "no tiene"))
pon("UpdateLevelStats", resultado="", prueba="", excepcion=(
    "pendiente: falta escenario: solo al ganar el nivel; la entrada de pausa y salida no gana y ningún escenario de "
    "1 800 pasos acaba un nivel"))

# Las 9 V que esperaban vectores con GTE y bytes.
for f, t in [("inl_DotSV", "inl_dot_sv_y_row"), ("inl_DotRow", "inl_dot_sv_y_row"), ("inl_Dist", "inl_dist"),
             ("inl_QuatToMatrix", "inl_quat_to_matrix"), ("inl_Scale", "inl_scale")]:
    pon(f, resultado="igual", prueba=M13 + t, commit=C_V, excepcion="")
for f in ["ApplyRotMatrix", "ApplyMatrixLV", "MulMatrix2", "TransposeMatrix"]:
    pon(f, resultado="arreglado", prueba=GC, commit=C_GTE, excepcion="")

# Las 6 puras de libgte que el port solo tiene en coma flotante.
pon("TransMatrix", resultado="", prueba="", excepcion=F32.format("app: matrices de modelo"))
pon("ScaleMatrix", resultado="", prueba="", excepcion=F32.format("app: matrices de modelo"))
pon("RotMatrixY", resultado="", prueba="", excepcion=F32.format("app/src/hud.rs, radar"))
pon("RotMatrixZ", resultado="", prueba="", excepcion=F32.format("app/src/efectos.rs"))
pon("OuterProduct12", resultado="", prueba="", excepcion=F32.format("app/src/lib.rs, camara"))
pon("ApplyMatrixSV", resultado="", prueba="", excepcion=F32.format("app: dibujo de los acoples"))

# Las P de dibujo.
for f in ["Frame_Wait", "Frame_Flush", "Frame_Begin", "inl_PushMatrix", "inl_PopMatrix", "inl_TriOnScreen",
          "inl_TriNear", "Level_ResetGraph", "SetBackColor", "PauseSprites_Link", "Obj_DefaultDraw",
          "InitRenderObject", "Obj_DrawAll", "Obj_DrawModel", "Attachment_Draw", "Attachments_Draw"]:
    pon(f, resultado="", prueba="", excepcion=P_DIBUJO)
pon("Attachment_SetGteMatrix", resultado="", prueba="", excepcion=(
    P_DIBUJO + "; la matriz del acople que usa sale de acople::colocar, cuyas ApplyMatrixLV, MulMatrix2 y "
    "TransposeMatrix se comparan en gte_cruzado"))
for f in ["SetRotMatrix", "RotTransPers", "MulMatrix", "SetTransMatrix", "MulMatrix0"]:
    pon(f, resultado="", prueba="", excepcion=SHELL_GFX)

# Las de la shell.
pon("main", resultado="", prueba="", excepcion=(
    "arranque de la shell (nativo_shell): shell_1_1 la corre, pero el port difiere ya en el fotograma 4 (el cursor del "
    "menú, tanda de la shell); no se puede dar por igual aquí"))
pon("srand", resultado="", prueba="", excepcion=(
    "divergencia declarada «Semilla de la grabación» (docs/divergencias.md): el original siembra con g_TitleCount en "
    "Shell_Init; el port, con la semilla de la grabación"))

# Error 3.
pon("LevelInit_Stub", resultado="igual", prueba="lectura: función vacía (main_loop.c, llamada en main_loop.c:56)",
    excepcion="")
pon("Obj_ApplyLights", resultado="igual", prueba="lectura: solo llama a ObjLights_Stub, vacía (orden de animación 27)",
    excepcion="")
pon("Level_Respawn", resultado="igual", prueba=("lectura: es InitNewLife() sin más (main_loop.c:541); "
                                                 "crates/sim/src/cielo.rs::tests::gasta_511_numeros y " + ESTADO),
    excepcion="")
pon("ObjDef_Find", resultado="igual", prueba=M13 + "obj_def_find", commit=C_V, excepcion="")
pon("Obj_SetPos", resultado="", prueba="", excepcion=(
    "pendiente: falta escenario: la llama la cámara (camera.c:601) y no corre en ninguno de los 22 escenarios; la "
    "cámara no entra en el volcado"))
pon("Obj_OnGoalSet", resultado="", prueba="", excepcion=(
    "pendiente: falta escenario: la llama Obj_SetGoal (event.c:409) y no corre en ninguno de los 22 escenarios"))
pon("VectorNormalS", resultado="", prueba="", excepcion=(
    "pendiente: falta escenario: la usa el humo (particles.c:538) y no corre en ninguno de los 22 escenarios; "
    "VectorNormal_Core, su núcleo, sí se compara (gte_cruzado, VectorNormal y VectorNormalSS)"))
pon("VectorNormal_Core", resultado="arreglado", prueba=GC, commit=C_GTE, excepcion="")
pon("RotMatrixX", resultado="arreglado", prueba=GC, commit=C_GTE, excepcion="")

filas = list(csv.DictReader(open(RUTA, encoding="utf-8")))
campos = list(filas[0].keys())
hechas = set()
for x in filas:
    if x["tanda"] != "T1":
        continue
    x["revisada_por"] = ""
    x["revision_excepcion"] = ""
    k = x["funcion"] + "|" + x["programa"]
    if k in c:
        hechas.add(k)
        for campo, v in c[k].items():
            x[campo] = v
        if c[k].get("resultado") in ("", None) and "commit" not in c[k]:
            x["commit"] = ""
    if x["funcion"] == "ratan2":
        x["notas"] = "Arreglado en T1: la tabla de arcotangentes del SLUS (0x8002D4F8), como libgte."
    if x["funcion"] == "SquareRoot12":
        x["notas"] = "Arreglado en T1: la tabla de raíces del SLUS (0x8003440C), como libgte."
faltan = set(c) - hechas
assert not faltan, faltan
w = csv.DictWriter(open(RUTA, "w", encoding="utf-8", newline=""), fieldnames=campos, lineterminator="\n")
w.writeheader()
w.writerows(filas)
print(len(hechas), "filas cambiadas")
