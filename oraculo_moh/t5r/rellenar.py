# T5R: rellena revisada_por y revision_excepcion de las 90 filas T5 de funciones.csv (solo esas dos columnas).
import csv, io
P = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
raw = open(P, encoding='utf-8', newline='').read()
rows = list(csv.DictReader(io.StringIO(raw)))
campos = list(csv.DictReader(io.StringIO(raw)).fieldnames)
R = 'recontado por T5R (t5r/recuento.py: .estado del worktree en 1889a0f y los llamadas.txt de las 28 corridas, arma_fija y 2P incluidas)'
sin = f'aceptada: 0 llamadas en las 28 corridas ({R})'
despues = f'aceptada: 0 llamadas en un paso anterior a la primera diferencia del soldado, el perro o el jugador de su grabación; la primera llamada siempre es posterior ({R})'
reservas = ('aceptada: divergencia declarada «Sin límite de soldados vivos» (docs/divergencias.md:349). Nota T5R: los 24 vectores de '
            'EnemyMeshPool_Alloc son solo la primera llamada de cada corrida (sin argumentos, el nativo no guarda las repetidas); '
            'el argumento que sostiene que la reserva no se agota es otro: Enemy_Create no crea con g_EnemyPoolsUsed >= 4 '
            '(enemy.c:498) y las 76 llamadas a EnemyMeshPool_Alloc son las 75 de Enemy_InitAttachments más la del perro: todas dieron hueco')
esp = {
    'Ai_HasLineOfSight': sin + '; además divergencia declarada «La consulta 46 no corre en los programas de los objetos» (docs/divergencias.md:425)',
    'Blood_Add': sin + '; violencia 0: Enemy_SpawnHitFx (enemy_attach.c:549-553) pasa las gotas a polvo',
    'Blood_Land': sin + '; violencia 0: Enemy_SpawnHitFx (enemy_attach.c:549-553) pasa las gotas a polvo',
    'Blood_Draw': sin + '; P, y sin gotas con violencia 0',
    'Blood_Update': 'aceptada: los 1440 vectores devuelven 0 y no cambian memoria (vuelve=0, ninguna línea mem); sin Blood_Add no hay gotas',
    'EnemyUpdate_Stub': sin + '; vacía (enemy.c:480)',
    'MsgPickup_Init': sin + '; vacía (pickup.c:139)',
    'Pickup_Update': 'aceptada: vacía en el C (pickup.c:10)',
    'inl_JitterHalf': sin + '; solo con el jugador agachado en EFIRE_ONCE (enemy_attach.c:412-413); el port lo sigue (enemigo.rs media)',
    'inl_ObjPart': sin + '. Ojo: el camino que la usaría (soltar un acople con joint 0, enemy_attach.c:706-709) el port no lo sigue: error E3 de T5R en Enemy_SetAttachments',
    'V2_StartDive': sin + '; además divergencia declarada «El V2 cae en línea recta» (docs/divergencias.md:422)',
    'V2_EmitSmoke': sin + '; solo en el picado (V2_StartDive, 0 llamadas)',
    'V2_EmitBlast': sin + '; solo en el picado (V2_StartDive, 0 llamadas)',
    'V2_UpdateEmitter': sin + '; solo en el picado (V2_StartDive, 0 llamadas)',
    'V2_OnDelete': sin + '; P (luz dinámica)',
    'Enemy_FreeAttachments': despues + '; además solo libera los RenderObj (memoria y dibujo)',
    'inl_ClearOwner': despues + '; además solo quita el dueño del RenderObj (dibujo)',
    'Grenade_HandleRequests': despues + '; en los vectores 1325 de 1328 sin petición',
    'Enemy_SpawnHitFx': despues + '; el polvo que pone lo compara dust_puff_add',
}
for f in ['EnemyPools_Reset', 'EnemyPools_Update', 'EnemyMeshPool_FreeSlot', 'EnemyMeshPool_Release', 'EnemyMeshPool_Alloc',
          'EnemyObjPool_FreeSlot', 'EnemyObjPool_Release', 'EnemyObjPool_Alloc']:
    esp[f] = reservas
P_ = 'aceptada: P, fase de imagen; no pide sonidos; lo que colocan lo comparan las pruebas de estado'
for f in ['DustPuffs_Draw', 'Dog_Draw', 'Enemy_Draw', 'V2_DrawParticles', 'V2_Draw']:
    esp[f] = P_
# Filas dadas por igual que T5R no da por buenas.
rech = {
    'Enemy_OnTouch': 'rechazada (igual): E1 de T5R: tocar_caja calcula el lado (y gira la velocidad) con c.rot y no con obj->m (enemy_attach.c:752, obj_collide.c:466-467); 40d6664 dice lo contrario',
    'Enemy_SetAttachments': 'rechazada (igual): E2 de T5R: 5 llamadas con ATTC_THROW_FWD (0x1000004) que lanzan granada sin comparar su rumbo, y el port no normaliza (VectorNormalSS, enemy_attach.c:684) antes de ratan2; E3: suelta con joint 0 en los pies y no en inl_ObjPart(obj, joint) (enemy_attach.c:706-709)',
    'Enemy_Fire': 'rechazada (igual): E4 de T5R: la prueba aparta sin comparar las 167 llamadas con disparo de ráfaga (de 168) por el azar del tono; comparadas sin el azar, salen iguales (t5r/tono.log): hay que dejarlo en la prueba',
    'Enemy_OnDamage': 'rechazada (igual): E4 de T5R: el casco que salta no se compara en ninguna llamada (las 2 con tono se apartan enteras y las 2 sin ctl también)',
}
n = 0
for r in rows:
    if r['tanda'] != 'T5':
        continue
    n += 1
    r['revisada_por'] = 'T5R'
    if r['resultado'] == '':
        f = r['funcion']
        if f in esp:
            r['revision_excepcion'] = esp[f]
        elif r['excepcion'].startswith('sin ejecutar'):
            r['revision_excepcion'] = sin
        elif r['excepcion'].startswith('solo corre'):
            r['revision_excepcion'] = despues
        else:
            raise SystemExit('sin decisión: ' + f)
    elif r['funcion'] in rech:
        r['revision_excepcion'] = rech[r['funcion']]
assert n == 90, n
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in raw else '\n')
w.writeheader(); w.writerows(rows)
open(P, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('filas T5:', n)
