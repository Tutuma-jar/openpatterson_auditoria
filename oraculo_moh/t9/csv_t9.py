# Rellena las filas T9 de funciones.csv: ejecucion (de recuento.json), resultado, prueba, commit y excepcion, y pone al
# día equivalente_port en HEAD (la línea de la definición de cada nombre). Copia de antes en funciones_antes_t9.csv.
import csv, io, json, os, re, shutil
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
B = os.path.dirname(os.path.abspath(__file__))
rec = json.load(open(os.path.join(B, 'recuento.json'), encoding='utf-8'))
NOTA = {}
for l in open(os.path.join(B, 'filas.txt'), encoding='utf-8'):
    f = l.split(' ')[0]
    NOTA[f] = l.split(' | ', 1)[1].strip() if ' | ' in l else ''
NC = 34
C2, C3 = '0204125', '3e79537'


def t(*ns):
    return '; '.join('tools/oraculo/tests/t9_level2p.rs::' + n for n in ns)


def total(f):
    return sum(v[0] for v in rec.get(f, {}).values())


def ejecucion(f):
    r = rec.get(f, {})
    if not r:
        return 'ninguna llamada en las %d corridas de nativo_level2p (ni como asm_)' % NC
    orden = sorted(r.items(), key=lambda x: (-x[1][0], x[0]))
    g0, (n0, p0) = orden[0]
    s = '%s: %d llamadas, primera en el paso %d (%d en %d corridas)' % (g0, n0, p0, total(f), len(r))
    return '; '.join([s] + ['%s: %d' % (g, v[0]) for g, v in orden[1:9]])


PD = 'partida_dos_jugadores'
DIG = ('el port solo sigue paso a paso las corridas dig_12_* (%s: las dos posiciones, guiñadas, salud, altura, bajas y '
       'ranura de los dos jugadores) hasta sus pasos de acuerdo (2508, 1162, 627, 271, 893 y 3599)' % t(PD))
GOLPES = ('los golpes entre jugadores de las corridas dig llegan después de los pasos de acuerdo (dig_12_2: 3288, '
          'dig_12_4: 1014, dig_12_5: 2845), con el port ya por otro sitio, y en las demás corridas el port no sigue al '
          'nativo paso a paso: ' + DIG)
POT = ('los vectores no tipan el PickupCtl (obj->ctl): no dan la clase del recogible ni lo que da, y en las corridas dig '
       'nadie coge un potenciador antes de los pasos de acuerdo; ' + DIG)
SIN = 'sin ejecutar: ' + ejecucion('PlayerBodyPose_Stub')
P_OT = ('P: lo que dibuja no se compara: el port no tiene OT ni pantalla partida (cada jugador ve su vista entera en su '
        'equipo, docs/divergencias.md) y el comparador P solo compara los sonidos pedidos (informes/N3.md)')
P_SON = ('P: pide voces del locutor o sonidos; el comparador P de sonidos (informes/N3.md) es de LEVEL y no tiene corridas '
         'de LEVEL2P; su cola (SoundQueue_Push) se compara aparte')
EN_LINEA = (' gcc -O2 la puede poner en línea en su llamador (el hook de llamadas del nativo no la ve), pero tampoco hay '
            'en las corridas ningún asm_ suyo')
SIN_PRUEBA = 'sin prueba en T9: corre en el nativo, pero su efecto no se compara con el código del juego: ' + DIG

D = {
    'Player_Init': ('arreglado', t('player_init'), C2, ''),
    'Powerup_InitHealth': ('arreglado', t('powerup_init_health'), C2, ''),
    'Player_SetCrouching': ('arreglado', t('player_set_crouching'), C3, ''),
    'Player_SetStanding': ('igual', t('player_set_standing'), '', ''),
    'Player_SelectWeapon': ('arreglado', t('player_select_weapon', PD), C2 + '; ' + C3 + '; d8fd4ee', ''),
    'Obj_UpdateBounds': ('arreglado', t('player_set_crouching') + ' (el centro de la esfera, sim::objetos::limites)', C3, ''),
    'Player_Control': ('arreglado', t(PD) + ' (spin.y solo en los modos de tiro: dig_12_1 fallaba en el paso 1305)', C3, ''),
    'Player_UpdateAim': ('arreglado', t(PD) + ' (la recta de la mira: dig_12_2 fallaba en el paso 1067)', C3, ''),
    'Player_Update': ('arreglado', t(PD) + ' (ctlMode antes del cambio de arma: dig_12_5 fallaba en el paso 283)', C3, ''),
    'Player_GetCtlMode': ('igual', t(PD), '', ''),
    'Player_NextSlot': ('igual', t('player_next_slot'), '', ''),
    'Obj_ApproxDistXZ': ('igual', t('obj_approx_dist_xz'), '', ''),
    'Pickup_FindKind': ('igual', t('pickup_find_kind'), '', ''),
    'Match_ReadLimits': ('igual', t('match_read_limits'), '', ''),
    'inl_Rival': ('igual', t('inl_rival'), '', ''),
}
for f in ['Powerup_InitFireRate', 'Powerup_InitRicochet', 'Powerup_InitDamageUp', 'Powerup_InitSwapAmmo',
          'Powerup_InitFreeze', 'Powerup_InitSlow', 'Powerup_InitReverse', 'Powerup_InitRandom', 'Powerup_InitForce']:
    D[f] = ('igual', t('powerup_init_potenciadores'), '', '')
D['Powerup_InitDrop'] = ('', '', '', 'solo en vacío: función vacía (powerup.c:530); %s comprueba que no escribe nada en sus '
                         '%d llamadas, y en el port no hay nada que la haga ni que mutar (la clase es Efecto::Suelta)'
                         % (t('powerup_init_potenciadores'), total('Powerup_InitDrop')))
D['Powerup_OnTouchHealth'] = ('', '', '', 'sin prueba con datos: el tope de la salud que da (0x200000, powerup.c:131) lo pone '
                              'el port con la salud llena del jugador (crates/sim/src/recogible.rs, .min(vida_max), 0x200000 '
                              'en la partida desde %s); ' % C2 + POT)
ESPECIAL = {
    'Player_OnDamage': GOLPES, 'Obj_Hurt': GOLPES, 'Player_AddKills': GOLPES, 'Player_StartDeath': GOLPES,
    'Player_DropPowerup': GOLPES, 'Player_Respawn': GOLPES, 'Level_Respawn': GOLPES, 'Player_UpdateDead': GOLPES,
    'Player_PickSpawnPoint': GOLPES, 'Powerups_Pause': GOLPES, 'Match_ShowResults': GOLPES, 'Player_CountHit': GOLPES,
    'Player_CountMelee': GOLPES, 'Projectile_Create': GOLPES + '; la nota c (la bala del jugador 0 ve al 1 tras la pasada '
    'de choques) queda como hallazgo', 'Obj_CollideAll': GOLPES + '; la nota c queda como hallazgo',
    'Ladder_Update': 'sin prueba en T9: la única escalera de las corridas dig (dig_12_3) diverge en el paso 627 por el eje '
    'digital de andar (0x22E000 en el nativo, 0x230000 en el port), fuera de T9 (hallazgo)',
}
for f in ['inl_LadderCheck', 'Player_ClimbLadder']:
    ESPECIAL[f] = ESPECIAL['Ladder_Update']
for f in NOTA:
    if f.startswith('Powerup_OnTouch') and f != 'Powerup_OnTouchHealth':
        ESPECIAL[f] = 'sin prueba con datos: ' + POT
for f in ['Powerup_Announce', 'Powerup_Taken', 'Powerup_CanTake', 'Powerup_Update', 'Powerup_UpdateFalling',
          'Powerup_UpdateHidden', 'Powerups_Resume', 'Powerups_Update', 'Pickup_Create', 'Powerup_InitAmmo',
          'Powerup_InitWeaponAmmo', 'SpawnEntityPickup', 'Pickup_CreateForEntity']:
    ESPECIAL[f] = 'sin prueba en T9: ' + POT
EN_LINEA_F = {'Powerup_Grant', 'Powerup_Expire', 'CtlLoadSchemeAltered', 'NearestPlayer', 'PlayerPitchCenter',
              'CtlAxisSetStick', 'CtlDigitalSetButtons'}


def excepcion(f, metodo, eq):
    nota = NOTA.get(f, '')
    if not rec.get(f):
        s = SIN
        if f in EN_LINEA_F:
            s += ';' + EN_LINEA
        return s + ('; ' + nota if nota else '')
    if f in ESPECIAL:
        return ESPECIAL[f]
    if eq == 'ninguno':
        return 'sin equivalente en el port: ' + nota
    if metodo == 'P':
        son = f in ('AnnounceMatchStart', 'AnnounceLeader', 'Sound_CalcVolume', 'MuteVoices')
        return (P_SON if son else P_OT) + ('; ' + nota if nota else '')
    return SIN_PRUEBA + ('; ' + nota if nota else '')


def defs(ruta, nombre):
    L = open(os.path.join(REPO, ruta), encoding='utf-8').read().split('\n')
    defn = re.compile(r'\b(fn|const|struct|enum|static|type|mod)\s+' + re.escape(nombre) + r'\b')
    return [i + 1 for i, l in enumerate(L) if defn.search(l)]


def cita(ruta, linea, nombre):
    ds = defs(ruta, nombre.split('::')[-1])
    if not ds:
        return None
    mayores = [x for x in ds if x >= linea]
    cerca = min(ds, key=lambda x: abs(x - linea))
    return '%s:%d (%s)' % (ruta, cerca, nombre)


shutil.copy(R, os.path.join(B, 'funciones_antes_t9.csv'))
txt = open(R, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(txt)))
campos = list(filas[0].keys())
n = 0
sin_def = []
for f in filas:
    if f['tanda'] != 'T9':
        continue
    fn = f['funcion']
    if fn in D:
        res, pr, com, exc = D[fn]
    else:
        res, pr, com, exc = '', '', '', excepcion(fn, f['metodo'], f['equivalente_port'].strip())
    f['ejecucion'] = ejecucion(fn)
    f['resultado'] = res
    f['prueba'] = pr
    f['commit'] = com
    f['excepcion'] = exc
    eq = f['equivalente_port'].strip()
    if eq != 'ninguno':
        nuevas = []
        for p in [p.strip() for p in eq.split('; ')]:
            m = re.match(r'([\w/.-]+\.rs):(\d+) \(([\w:]+)\)$', p)
            assert m, (fn, p)
            c = cita(m.group(1), int(m.group(2)), m.group(3))
            if c is None:
                sin_def.append((fn, p))
                c = p
            nuevas.append(c)
        f['equivalente_port'] = '; '.join(nuevas)
    n += 1
assert n == 223, n
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in txt else '\n')
w.writeheader()
w.writerows(filas)
open(R, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('filas', n)
print('sin definición', sin_def)
