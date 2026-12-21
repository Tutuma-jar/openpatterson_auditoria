# mut.py (T9, séptimo REHAZ, t9h; el de t9r7 con mis rutas y las h*): todas las mutaciones de la tanda en worktrees/T9G_mut<SUF>, perfil `pruebas`,
# vectores_t9. Cada una corre sus pruebas y después las demás de TODO (las cuatro t9 y sim): para en la primera que
# falla; la que vive las ha pasado todas.
# Uso: [SUF=x] [LISTA=archivo] [COMPROBAR=raiz] python mut.py [id...]. COMPROBAR solo mira que cada mutación se aplique
# (una vez) en el árbol de esa raíz, sin correr nada.
import os, subprocess, sys, runpy, time
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
SUF = os.environ.get('SUF', '')
W = os.environ.get('COMPROBAR') or (B + r'\worktrees\T9R8_mut' + SUF)
OUT = B + r'\t9r8\mut' + os.environ.get('OUTSUF', SUF)  # OUTSUF: otra carpeta de salida (mutv1..3)
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\t9r8\target_mut' + SUF
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; PA = 'crates/sim/src/partida.rs'; PY = 'crates/sim/src/proyectil.rs'
AR = 'crates/sim/src/armas.rs'; MU = 'crates/sim/src/mundo.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
TODO = [RE, PT, L2, JU, 'sim']
# Las de t9r6 (las de t9f, ramas/mut1-3.py y las r6*).
src = open(B + r'\t9r6\mut.py', encoding='utf-8').read()
g = {'__name__': 'x', 'os': os, 'sys': sys, 'runpy': runpy}
exec(src.split('\nMUT += MIAS')[0].replace("os.makedirs(OUT, exist_ok=True)", ""), g)
MUT = list(g['MUT']) + list(g['MIAS'])
# Los textos que han cambiado con las funciones sacadas en t9g (el cambio que hacen es el mismo).
CAMBIOS = {
    # leer se parte en paso + lectura (commit de este REHAZ): la condición queda en lectura.
    'aka2': ('crates/sim/src/jugador.rs', '        if self.valor == 0 && direccion(e) == 0 && e != 0 {\n',
             '        if false && self.valor == 0 && direccion(e) == 0 && e != 0 {\n'),
 'ajn6': (PY, '        modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA\n    )\n}',
          '        modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO\n    )\n}'),
 'akw3': (J, '    m < modo::APUNTAR_PRECISION || apuntando\n', '    m < modo::APUNTAR_PRECISION || !apuntando\n'),
 'ajk4': (J, '        !self.vuelo && self.muerte <= 1 && self.camara.is_none()\n',
          '        !self.vuelo && self.camara.is_none()\n'),
 'ahn2': (PA, '        if esc.partida.activa {\n            self.elegir_salida(esc, i, pos);',
          '        if !esc.partida.activa {\n            self.elegir_salida(esc, i, pos);'),
 'ahw1': (PA, '    pub fn volver(&mut self, esc: &Escenario, i: usize, pos: Vec3Fx) {\n        self.reiniciar_potenciadores(i);',
          '    pub fn volver(&mut self, esc: &Escenario, i: usize, pos: Vec3Fx) {\n        let _ = i;'),
 'ahu3': (PA, '        if let Some(r) = self.rival(i) {\n            self.jugadores[r].partida.burla = false;',
          '        if let Some(r) = self.rival(i) {\n            let _ = r;'),
 'ahb7': (J, '    crate::partida::snd0::CAIDA_A + rand.hasta(2) as i16',
          '    crate::partida::snd0::CAIDA_A + { let _ = &rand; 0 }'),
 'ajc14': (PA, '        self.contar_potenciadores(i, false);\n', '        let _ = i;\n'),
 'agw2': ('crates/game/src/nivel.rs', '.get(usize::from(personajes[k % 2]))', '.get(usize::from(personajes[0]))'),
 'akw1': (J, '        self.ejes[CABECEO].stick(andar)\n', '        -self.ejes[CABECEO].stick(andar)\n'),
 'akh2': (MU, '    if guardada && d.sonido_guardar[0] >= 0 {', '    if false && guardada && d.sonido_guardar[0] >= 0 {'),
}
NUEVAS = [
 ('r7c', 'Arreglo t9g: el retroceso del cohete sin la escala de su modelo', 'crates/game/src/escenario.rs',
  '                    bsd.obj_def(sim::proyectil::MODELO_COHETE)\n                        .map_or(0x1_0000, |c| c.scale[2])',
  '                    0x1_0000', TODO),
 ('r7g', 'Arreglo t9g: la granada traza de la mano hacia atrás', PY,
  '    if let Some(c) = rayo::mundo(esc, atras, p.pos) {', '    if let Some(c) = rayo::mundo(esc, p.pos, atras) {', TODO),
]
for i, m in enumerate(MUT):
    if m[0] in CAMBIOS:
        f, a, b = CAMBIOS[m[0]]
        MUT[i] = (m[0], m[1], f, a, b, m[5])
MUT += NUEVAS

J7 = 'crates/sim/src/jugador.rs'; PA7 = 'crates/sim/src/partida.rs'; PY7 = 'crates/sim/src/proyectil.rs'
AR7 = 'crates/sim/src/armas.rs'; MU7 = 'crates/sim/src/mundo.rs'
MIAS7 = [
 ('q1', 'T9R7: la voz de enfundar con volumen 0x1_0001', MU7,
  '        let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0000);\n        sonidos.push(s.tono(0x8000, 0x3334)',
  '        let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0001);\n        sonidos.push(s.tono(0x8000, 0x3334)', TODO),
 ('q2', 'T9R7: la voz de enfundar con otra variación de tono (0x3330)', MU7,
  '        let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0000);\n        sonidos.push(s.tono(0x8000, 0x3334).banderas(banderas));',
  '        let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0000);\n        sonidos.push(s.tono(0x8000, 0x3330).banderas(banderas));', TODO),
 ('q3', 'T9R7: la voz de enfundar sin sus banderas', MU7,
  '        let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0000);\n        sonidos.push(s.tono(0x8000, 0x3334).banderas(banderas));',
  '        let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0000);\n        sonidos.push(s.tono(0x8000, 0x3334).banderas(0));', TODO),
 ('q4', 'T9R7: cabeceo con andar también en APUNTAR_PRECISION sin apuntar (<=)', J7,
  '    m < modo::APUNTAR_PRECISION || apuntando\n', '    m <= modo::APUNTAR_PRECISION || apuntando\n', TODO),
 ('q5', 'T9R7: al volver pierde la burla él y no el rival', PA7,
  '        if let Some(r) = self.rival(i) {\n            self.jugadores[r].partida.burla = false;\n        }\n        if esc.partida.activa {\n            self.elegir_salida',
  '        if let Some(r) = self.rival(i) {\n            let _ = r;\n            self.jugadores[i].partida.burla = false;\n        }\n        if esc.partida.activa {\n            self.elegir_salida', TODO),
 ('q6', 'T9R7: la granada que choca se pone 6/1024 del eje atrás y no 5/1024', PY7,
  'i32::from(c.punto[k]) + ((-dir[k] * 5) >> 10)', 'i32::from(c.punto[k]) + ((-dir[k] * 6) >> 10)', TODO),
 ('q7', 'T9R7: la granada bajo el suelo con la subida limitada a 0x38', PY7,
  '    if bajo_suelo(p) && p.vel.y.0 > 0x37_0000 {\n        p.vel.y = Fx(0x37_0000);',
  '    if bajo_suelo(p) && p.vel.y.0 > 0x38_0000 {\n        p.vel.y = Fx(0x38_0000);', TODO),
 ('q8', 'T9R7: el retroceso baja 0x8000 por paso', AR7,
  '            self.retroceso -= 0x7FFF;', '            self.retroceso -= 0x8000;', TODO),
 ('q9', 'T9R7: el retroceso negativo sube 0x2000', AR7,
  '            self.retroceso += 0x1FFF;', '            self.retroceso += 0x2000;', TODO),
 ('q10', 'T9R7: al pulsar, la carga empieza en 1', AR7,
  '                } else {\n                    self.carga = 0;\n                }', '                } else {\n                    self.carga = 1;\n                }', TODO),
 ('q11', 'T9R7: el empujón frena un octavo de la velocidad y no un cuarto (x)', J7,
  '                self.mov.x = self.mov.x - Fx(self.vel.x.0 >> 2) + self.empuje.x;',
  '                self.mov.x = self.mov.x - Fx(self.vel.x.0 >> 3) + self.empuje.x;', TODO),
 ('q12', 'T9R7: el anuncio dura un paso más (>)', PA7,
  '            if a.pasos >= a.dura {', '            if a.pasos > a.dura {', TODO),
 ('q13', 'T9R7: las dos muestras de la caída cambiadas', J7,
  '    crate::partida::snd0::CAIDA_A + rand.hasta(2) as i16', '    crate::partida::snd0::CAIDA_A + 1 - rand.hasta(2) as i16', TODO),
 ('q14', 'T9R7: APUNTAR_TIRO no dispara a la mira', PY7,
  '        modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA\n    )\n}',
  '        modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA\n    )\n}', TODO),
 ('q15', 'T9R7: el que acaba de morir (muerte 1) ya no choca', J7,
  '        !self.vuelo && self.muerte <= 1 && self.camara.is_none()\n', '        !self.vuelo && self.muerte < 1 && self.camara.is_none()\n', TODO),
 ('q16', 'T9R7: el retroceso del cohete con la escala + 1/4096', PY7,
  '    let n = eje.map(|c| (c * (escala >> 4)) >> 12);', '    let n = eje.map(|c| (c * ((escala >> 4) + 1)) >> 12);', TODO),
]
MUT += MIAS7
exec(open(B + r'\t9h\mias8.py', encoding='utf-8').read())

# Las de la octava revisión (t9r8).
PYR = 'crates/sim/src/proyectil.rs'; MUR = 'crates/sim/src/mundo.rs'
MIAS_R8 = [
 ('r8c1', 'T9R8: el casquillo del disparo con tono 0x1_4001', PYR,
  '            self.casquillo(pos, 0x1_4000);\n', '            self.casquillo(pos, 0x1_4001);\n', TODO),
 ('r8c2', 'T9R8: el casquillo del disparo una unidad más a la derecha (x + 1)', PYR,
  '            self.casquillo(pos, 0x1_4000);\n', '            self.casquillo({ let mut q = pos; q.x.0 += 1; q }, 0x1_4000);\n', TODO),
 ('r8c3', 'T9R8: el golpe de bala con variación de tono 0x7FFE', PYR,
  '                Sonido::new(0, n, Some(h), pos, 0x2_0000).tono(0x1_0000, 0x7FFF),\n',
  '                Sonido::new(0, n, Some(h), pos, 0x2_0000).tono(0x1_0000, 0x7FFE),\n', TODO),
 ('r8c4', 'T9R8: el culatazo recibido con variación de tono 0x3332', PYR,
  '                Sonido::new(0, snd0::CULATAZO, Some(h), pos, 0x2_0000).tono(0x1_0000, 0x3333),\n',
  '                Sonido::new(0, snd0::CULATAZO, Some(h), pos, 0x2_0000).tono(0x1_0000, 0x3332),\n', TODO),
 ('r8c5', 'T9R8: el quejido el 31 % de las veces (<= 30)', PYR,
  '        if self.rand.hasta(100) < 30 {\n            let s = if esc.partida.activa {',
  '        if self.rand.hasta(100) <= 30 {\n            let s = if esc.partida.activa {', TODO),
 ('r8c6', 'T9R8: el quejido de la partida de las dos primeras muestras', PYR,
  '                let n = self.rand.hasta(3) as i16;\n', '                let n = self.rand.hasta(2) as i16;\n', TODO),
 ('r8c7', 'T9R8: el disparo normal con volumen 0x1_8000', PYR,
  '        _ => 0x1_7FFF,\n', '        _ => 0x1_8000,\n', TODO),
 ('r8c9', 'T9R8: las voces del locutor detrás de las del paso', MUR,
  '        self.sonidos.splice(0..0, locutor);\n', '        self.sonidos.extend(locutor);\n', TODO),
 ('r8c12', 'T9R8: 530cb4c deshecho: el quejido de la campaña también en la partida', PYR,
  '            let s = if esc.partida.activa {\n                let n = self.rand.hasta(3) as i16;',
  '            let s = if false && esc.partida.activa {\n                let n = self.rand.hasta(3) as i16;', TODO),
]

# La voz de enfundar de verdad (sonidos_guardar_recargar, mundo.rs:105-110): las q1-q3, h1 y h2 de t9h/mias8.py
# mutan sonido_sacar, que es la voz de sacar el arma (Player_SelectWeapon).
GR = '        let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0000);\n        sonidos.push(s.tono(0x8000, 0x3334).banderas(banderas));\n'
MIAS_R8 += [
 ('q1o', 'T9R8: la voz de ENFUNDAR (sonidos_guardar_recargar) con volumen 0x1_0001', MUR, GR, GR.replace('0x1_0000', '0x1_0001'), TODO),
 ('q2o', 'T9R8: la voz de ENFUNDAR con variación de tono 0x3330', MUR, GR, GR.replace('0x3334', '0x3330'), TODO),
 ('q3o', 'T9R8: la voz de ENFUNDAR sin banderas', MUR, GR, GR.replace('.banderas(banderas)', '.banderas(0)'), TODO),
 ('h1o', 'T9R8: la voz de ENFUNDAR con alcance 1', MUR, GR, GR.replace('.banderas(banderas));', '.banderas(banderas).alcance(1));'), TODO),
 ('h2o', 'T9R8: la voz de ENFUNDAR sin emisor', MUR, GR, GR.replace('Some(h)', 'None'), TODO),
]
MUT += MIAS_R8
POR_ID = {m[0]: m for m in MUT}
ids = sys.argv[1:]
if os.environ.get('LISTA'):
    ids += open(os.environ['LISTA'], encoding='utf-8').read().split()
if not ids:
    ids = [m[0] for m in MUT]

def aplicar(mid):
    _, que, f, a, b, tests = POR_ID[mid]
    p = os.path.join(W, f)
    s = open(p, encoding='utf-8', newline='').read()
    if '\r\n' in s:
        a = a.replace('\n', '\r\n'); b = b.replace('\n', '\r\n')
    return p, s, a, b, s.count(a)

if os.environ.get('COMPROBAR'):
    for mid in ids:
        if mid not in POR_ID:
            print(mid, 'DESCONOCIDA'); continue
        n = aplicar(mid)[4]
        if n != 1:
            print(mid, n, POR_ID[mid][2], repr(POR_ID[mid][3][:90]))
    print('comprobadas', len(ids))
    sys.exit(0)

os.makedirs(OUT, exist_ok=True)
def run(tests, log):
    out = []
    for t in tests:
        if t == 'sim':
            cmd = ['cargo', 'test', '--profile', 'pruebas', '-p', 'sim', '--lib', '--no-fail-fast']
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
        if r.returncode != 0:
            break
    return out
res = open(os.path.join(OUT, 'resumen.txt'), 'a', encoding='utf-8')
for mid in ids:
    if mid not in POR_ID:
        res.write(f'{mid} DESCONOCIDA\n'); res.flush(); continue
    _, que, f, a, b, tests = POR_ID[mid]
    tests = list(dict.fromkeys(list(tests) + TODO))
    p, s, a, b, n = aplicar(mid)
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
