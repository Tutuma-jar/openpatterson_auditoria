# Rellena las filas T4 de revision/funciones.csv (solo ejecucion, resultado, prueba, commit, excepcion).
# Uso: python csv_t4.py <t4.log de la verificación>
import csv, json, re, sys
from collections import Counter

P = sys.argv[2] if len(sys.argv) > 2 else 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4/'
cob = json.load(open(B + 'cobertura_t4.json'))
dif = json.load(open(B + 'antes_de_diferir.json'))
log = open(sys.argv[1], encoding='utf-8', errors='replace').read()
cmp = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\w+): (\d+) llamadas comparadas', log, re.M)}
sal = {m.group(1): m.group(2) for m in re.finditer(r'^(\w+): \d+ llamadas comparadas; saltadas (\{.*\})', log, re.M)}
NIV = [k for k in next(iter(cob.values())) if k.startswith('nivel_')]
EXTRA = [k for k in next(iter(cob.values())) if not k.startswith('nivel_')]


def ejec(fn):
    c = cob[fn]
    niv = {k: v for k, v in c.items() if k.startswith('nivel_') and v[0] > 0}
    ext = {k: v for k, v in c.items() if not k.startswith('nivel_') and v[0] > 0}
    if niv:
        b = max(niv, key=lambda k: niv[k][0])
        s = f"{b}: {niv[b][0]} llamadas, primera en el paso {niv[b][1]} ({sum(v[0] for v in niv.values())} en {len(niv)} niveles)"
    else:
        s = f"ninguna llamada en los {len(NIV)} niveles"
    if ext:
        s += '; ' + ', '.join(f"{k}: {v[0]}" for k, v in sorted(ext.items()))
    elif not niv:
        s += f" ni en las {len(EXTRA)} grabaciones de más"
    return s


T4 = 'tools/oraculo/tests/t4_m04.rs::'
RO = 'replay oraculo (grabaciones/oraculo, 28 grabaciones)'
# Arreglos.
F1, F2, F3, F4 = '8a86315', '4172efd', '595c152', '628a349'
PR = '15bdada'  # las pruebas de M04
PR2 = '657a2b4'  # Ai_CanSee, Ai_FindScenePoint, Attachment_VertWorldPos y Obj_JointPos
SIN_USO = ('inalcanzable: ningún programa de los 31 niveles (24 de campaña y 12_1..12_7) ni ninguna orden de '
           'disparador de sus modelos lleva el código de esta orden en su byte alto (' + T4 + 'ordenes_sin_uso); '
           'ninguna llamada en las 28 corridas del nativo')
SIN = 'sin ejecutar: ninguna llamada en las 28 corridas del nativo (22 niveles y 6 grabaciones de más)'
VACIA = 'el C no hace nada (salta sus argumentos); '

R = {}


def n(fn, k=None):
    k = k or fn
    return f" ({cmp[k]} llamadas comparadas)" if k in cmp else ''


def igual(fn, p, c=PR):
    R[fn] = ('igual', p, c, '')


def arr(fn, p, c):
    R[fn] = ('arreglado', p, c, '')


def exc(fn, e, p=''):
    R[fn] = ('', p, '', e)


def antes(fn):
    """Llamadas antes de la primera diferencia de un soldado, un perro o el jugador en su grabación."""
    d = dif['llamadas'].get(fn, {})
    tot = sum(v[1] for v in d.values())
    gs = [g for g, v in d.items() if v[1] > 0]
    return tot, gs


def traza(fn, que):
    tot, gs = antes(fn)
    return (f"{RO}: {que}; {tot} llamadas del nativo antes de la primera diferencia de un soldado, un perro o el "
            f"jugador en su grabación ({len(gs)} grabaciones)")


def despues(fn):
    c = cob[fn]
    xs = sorted(((g, v[0], v[1], dif['primera'].get(g)) for g, v in c.items() if v[0] > 0), key=lambda x: -x[1])
    det = '; '.join(f"{g}: {k} desde el paso {p}, soldado distinto desde el {q}" for g, k, p, q in xs[:4])
    return ('solo corre en las grabaciones después de la primera diferencia del soldado (' + det +
            '): sin comparación válida en replay oraculo')


# --- V: pruebas con vectores del nativo.
V = {
    'Obj_SetAnim': 'obj_set_anim', 'ObjDef_RelocAnims': 'obj_def_reloc_anims', 'Obj_SetVar': 'obj_set_var',
    'Obj_OrVar': 'obj_or_var', 'Obj_AndVar': 'obj_and_var', 'Obj_GetVar': 'obj_get_var',
    'Obj_ClearVars': 'obj_clear_vars', 'Obj_VarPtr': 'obj_var_ptr', 'Anim_EvalArg': 'anim_eval_arg',
    'Matrix_FromPosRotScale': 'matrix_from_pos_rot_scale', 'RenderObj_SkinVerts': 'render_obj_skin_verts',
    'Pose_Unpack': 'pose_unpack', 'inl_SlerpQuarter': 'inl_slerp_quarter', 'inl_SlerpHalf': 'inl_slerp_half',
    'inl_Slerp3Quarters': 'inl_slerp_3_quarters', 'RenderObj_UnpackPose': 'render_obj_unpack_pose',
    'inl_PoseFrame': 'inl_pose_frame', 'Obj_PoseSkeleton': 'obj_pose_skeleton', 'Ai_ResetSize': 'ai_reset_size',
    'Ai_ClearMoveFlags': 'ai_clear_move_flags',
    'AnimCmd_Goto': 'anim_cmd_goto', 'AnimCmd_SetAnim': 'anim_cmd_set_anim',
    'AnimCmd_SetTrigger': 'anim_cmd_set_trigger', 'AnimCmd_SetTriggerAlt': 'anim_cmd_set_trigger_alt',
    'AnimCmd_SetFlags': 'anim_cmd_set_flags', 'AnimCmd_SetVar': 'anim_cmd_set_var', 'AnimCmd_Wait': 'anim_cmd_wait',
    'AnimCmd_ForceAnim': 'anim_cmd_force_anim', 'AnimCmd_RandomVar': 'anim_cmd_random_var',
    'AnimCmd_GotoB': 'anim_cmd_goto_b', 'AnimCmd_If': 'anim_cmd_if', 'AnimCmd_OrVar': 'anim_cmd_or_var',
    'AnimCmd_AndVar': 'anim_cmd_and_var', 'AnimCmd_AddVar': 'anim_cmd_add_var', 'AnimCmd_SubVar': 'anim_cmd_sub_var',
    'AnimCmd_Call': 'anim_cmd_call', 'AnimCmd_Return': 'anim_cmd_return', 'AnimCmd_SetAnim1': 'anim_cmd_set_anim1',
    'AnimCmd_StopAnim1': 'anim_cmd_stop_anim1', 'AnimCmd_GetAnim1': 'anim_cmd_get_anim1',
    'AnimCmd_ClearTriggers': 'anim_cmd_clear_triggers',
}
for fn, t in V.items():
    extra = ''
    if fn == 'Obj_SetAnim':
        extra = '; las de los recogibles, sin programas (el C lee def->anims nulo), aparte'
    if fn == 'AnimCmd_StopAnim1':
        extra = '; la pila del canal que el C deja como estaba no se compara: nada la lee con el canal parado'
    if fn == 'Obj_GetVar':
        extra = '; las variables de sistema (VAR_SYSTEM) las da el Entorno de cada clase y se cuentan aparte'
    igual(fn, T4 + t + n(fn) + extra)

arr('Obj_AngleTo', T4 + 'obj_angle_to' + n('Obj_AngleTo') + '; antes del arreglo vuelven igual 192 y distinto las otras 62 '
    '(resta en unidades en vez de en 16.16; worktree oraculo_moh/worktrees/t4_f1)', F1 + ', ' + PR)
igual('Anim_SetTrigger', T4 + 'anim_cmd_set_trigger y ' + T4 + 'anim_cmd_set_trigger_alt, sus dos únicas '
      'llamadoras (' + f"{cmp.get('AnimCmd_SetTrigger')} y {cmp.get('AnimCmd_SetTriggerAlt')}" + ' llamadas '
      'comparadas): comparan la tabla de disparadores y la orden siguiente que deja Anim_SetTrigger')
igual('Ai_FindScenePoint', T4 + 'ai_find_scene_point' + n('Ai_FindScenePoint') +
      ', con el jugador de la traza del nativo; las 108 que miran los puntos ocupados (skip distinto de −1), '
      'sin hUser en los vectores, aparte', PR2)
igual('Ai_CanSee', T4 + 'ai_can_see' + n('Ai_CanSee') + '; las 10 que cambian dan lo mismo con el ojo del '
      'nativo: el ojo de la pose dibujada (5 mezcladas, 5 sin dibujar aún), divergencia declarada «La simulación '
      'coloca con la pose sin mezclar»', PR2)
igual('Attachment_VertWorldPos', T4 + 'attachment_vert_world_pos' + n('Attachment_VertWorldPos') +
      ', las de Weapon_GetBarrelPoints; las 101 de Flash_Draw colocan el fogonazo al dibujar (app) y van aparte', PR2)
igual('Obj_JointPos', T4 + 'obj_joint_pos' + n('Obj_JointPos') + ', las de Obj_UpdateBounds; las 456 de '
      'Weapon_GetBarrelPoints usan la pose de la simulación (divergencia declarada «La simulación coloca con la pose '
      'sin mezclar»)', PR2)
igual('RenderObj_JointToWorld', T4 + 'render_obj_joint_to_world' + n('RenderObj_JointToWorld') +
      ', las de Obj_UpdateBounds; las de Ai_CanSee las mira ' + T4 + 'ai_can_see')

for fn in ['AnimCmd_Nop9', 'AnimCmd_Nop11', 'AnimCmd_Nop43', 'AnimCmd_SetAnimChance', 'AnimCmd_RandomVarRare',
           'AnimCmd_XorVar', 'AnimCmd_MulVar', 'AnimCmd_HasAnim', 'AnimCmd_Null49']:
    exc(fn, (VACIA if 'Nop' in fn else '') + SIN_USO)
exc('Obj_XorVar', 'inalcanzable: solo la llama AnimCmd_XorVar (anim_cmd.c), orden que ningún programa ni disparador '
    'lleva (' + T4 + 'ordenes_sin_uso); ninguna llamada en las 28 corridas del nativo')
for fn, t in [('AnimCmd_SetMasks', 'anim_cmd_set_masks'), ('AnimCmd_ClearFlags', 'anim_cmd_clear_flags')]:
    exc(fn, SIN + '; su prueba ' + T4 + t + ' está escrita y no tiene llamadas que comparar')
exc('AnimCmd_Nop15', VACIA + SIN + '; su prueba ' + T4 + 'anim_cmd_nop15 está escrita y no tiene llamadas que comparar')

# --- T: lo del mundo, en replay oraculo; las que tienen prueba con vectores, también.
igual('Obj_UpdateAnim', T4 + 'obj_update_anim' + n('Obj_UpdateAnim') + ' (los dos canales un paso; las llamadas '
      'en que corre una orden del mundo, aparte) y ' + traza('Obj_UpdateAnim', 'pos y rot de soldados y perros'))
igual('Obj_CheckAnimTriggers', T4 + 'obj_check_anim_triggers' + n('Obj_CheckAnimTriggers') +
      ' (los de botones del jugador, aparte: divergencia declarada) y ' +
      traza('Obj_CheckAnimTriggers', 'pos y rot de soldados y perros'))
igual('Anim_Exec', T4 + 'anim_exec' + n('Anim_Exec') + ' (las órdenes del mundo, aparte) y ' +
      traza('Anim_Exec', 'pos y rot de soldados y perros'))
arr('Obj_ApplyAnimMotion', traza('Obj_ApplyAnimMotion', 'pos de soldados y perros') + '. El avance gira con la '
    'matriz del paso anterior (obj->m): ' + T4 + 'soldado_avanza_con_la_matriz_del_paso_anterior (nivel_3_2 pos '
    'del soldado desde el paso 3; antes del arreglo, desde el 1: worktree oraculo_moh/worktrees/t4_f3) y ' + T4 +
    'soldado_con_la_matriz_de_antes_de_colocarlo (nivel_1_1 rot.y desde el paso 168; antes, desde el 34: t4_f2)',
    F2 + ', ' + F3 + ', ' + PR)
arr('Ai_Step', traza('Ai_Step', 'pos y rot de soldados y perros') + '. El primer paso del programa corre en el '
    'origen, antes de Obj_PlaceAtEntity: ' + T4 + 'soldado_da_su_primer_paso_en_el_origen (nivel_3_2 rot.y del '
    'soldado; antes del arreglo distinta desde el paso 1: worktree oraculo_moh/worktrees/t4_f4)', F4 + ', ' + PR)
for fn, que in [('Ai_AvoidWalls', 'pos y rot de soldados'), ('Ai_TurnToward', 'rot.y de soldados'),
                ('Ai_FollowPath', 'pos y rot de soldados'), ('AnimCmd_Frame', 'pos de soldados y perros'),
                ('AnimCmd_SetSpeed', 'pos de soldados, perros y objetos'),
                ('AnimCmd_SetPartKinds', 'partes de soldados y armas'), ('AnimCmd_SetOnObj', 'soldados y armas'),
                ('AnimCmd_SetSpin', 'rot de los objetos que giran'),
                ('AnimCmd_Query', 'lo que deciden los soldados (pos y rot)'),
                ('Ai_ReleaseScenePoint', 'pos y rot de soldados'), ('AnimCmd_SetBehaviour', 'pos y rot de soldados')]:
    igual(fn, traza(fn, que), '')
for fn in ['Ai_Chase', 'Ai_GoToScenePoint', 'AnimCmd_FindScenePoint', 'AnimCmd_GetScenePoint',
           'AnimCmd_SetScenePoint', 'AnimCmd_SnapToScenePoint', 'AnimCmd_GetQuadrant', 'AnimCmd_ProbeMove',
           'AnimCmd_RequestTo', 'AnimCmd_SendMsgSelf', 'AnimCmd_FaceObj', 'AnimCmd_Delete', 'AnimCmd_AimScenePoint']:
    exc(fn, despues(fn))
R['AnimCmd_FindScenePoint'] = ('', '', '', despues('AnimCmd_FindScenePoint') + '; lo que busca, Ai_FindScenePoint, '
                              'sí: ' + T4 + 'ai_find_scene_point')
for fn in ['AnimCmd_AddSpeed', 'AnimCmd_Move', 'AnimCmd_TurnBack', 'AnimCmd_Spawn', 'AnimCmd_SetLightColor',
           'AnimCmd_SetLightDir', 'AnimCmd_SetAmbient', 'AnimCmd_ApplyLights', 'AnimCmd_AddSpin', 'AnimCmd_SetRot',
           'AnimCmd_FindNearest', 'AnimCmd_StateTo', 'AnimCmd_SendMsg']:
    exc(fn, SIN_USO)
for fn in ['AnimCmd_SetAccel', 'AnimCmd_LeaveGround', 'PadClearPrevious', 'AnimCmd_AddRot', 'AnimCmd_SnapToGoal',
           'AnimCmd_Alarm', 'Ai_GoToPoint']:
    exc(fn, SIN + ({'Ai_GoToPoint': '; solo la llama Ai_Step con AI_GOTO_POINT, que no pone ningún programa de '
                    'las grabaciones'}.get(fn, '')))
exc('TexAnim_ResetSlot', 'divergencia declarada «Se dibuja el nivel entero»: el port tiene todos los compartimentos '
    'cargados y no tiene plazas ni g_TexAnimFrames; las texturas animadas solo se ven al dibujar (fase de imagen)')
exc('TexAnim_ResetAll', R['TexAnim_ResetSlot'][3])
exc('TexAnim_Register', 'divergencia declarada «Se dibuja el nivel entero»: el port registra al cargar las texturas '
    'animadas de todos los compartimentos (crates/assets/src/tsp.rs tex_anims) y no retoma fotogramas guardados; '
    'solo se ven al dibujar (fase de imagen)')
for fn in ['TexAnim_Step', 'TexAnim_SetFrame']:
    exc(fn, SIN + '; solo la llaman los guiones (event.c:362/367) y ningún guion de las grabaciones lo hace')

# --- P.
igual('AnimCmd_PlaySound', RO + ', comparador P (los sonidos pedidos por paso): 145 llamadas del nativo antes de '
      'la primera diferencia de sonidos y de la de un soldado, un perro o el jugador en su grabación (nivel_3_4 64, '
      'nivel_9_4 53, apuntar_1_1 9, apuntar_stick_1_1 9, nivel_3_1 5, nivel_7_3 5), con los mismos sonidos pedidos; '
      'en 3_4 y 9_4 los sonidos son iguales en los 1799 pasos comparados', '')
igual('AnimCmd_SetSemiTrans', T4 + 'anim_cmd_set_semi_trans' + n('AnimCmd_SetSemiTrans') +
      ' (la bandera semitransparente del Animador, que lee app/personajes.rs al dibujar)')
igual('AnimCmd_SetAlpha', T4 + 'anim_cmd_set_alpha' + n('AnimCmd_SetAlpha') + ' (el alfa del Animador)')
igual('RenderObj_SetSemiTrans', T4 + 'anim_cmd_set_semi_trans' + n('AnimCmd_SetSemiTrans') +
      ' (su única llamadora; la bandera que deja)')
exc('Gte_SetPlayerMatrix', 'P: carga la matriz del jugador en el GTE para dibujar; el port compone vista y modelo en '
    'la GPU (divergencia declarada de la cámara animada); el oráculo no compara la imagen (fase de imagen)')
exc('Gte_SetObjMatrix', 'P: carga vista × modelo en el GTE para dibujar; el port lo hace en la GPU (render, '
    'Draw.model con la cámara); fase de imagen. La matriz del modelo (Matrix_FromPosRotScale) sí se compara: '
    + T4 + 'matrix_from_pos_rot_scale')
exc('Gte_SetPosRotScale', 'P: Matrix_FromPosRotScale más la carga en el GTE; lo primero lo compara ' + T4 +
    'matrix_from_pos_rot_scale' + n('Matrix_FromPosRotScale') + ', la carga es de dibujo (fase de imagen)')
exc('DrawNoModel_Stub', 'función vacía en el original: no hay nada que comparar')
exc('ObjLights_Stub', 'función vacía en el original; además inalcanzable: solo la llama Obj_ApplyLights desde '
    'AnimCmd_ApplyLights, orden que ningún programa lleva (' + T4 + 'ordenes_sin_uso)')
exc('Box_InView', 'P: recorte de dibujo contra el volumen de la vista; el port recorta en la GPU y solo mira el '
    'plano lejano (app/lib.rs vista_lejos); la simulación no lo usa (SYS_DRAWN vale 1: divergencia declarada «Se '
    'dan por dibujados»); fase de imagen')
exc('Obj_BoundsInView', R['Box_InView'][3])
exc('Obj_UpdatePose', 'P: decide si se calcula la pose al dibujar (poseStamp); el port la calcula una vez por '
    'paso desde sync (app/personajes.rs). Lo que calcula, Obj_PoseSkeleton, lo compara ' + T4 + 'obj_pose_skeleton'
    + n('Obj_PoseSkeleton'))
exc('TexAnim_ApplyFrame', SIN + '; solo la llaman TexAnim_Register (con un fotograma guardado, que no hay al '
    'empezar), TexAnim_Step y TexAnim_SetFrame, sin llamadas; P: cambia la textura al dibujar (fase de imagen)')

if __name__ == '__main__':
    rows = list(csv.DictReader(open(P, encoding='utf-8', newline='')))
    campos = list(rows[0].keys())
    t4 = [r for r in rows if r['tanda'] == 'T4']
    falta = [r['funcion'] for r in t4 if r['funcion'] not in R]
    assert not falta, falta
    sobra = set(R) - {r['funcion'] for r in t4}
    assert not sobra, sobra
    for r in t4:
        res, p, c, e = R[r['funcion']]
        r['ejecucion'] = ejec(r['funcion'])
        r['resultado'] = res
        r['prueba'] = p
        r['commit'] = c
        r['excepcion'] = e
    with open(P, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campos, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(Counter((r['metodo'], r['resultado'] or 'excepción') for r in t4), len(t4))
