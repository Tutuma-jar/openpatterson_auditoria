# mut.py (T9R 6.ª): mutaciones en worktrees/T9R6_mut (08f82f8), perfil `pruebas`, vectores_t9.
# Uso: [TODAS=1] [LISTA=archivo] python mut.py [id...]. Con TODAS=1 corre todas las pruebas indicadas aunque una falle.
# Las pruebas: VIVAS (todas las de T9 y sim) para las que T9.md da por vivas y las mías; las suyas para la muestra.
import os, subprocess, sys, runpy, time
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
SUF = os.environ.get('SUF', '')
W = B + r'\worktrees\T9R6_mut' + SUF
OUT = B + r'\t9r6\mut' + SUF
os.makedirs(OUT, exist_ok=True)
TODAS = os.environ.get('TODAS') == '1'
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\target_revision_mut' + SUF
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; PA = 'crates/sim/src/partida.rs'; PY = 'crates/sim/src/proyectil.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
TODO = [RE, PT, L2, JU, 'sim']
# Las de t9f: la lista base de t9f/mut.py (hasta «for extra») y las de ramas/mut1-3.py.
src = open(B + r'\t9f\mut.py', encoding='utf-8').read()
g = {'__name__': 'x', 'os': os, 'sys': sys}
exec(src.split('\nfor extra in')[0].replace("os.makedirs(OUT, exist_ok=True)", ""), g)
MUT = list(g['MUT'])
for f in ('mut1.py', 'mut2.py', 'mut3.py'):
    MUT += runpy.run_path(os.path.join(B, 't9f', 'ramas', f))['MUT']
# Las mías (E1-E3 de la 5.ª revisión).
MIAS = [
 ('r6pd', 'E1 mía: Powerups_Pause deja el tiempo en -t-1', PA, '            if x.tiempo > 0 {\n                x.tiempo = -x.tiempo;', '            if x.tiempo > 0 {\n                x.tiempo = -x.tiempo - 1;', TODO),
 ('r6pr', 'E1 mía: Player_StartDeath pausa al que muere y no al rival', PA, '            self.jugadores[r].partida.pausar();', '            let _ = r;\n            self.jugadores[i].partida.pausar();', TODO),
 ('r6xa', 'E3 mía: al acabarse RANDOM no vuelven los mandos (REVERSE sí)', PA, '            Poder::Reves | Poder::Azar => self.jugadores[i].partida.mandos = None,', '            Poder::Reves => self.jugadores[i].partida.mandos = None,', TODO),
 ('r6xr', 'E3 mía: al acabarse REVERSE no vuelven los mandos (RANDOM sí)', PA, '            Poder::Reves | Poder::Azar => self.jugadores[i].partida.mandos = None,', '            Poder::Azar => self.jugadores[i].partida.mandos = None,', TODO),
 ('r6xs', 'E3 mía: Powerups_Update solo llama a Powerup_Expire con flag', PA, '                    self.acabar_potenciador(i, poder);\n                    continue;', '                    if todos {\n                        self.acabar_potenciador(i, poder);\n                    }\n                    continue;', TODO),
 ('r6xo', 'E3 mía: FORCE se apaga aunque el otro lo tenga', PA, '                if !otro {\n                    self.partida.empuje = 0;', '                if !otro || true {\n                    self.partida.empuje = 0;', TODO),
 ('r6dm', 'E2 mía: DAMAGE_DOWN va al dueño (no es malo)', PA, '            Poder::MenosDano\n                | Poder::Parado', '            Poder::Parado', TODO),
 ('r6dd', 'E2 mía: DAMAGE_DOWN dura 0x4B1', PA, '            Poder::CambioMunicion => 0,\n            _ => 0x4B0,', '            Poder::CambioMunicion => 0,\n            Poder::MenosDano => 0x4B1,\n            _ => 0x4B0,', TODO),
 ('r6da', 'E2 mía: AIR dura 0x4AF', PA, '            Poder::CambioMunicion => 0,\n            _ => 0x4B0,', '            Poder::CambioMunicion => 0,\n            Poder::Aire => 0x4AF,\n            _ => 0x4B0,', TODO),
 ('r6dp', 'E2 mía: DAMAGE_DOWN con el parámetro + 1', PA, '            Poder::MenosDano => d.menos_dano = param,', '            Poder::MenosDano => d.menos_dano = param + 1,', TODO),
 ('r6s1', 'SelectWeapon mía: no borra switching (cambiando)', 'crates/sim/src/armas.rs', '        self.anim.poner_var(i32::from(pvar::SIGUIENTE_ARMA), 0);\n        self.cambiando = false;', '        self.anim.poner_var(i32::from(pvar::SIGUIENTE_ARMA), 0);', TODO),
 ('r6s2', 'SelectWeapon mía: PVAR_NEXT_WEAPON a 1', 'crates/sim/src/armas.rs', '        self.anim.poner_var(i32::from(pvar::SIGUIENTE_ARMA), 0);\n        self.cambiando = false;', '        self.anim.poner_var(i32::from(pvar::SIGUIENTE_ARMA), 1);\n        self.cambiando = false;', TODO),
 ('r6s3', 'SelectWeapon mía: no sale de la mira telescópica (PL_SCOPE)', 'crates/sim/src/armas.rs', '            self.zoom = (self.zoom >> 2).max(ZOOM_NORMAL);\n            self.mira = false;', '            self.zoom = (self.zoom >> 2).max(ZOOM_NORMAL);', TODO),
 ('r6s4', 'SelectWeapon mía: al salir de la mira el zum no baja', 'crates/sim/src/armas.rs', '            self.zoom = (self.zoom >> 2).max(ZOOM_NORMAL);', '            self.zoom = self.zoom.max(ZOOM_NORMAL);', TODO),
]
MUT += MIAS
POR_ID = {m[0]: m for m in MUT}
ids = sys.argv[1:]
if os.environ.get('LISTA'):
    ids += open(os.environ['LISTA'], encoding='utf-8').read().split()
FORZAR = os.environ.get('FORZAR_TODO') == '1'  # corre TODO en vez de sus pruebas

def run(tests, log):
    out = []
    for t in tests:
        if t == 'sim':
            cmd = ['cargo', 'test', '--profile', 'pruebas', '-p', 'sim', '--lib', '--no-fail-fast']
        elif t == 'game':
            cmd = ['cargo', 'test', '--profile', 'pruebas', '-p', 'game', '--lib', '--no-fail-fast']
        else:
            cmd = ['cargo', 'test', '--profile', 'pruebas', '-p', 'oraculo', '--test', t, '--no-fail-fast', '--', '--nocapture']
        r = subprocess.run(cmd, cwd=W, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        txt = r.stdout.decode('utf-8', 'replace')
        log.write('$ ' + ' '.join(cmd) + '\n' + txt + '\n')
        if 'could not compile' in txt or 'error[E' in txt:
            out.append((t, 'NO COMPILA', []))
            return out
        fallan = [l.split()[1] for l in txt.splitlines() if l.startswith('test ') and l.rstrip().endswith('FAILED')]
        out.append((t, r.returncode, fallan))
        if r.returncode != 0 and not TODAS:
            break
    return out
res = open(os.path.join(OUT, 'resumen.txt'), 'a', encoding='utf-8')
for mid in ids:
    if mid not in POR_ID:
        res.write(f'{mid} DESCONOCIDA\n'); res.flush(); continue
    _, que, f, a, b, tests = POR_ID[mid]
    if FORZAR:
        tests = list(dict.fromkeys(list(tests) + TODO))
    p = os.path.join(W, f)
    s = open(p, encoding='utf-8', newline='').read()
    if '\r\n' in s:
        a = a.replace('\n', '\r\n'); b = b.replace('\n', '\r\n')
    n = s.count(a)
    if n != 1:
        res.write(f'{mid} NO APLICADA ({n} veces): {que}\n'); res.flush(); continue
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
    t0 = time.time()
    try:
        with open(os.path.join(OUT, mid + '.log'), 'w', encoding='utf-8') as log:
            r = run(tests, log)
    finally:
        open(p, 'w', encoding='utf-8', newline='').write(s)
    if any(rc == 'NO COMPILA' for _, rc, _ in r):
        estado = 'NO COMPILA'
    else:
        estado = 'FALLA' if any(rc != 0 for _, rc, _ in r) else 'PASA'
    det = '; '.join(f'{t} rc {rc} {",".join(fl)}' for t, rc, fl in r)
    res.write(f'{mid} {estado} ({int(time.time()-t0)} s): {que} [{det}]\n'); res.flush()
res.write('fin\n'); res.flush()
