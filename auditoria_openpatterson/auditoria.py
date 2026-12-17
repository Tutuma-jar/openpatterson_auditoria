# archivo: auditoria.py
"""Inventario del decomp y del port, mapa decomp->port, reparto en módulos y prompts de la auditoría.

Uso: python -I auditoria.py --decomp DIR --port DIR [--salida DIR]
Sin --salida solo imprime el resumen; con --salida escribe los CSV, los módulos y los prompts."""
import argparse, collections, csv, os, re, sys

BS = chr(92)
NL = chr(10)


def blank(t):
    return re.sub(r'[^\n]', ' ', t)


# ---------------------------------------------------------------- C
def strip_c(src):
    out = []; i = 0; n = len(src)
    while i < n:
        if src.startswith('/*', i):
            j = src.find('*/', i + 2); j = n if j < 0 else j + 2
            out.append(blank(src[i:j])); i = j
        elif src.startswith('//', i):
            j = src.find(NL, i); j = n if j < 0 else j
            out.append(' ' * (j - i)); i = j
        elif src[i] in ('"', "'"):
            q = src[i]; j = i + 1
            while j < n and src[j] != q and src[j] != NL:
                j += 2 if src[j] == BS else 1
            j = min(j, n)
            if j < n and src[j] == q:
                out.append(q + blank(src[i + 1:j]) + q); i = j + 1
            else:
                out.append(blank(src[i:j])); i = j
        else:
            out.append(src[i]); i += 1
    return ''.join(out)


def cond_eval(expr, defs):
    e = re.sub(r'defined\s*\(\s*(\w+)\s*\)|defined\s+(\w+)',
               lambda m: ' 1 ' if (m.group(1) or m.group(2)) in defs else ' 0 ', expr)
    e = e.replace('&&', ' and ').replace('||', ' or ')
    e = re.sub(r'!(?!=)', ' not ', e)
    e = re.sub(r'\b[A-Za-z_]\w*\b',
               lambda m: m.group(0) if m.group(0) in ('and', 'or', 'not') else ('1' if m.group(0) in defs else '0'), e)
    try:
        return bool(eval(e, {'__builtins__': {}}))
    except Exception:
        return True


def preprocess(s, defs):
    defs = set(defs); out = []; stack = []; act = True; cont = False
    for ln in s.split(NL):
        if cont:
            cont = ln.rstrip().endswith(BS); out.append(''); continue
        m = re.match(r'\s*#\s*(\w+)(.*)', ln)
        if not m:
            out.append(ln if act else ''); continue
        cont = ln.rstrip().endswith(BS)
        d, rest = m.group(1), m.group(2); w = rest.split()
        if d in ('if', 'ifdef', 'ifndef'):
            c = cond_eval(rest, defs) if d == 'if' else (((w[0] in defs) == (d == 'ifdef')) if w else True)
            stack.append([act, c]); act = act and c
        elif d == 'elif':
            par, taken = stack[-1]; c = (not taken) and cond_eval(rest, defs)
            stack[-1][1] = taken or c; act = par and c
        elif d == 'else':
            par, taken = stack[-1]; act = par and not taken; stack[-1][1] = True
        elif d == 'endif':
            act = stack.pop()[0]
        elif d == 'define' and act and w:
            defs.add(re.match(r'\w+', w[0]).group(0))
        elif d == 'undef' and act and w:
            defs.discard(w[0])
        out.append('')
    return NL.join(out)


HEAD_RE = re.compile(r'(?:\b[A-Z][A-Z0-9]*\(\s*(\w+)\s*\)|\b([A-Za-z_]\w*))\s*\(([^;{}]*)\)\s*$', re.S)
ATTR_RE = re.compile(r'__attribute__\s*\(\(.*?\)\)', re.S)
KW = {'if', 'while', 'for', 'switch', 'sizeof', 'return', 'do', 'else'}


def scan_c(s):
    """Funciones definidas en un texto C ya sin comentarios ni preprocesador: (nombre, inicio, fin, tipo)."""
    res = []; depth = 0; last = 0; cur = None; bad = False
    for i, c in enumerate(s):
        if c == '{':
            if depth == 0:
                head = ATTR_RE.sub(' ', s[last:i]); cur = None
                m = HEAD_RE.search(head)
                if m and not re.search(r'=\s*$', head):
                    name = m.group(1) or m.group(2)
                    if name not in KW:
                        lead = len(s[last:i]) - len(s[last:i].lstrip())
                        kind = 'inline' if re.search(r'\binline\b', head) else ('static' if re.search(r'\bstatic\b', head) else 'func')
                        cur = [name, s.count(NL, 0, last + lead) + 1, kind]
            depth += 1
        elif c == '}':
            depth -= 1
            if depth < 0:
                bad = True; depth = 0
            if depth == 0:
                if cur:
                    res.append((cur[0], cur[1], s.count(NL, 0, i) + 1, cur[2]))
                cur = None; last = i + 1
        elif c == ';' and depth == 0:
            last = i + 1
    return res, bad or depth != 0


def configs_for(path):
    if path.startswith('src/level/'):
        return [('L', {'PORTABLE'}), ('2P', {'PORTABLE', 'LEVEL2P'})]
    if path.startswith('src/level2p/'):
        return [('2P', {'PORTABLE', 'LEVEL2P'})]
    return [('', {'PORTABLE'})]


def carpeta_de(path):
    p = path.split('/')
    if p[0] == 'include':
        return 'include'
    return '/'.join(p[:2]) + ('/sdk' if 'sdk' in p else '')


def decomp_inventory(root):
    rows = {}; avisos = []
    for base in ('src', 'include'):
        for dp, dn, fn in os.walk(os.path.join(root, base)):
            dn.sort()
            for f in sorted(fn):
                if not f.endswith(('.c', '.h')):
                    continue
                full = os.path.join(dp, f)
                path = os.path.relpath(full, root).replace(BS, '/')
                src = open(full, encoding='utf-8', errors='replace').read()
                stripped = strip_c(src)
                for cfg, defs in configs_for(path):
                    s = preprocess(stripped, defs)
                    found, bad = scan_c(s)
                    if bad:
                        avisos.append('llaves desequilibradas: %s (%s)' % (path, cfg or '-'))
                    for name, a, b, kind in found:
                        key = (path, a, name)
                        r = rows.setdefault(key, dict(archivo=path, linea=a, fin=b, funcion=name, tipo=kind, cfgs=set()))
                        r['fin'] = max(r['fin'], b); r['cfgs'].add(cfg)
                    for m in re.finditer(r'INCLUDE_ASM\([^,()]*,\s*(\w+)\s*\)', s):
                        ln = s.count(NL, 0, m.start()) + 1
                        r = rows.setdefault((path, ln, m.group(1)), dict(archivo=path, linea=ln, fin=ln, funcion=m.group(1), tipo='asm', cfgs=set()))
                        r['cfgs'].add(cfg)
    out = []
    for key in sorted(rows):
        r = rows[key]
        c = r.pop('cfgs')
        r['config'] = 'L+2P' if c == {'L', '2P'} else ('L' if c == {'L'} else ('2P' if c == {'2P'} else '-'))
        r['lineas'] = 0 if r['tipo'] == 'asm' else r['fin'] - r['linea'] + 1
        r['carpeta'] = carpeta_de(r['archivo'])
        r['id'] = '%s:%d' % (r['archivo'], r['linea'])
        out.append(r)
    return out, avisos


def docs_inventory(root, names):
    d = os.path.join(root, 'docs', 'motor'); out = []
    for f in sorted(os.listdir(d)):
        if not f.endswith('.md'):
            continue
        lines = open(os.path.join(d, f), encoding='utf-8').read().split(NL)
        if lines and lines[-1] == '':
            lines = lines[:-1]
        secs = [(0, '(preámbulo)')] + [(i, l[3:].strip()) for i, l in enumerate(lines) if l.startswith('## ')]
        if len(secs) > 1 and secs[1][0] == 0:
            secs = secs[1:]
        for k, (i, t) in enumerate(secs):
            j = secs[k + 1][0] if k + 1 < len(secs) else len(lines)
            text = NL.join(lines[i:j])
            cit = sorted(set(re.findall(r'[A-Za-z_]\w*', text)) & names)
            out.append(dict(id='docs/motor/%s#%d' % (f, i + 1), doc=f, seccion=t, linea=i + 1, lineas=j - i, citas=' '.join(cit)))
    return out


# ---------------------------------------------------------------- Rust
def strip_rs(src):
    out = []; i = 0; n = len(src)
    chr_re = re.compile("'(?:" + BS + BS + ".[^']{0,9}|[^'" + BS + BS + "])'")
    while i < n:
        c = src[i]
        if src.startswith('//', i):
            j = src.find(NL, i); j = n if j < 0 else j
            out.append(' ' * (j - i)); i = j
        elif src.startswith('/*', i):
            dep = 0; j = i
            while j < n:
                if src.startswith('/*', j):
                    dep += 1; j += 2
                elif src.startswith('*/', j):
                    dep -= 1; j += 2
                    if dep == 0:
                        break
                else:
                    j += 1
            out.append(blank(src[i:j])); i = j
        elif c == 'r' and re.match(r'r#*"', src[i:i + 8]) and not (i and (src[i - 1].isalnum() or src[i - 1] == '_')):
            m = re.match(r'r(#*)"', src[i:]); end = '"' + m.group(1)
            j = src.find(end, i + len(m.group(0))); j = n if j < 0 else j + len(end)
            out.append(blank(src[i:j])); i = j
        elif c == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == BS else 1
            j = min(j + 1, n); out.append(blank(src[i:j])); i = j
        elif c == "'":
            m = chr_re.match(src, i)
            if m:
                out.append(' ' * (m.end() - i)); i = m.end()
            else:
                out.append(c); i += 1
        else:
            out.append(c); i += 1
    return ''.join(out)


FN_RE = re.compile(r'^\s*(?:pub(?:\s*\([^)]*\))?\s+)?(?:(?:const|async|unsafe|extern|default)\s+)*fn\s+([A-Za-z_]\w*)')


def brace_end(s, j):
    dep = 0
    for k in range(j, len(s)):
        if s[k] == '{':
            dep += 1
        elif s[k] == '}':
            dep -= 1
            if dep == 0:
                return k
    return len(s) - 1


def port_inventory(root):
    fns = []; comments = {}
    for base in ('crates', 'tools'):
        for dp, dn, fn in os.walk(os.path.join(root, base)):
            dn[:] = sorted(x for x in dn if x not in ('target', '.git'))
            for f in sorted(fn):
                if not f.endswith('.rs'):
                    continue
                full = os.path.join(dp, f)
                path = os.path.relpath(full, root).replace(BS, '/')
                src = open(full, encoding='utf-8', errors='replace').read()
                s = strip_rs(src)
                L = s.split(NL); O = src.split(NL)
                offs = [0]
                for l in L:
                    offs.append(offs[-1] + len(l) + 1)
                line_of = lambda p: next(k for k in range(len(offs) - 1) if offs[k + 1] > p)
                test_ranges = []
                for k, l in enumerate(O):
                    if l.strip().startswith('#[cfg(test)]'):
                        for k2 in range(k + 1, min(k + 4, len(L))):
                            if re.match(r'\s*(pub\s+)?mod\s+\w+\s*\{', L[k2]):
                                e = brace_end(s, offs[k2] + L[k2].index('{'))
                                test_ranges.append((k + 1, line_of(e) + 1)); break
                es_prueba_archivo = '/tests/' in '/' + path or path.endswith('/tests.rs')
                cm = []
                for o, l in zip(O, L):
                    cm.append(''.join(oc if lc != oc else ' ' for oc, lc in zip(o, l)))
                comments[path] = cm
                crate = path.split('/')[1]
                for k, l in enumerate(L):
                    m = FN_RE.match(l)
                    if not m:
                        continue
                    p = offs[k] + m.end(); dep = 0; endl = k; q = p
                    while q < len(s):
                        ch = s[q]
                        if ch in '([':
                            dep += 1
                        elif ch in ')]':
                            dep -= 1
                        elif dep == 0 and ch == ';':
                            endl = line_of(q); break
                        elif dep == 0 and ch == '{':
                            endl = line_of(brace_end(s, q)); break
                        q += 1
                    a = k + 1; b = endl + 1
                    lead = k
                    while lead > 0 and re.match(r'\s*(//|#\[)', O[lead - 1]):
                        lead -= 1
                    prueba = es_prueba_archivo or any(x <= a <= y for x, y in test_ranges) or (k > 0 and '#[test]' in O[k - 1])
                    fns.append(dict(id='%s:%d' % (path, a), crate=crate, archivo=path, linea=a, fin=b, lineas=b - a + 1,
                                    fn=m.group(1), prueba='si' if prueba else 'no', _lead=lead + 1))
    return fns, comments


# ---------------------------------------------------------------- reglas
MATH = ('ratan2 rand srand ApplyRotMatrix RotMatrixX RotMatrixY RotMatrixZ RotMatrix RotMatrixYXZ SquareRoot0 SquareRoot12 '
        'TransMatrix ApplyMatrixLV ApplyMatrixSV ApplyMatrix RotTrans RotTransSV RotTransPers OuterProduct12 ScaleMatrix '
        'TransposeMatrix MulMatrix MulMatrix0 MulMatrix2 rcos rsin sin_1 libc_abs libc_labs SetRotMatrix SetTransMatrix '
        'VectorNormal VectorNormalS VectorNormalSS').split()
MATH_RE = '^(' + '|'.join(MATH) + ')$'
GENERIC = set('main memcpy memset memmove memchr printf sprintf free malloc calloc abs labs asm write read open close '
              'puts strlen strcpy strcat strcmp strncpy atoi atol tolower toupper bzero erase prnt lseek'.split())

# (destino, regex de ruta, regex de nombre, motivo, config o None). Gana la primera que casa.
REGLAS = [
    ('M13', r'^src/main/sdk/', MATH_RE, '', None),
    ('NA', r'^src/(main|shell)/sdk/', '', 'biblioteca PSY-Q en asm (GPU, SPU, CD, mando, libc)', None),
    ('M13', r'^src/main/game_800169FC\.c$', '', '', None),
    ('NA', r'^src/main/game_8001DFD4\.c$', '', 'arranque del ejecutable (__start)', None),
    ('M07', r'^src/main/(comp_draw\.h|skin_asm\.h|game_80010000\.c)$', '', '', None),
    ('M13', r'^src/main/main_text2\.c$', r'^main$', '', None),
    ('NA', r'^src/main/main_text2\.c$', '', 'montón, CD y carga de overlays del SLUS', None),
    ('NA', r'^src/main/', '', 'biblioteca PSY-Q en C (libgpu, libspu, libcd, libpad, libetc, FntPrint)', None),
    ('NA', r'^src/shell/game_8007\w+\.c$', '', 'bibliotecas libmcrd y libpress y parche de la tarjeta', None),
    ('NA', r'^src/shell/card\.c$', '', 'E/S de la tarjeta de memoria (el port guarda en otro formato, divergencia declarada); el contenido guardado se audita en progress.c', None),
    ('NA', r'^src/shell/memory\.c$', '', 'reserva de memoria de los menús', None),
    ('NA', r'^src/level/free_later\.c$', '', 'liberación diferida de memoria y alambre de depuración', None),
    ('M13', r'^src/level/cd\.c$', r'^Level_ReadOptions$', '', None),
    ('NA', r'^src/level/cd\.c$', '', 'lectura del CD, lista de archivos y flujos', None),
    ('M09', r'^src/level/', '', '', '2P'),
    # LEVEL
    ('M01', r'^src/level/(player|control|pad|builtin)\.c$', '', '', None),
    ('M01', r'^src/level/projectile\.c$', r'^(Player_|Weapons?_)', '', None),
    ('M03', r'^src/level/projectile\.c$', r'^Grenade_HandleRequests$', '', None),
    ('M02', r'^src/level/(projectile|obj_collide|collide|floor|walls|decal)\.c$', '', '', None),
    ('M03', r'^src/level/(enemy|enemy_attach|enemy_pool|dog|blood|ai_sight|pickup|v2)\.c$', '', '', None),
    ('M04', r'^src/level/(anim|anim_cmd|pose|matrix|tex_anim)\.c$', '', '', None),
    ('M05', r'^src/level/(script|event|trigger|scene|spawn|load_scene|prop|spin_prop)\.c$', '', '', None),
    ('M07', r'^src/level/particles\.c$', r'^Flash_', '', None),
    ('M06', r'^src/level/(particles|debris|explosion|fade|sound|music|delayed_sound|text|panel|hit_indicator|screen)\.c$', '', '', None),
    ('M13', r'^src/level/display\.c$', r'^Frame_', '', None),
    ('M07', r'^src/level/(display|camera|view|render|sky|tsp)\.c$', '', '', None),
    ('M13', r'^src/level/(main_loop|idle|objects)\.c$', '', '', None),
    ('M13', r'^src/level/\w+\.h$', '', '', None),
    ('M13', r'^include/', '', '', None),
    # LEVEL2P
    ('M08', r'^src/level2p/(player|pickup|prop)\.c$', '', '', None),
    ('M09', r'^src/level2p/', '', '', None),
    # SHELL
    ('M11', r'^src/shell/(menu|menu_draw|audio_menu|brief_menu|calib_menu|commend_menu|config_menu|ctrl_menu|dev_menu|'
            r'dwi_emp_menu|enigma_menu|eval_menu|gallery_menu)\.c$', '', '', None),
    ('M12', r'^src/shell/\w+_menu\.c$', '', '', None),
    ('M10', r'^src/shell/', '', '', None),
]

MODULOS = collections.OrderedDict([
    ('M01', 'Jugador, armas y mando'),
    ('M02', 'Proyectiles y colisión'),
    ('M03', 'Enemigos, IA y recogibles'),
    ('M04', 'Animación y poses'),
    ('M05', 'Guiones, escena y objetos del escenario'),
    ('M06', 'Efectos, sonido y HUD'),
    ('M07', 'Cámara, dibujo y arma en primera persona'),
    ('M08', 'LEVEL2P: jugador'),
    ('M09', 'LEVEL2P: partida, potenciadores y radar'),
    ('M10', 'Shell: base, recursos, progreso y vídeo'),
    ('M11', 'Shell: sistema de menús y pantallas A-G'),
    ('M12', 'Shell: pantallas L-W'),
    ('M13', 'Arranque, bucle, objetos y transversales'),
    ('M14', 'Inverso: simulación y juego'),
    ('M15', 'Inverso: app y render'),
    ('M16', 'Inverso: recursos, disco, plataforma, red y herramientas'),
])

NOTAS = {
    'M01': 'La ametralladora fija entra (Player_UpdateMounted, PL_MOUNTED): la sesión que la hizo acabó en el commit 27c43e0 y sus diferencias declaradas están en docs/divergencias.md («La ametralladora fija»).',
    'M05': 'La ametralladora fija entra (FixedGun_*): la sesión que la hizo acabó en el commit 27c43e0 (crates/sim/src/arma_fija.rs) y sus diferencias declaradas están en docs/divergencias.md («La ametralladora fija»).',
    'M07': 'src/main/comp_draw.h y skin_asm.h son asm escrito a mano transliterado a C (dibujo de compartimentos y mallas con huesos): compáralos con crates/render y crates/app/src/personajes.rs por lo que hacen, no línea a línea.',
    'M08': 'LEVEL2P es la pantalla partida, que el port no tiene: su multijugador es en red (docs/divergencias.md, «Red»). Compara cada función con la de LEVEL del mismo nombre (src/level/player.c) y di qué cambia en 2P; después, si el port lo hace con varios jugadores y si debería. Lo que solo existe en 2P y el port no necesita, «sin equivalente» con el motivo.',
    'M09': 'LEVEL2P es la pantalla partida, que el port no tiene: su multijugador es en red (docs/divergencias.md, «Red»). Compara cada función con la de LEVEL del mismo nombre y di qué cambia en 2P; después, si el port lo hace con varios jugadores y si debería. Las funciones de src/level con config 2P son las variantes que solo compila LEVEL2P.',
    'M10': 'La shell del port está en crates/game/src/shell y crates/app/src/shell.rs; sus divergencias, en docs/divergencias.md («Pantallas»).',
    'M11': 'La shell del port está en crates/game/src/shell y crates/app/src/shell.rs; sus divergencias, en docs/divergencias.md («Pantallas»): las pantallas que faltan son divergencia declarada.',
    'M12': 'La shell del port está en crates/game/src/shell y crates/app/src/shell.rs; sus divergencias, en docs/divergencias.md («Pantallas»): las pantallas que faltan son divergencia declarada.',
    'M13': 'Las funciones de libgte y libc en asm (rsin, rcos, ratan2, SquareRoot12, rand…) no tienen C en el decomp: compáralas por su comportamiento (docs/motor/plataforma.md, docs/research.md) con crates/sim/src/fijo.rs, trig.rs, gte.rs y rand.rs. Son el núcleo de los transversales de punto fijo y azar.',
}

DOC_DEFECTO = {'README.md': 'M13', 'animacion.md': 'M04', 'arranque.md': 'M13', 'camara.md': 'M07', 'colision.md': 'M02',
               'dibujo.md': 'M07', 'dos_jugadores.md': 'M09', 'efectos.md': 'M06', 'enemigos.md': 'M03', 'escena.md': 'M05',
               'guiones.md': 'M05', 'hud.md': 'M06', 'ia.md': 'M03', 'jugador.md': 'M01', 'memoria.md': 'M13',
               'memory_card.md': 'M10', 'menus.md': 'M11', 'objetos.md': 'M13', 'plataforma.md': 'M13',
               'proyectiles.md': 'M02', 'shell.md': 'M10', 'sonido.md': 'M06', 'video.md': 'M10'}

TRANSVERSALES = {
    'M01': ['entrada del mando: botones y ejes a acciones (CtlLoadScheme, CtlDigitalUpdate, curvas y zona muerta) frente a comando.rs y platform/input.rs',
            'ramas PL_MOUNTED dentro de las funciones del jugador (ametralladora fija)'],
    'M07': ['orden de dibujo y capas: tablas de ordenación, semitransparencia, HUD encima, arma encima del mundo',
            'cámara y arma en primera persona: proyección 0x190 y 0x85, ojo, cabeceo, retroceso, sacudida, zum'],
    'M09': ['ramas #ifdef/#ifndef LEVEL2P dentro de las funciones de LEVEL (lista en @OUT@/ramas_level2p.csv; la función es de otro módulo, tú revisas solo la rama): qué cambia en dos jugadores y qué hace el multijugador del port'],
    'M13': ['tiempo: pasos de lógica frente a fotogramas de dibujo (VSync, Frame_*, g_VSyncTicks, 30/60), interpolación del port entre pasos',
            'azar: rand/srand de PSY-Q frente a sim/rand.rs y el generador cosmético; quién consume números y en qué orden',
            'punto fijo: 16.16, 4.12, rsin/rcos/ratan2/SquareRoot12/VectorNormal frente a sim/fijo.rs, trig.rs y gte.rs; redondeos y desbordes',
            'orden de actualización de los objetos: lista de objetos, onUpdate, mensajes, borrado y creación dentro del paso'],
}

SINTOMAS = {
    'M01': ['Sin balas, los golpes cuerpo a cuerpo no hacen daño.'],
    'M02': ['Las balas del jugador se ven mucho menos que las de los soldados; las de los soldados están bien.'],
    'M03': ['Los soldados no reaccionan a las granadas (ojo: docs/divergencias.md lo declara, «Los soldados no ven las granadas»; di qué haría falta para hacerlo como el original).'],
    'M04': ['Las animaciones de los soldados y del arma del jugador no son fluidas: parece que se saltan fotogramas, aunque el rendimiento es bueno.'],
    'M07': ['El fogonazo del jugador no coincide con la punta del arma.',
            'El arma del jugador atraviesa todo lo que tiene cerca: suelo, paredes, soldados y armas montadas (ojo: divergencias.md declara que el arma se dibuja con el mundo sin borrar la profundidad; contrástalo con el original).'],
}

GRUPOS_INVERSO = {'M14': ('sim', 'game'), 'M15': ('app', 'render'),
                  'M16': ('assets', 'platform', 'net', 'disc', 'extract', 'replay', 'servidor')}


def asignar(r):
    for dest, rp, rn, mot, cfg in REGLAS:
        if re.search(rp, r['archivo']) and (not rn or re.search(rn, r['funcion'])) and (cfg is None or r['config'] == cfg):
            return dest, mot
    return '', ''


def nombres_citables(inv):
    out = set()
    for r in inv:
        n = r['funcion']
        if n in GENERIC or len(n) < 4:
            continue
        if '_' in n.strip('_') or re.search(r'[a-z][A-Z]', n) or n in MATH:
            out.add(n)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--decomp', required=True); ap.add_argument('--port', required=True); ap.add_argument('--salida')
    a = ap.parse_args()

    inv, avisos = decomp_inventory(a.decomp)
    names = nombres_citables(inv)
    docs = docs_inventory(a.decomp, names)
    fns, comments = port_inventory(a.port)

    # citas del port a funciones del decomp
    por_archivo = collections.defaultdict(list)
    for f in fns:
        por_archivo[f['archivo']].append(f)
    citas = collections.defaultdict(list)      # nombre -> [(archivo, linea, fn)]
    citas_arch = collections.Counter()          # (basename .c, archivo port) -> n
    fn_cita = collections.defaultdict(set)      # id fn port -> nombres
    for path, cm in comments.items():
        for k, text in enumerate(cm):
            if not text.strip():
                continue
            toks = set(re.findall(r'[A-Za-z_]\w*', text))
            for b in re.findall(r'\b(\w+)\.c\b', text):
                citas_arch[(b, path)] += 1
            hit = toks & names
            if not hit:
                continue
            ln = k + 1
            dueno = [f for f in por_archivo[path] if f['_lead'] <= ln <= f['fin']]
            dueno = max(dueno, key=lambda f: f['_lead']) if dueno else None
            for n in hit:
                citas[n].append((path, ln, dueno['fn'] if dueno else '-'))
                if dueno:
                    fn_cita[dueno['id']].add(n)

    # divergencias declaradas
    div = open(os.path.join(a.port, 'docs', 'divergencias.md'), encoding='utf-8').read()
    cut = div.find('## Provisional')
    firmes = set(re.findall(r'[A-Za-z_]\w*', div[:cut])) & names
    provis = set(re.findall(r'[A-Za-z_]\w*', div[cut:])) & names

    # candidatos por tema: archivos del port que citan otras funciones del mismo archivo del decomp o su nombre
    por_dec_arch = collections.defaultdict(collections.Counter)
    for r in inv:
        for p, ln, fnn in citas.get(r['funcion'], []):
            por_dec_arch[r['archivo']][p] += 1
    for (b, p), c in citas_arch.items():
        for r_arch in {r['archivo'] for r in inv if os.path.basename(r['archivo']) == b + '.c'}:
            por_dec_arch[r_arch][p] += c

    for r in inv:
        r['modulo'], r['motivo'] = asignar(r)
        cs = citas.get(r['funcion'], []) if r['funcion'] in names else []
        cs_fn = [c for c in cs if c[2] != '-'] or cs
        r['equivalente_port'] = '; '.join('%s:%d (%s)' % c for c in cs_fn[:3]) + (' (+%d)' % (len(cs) - 3) if len(cs) > 3 else '')
        r['candidatos_port'] = '; '.join(p for p, _ in por_dec_arch[r['archivo']].most_common(3))
        r['provisional'] = 'si' if r['funcion'] in provis else ''
        if r['modulo'] == 'NA':
            r['estado'] = 'no aplica'
        elif r['funcion'] in firmes:
            r['estado'] = 'divergencia declarada'
        elif cs:
            r['estado'] = 'con equivalente'
        elif r['candidatos_port']:
            r['estado'] = 'por confirmar (tema)'
        else:
            r['estado'] = 'sin equivalente'

    mods_dec = collections.defaultdict(set)
    for r in inv:
        mods_dec[r['funcion']].add(r['modulo'])
    for d in docs:
        cnt = collections.Counter()
        for n in d['citas'].split():
            for m in mods_dec.get(n, ()):
                if m.startswith('M'):
                    cnt[m] += 1
        dflt = DOC_DEFECTO[d['doc']]
        if cnt:
            top = max(cnt.values()); tied = sorted(m for m, c in cnt.items() if c == top)
            d['modulo'] = dflt if dflt in tied else tied[0]
        else:
            d['modulo'] = dflt

    for f in fns:
        f['citas'] = ' '.join(sorted(fn_cita.get(f['id'], ())))
        f['modulo'] = ''
        if f['prueba'] == 'no' and not f['citas']:
            f['modulo'] = next((m for m, cr in GRUPOS_INVERSO.items() if f['crate'] in cr), 'M16')

    # ramas LEVEL2P dentro de funciones de LEVEL
    ramas = []
    rango = collections.defaultdict(list)
    for r in inv:
        rango[r['archivo']].append(r)
    for path in sorted({r['archivo'] for r in inv if r['archivo'].startswith('src/level/')}):
        for k, l in enumerate(open(os.path.join(a.decomp, path), encoding='utf-8', errors='replace').read().split(NL)):
            if re.match(r'\s*#\s*(ifdef|ifndef|if|elif)\b.*LEVEL2P', l):
                ln = k + 1
                enc = [r for r in rango[path] if r['linea'] <= ln <= r['fin']]
                ramas.append(dict(archivo=path, linea=ln, directiva=l.strip(), funcion=enc[0]['funcion'] if enc else '(fuera de función)',
                                  id_funcion=enc[0]['id'] if enc else '', modulo_dueno=enc[0]['modulo'] if enc else ''))

    resumen(inv, docs, fns, ramas, avisos)
    if a.salida:
        escribir(a.salida, inv, docs, fns, ramas)


def resumen(inv, docs, fns, ramas, avisos):
    P = print
    for x in avisos:
        P('AVISO', x)
    P('== Inventario del decomp (funciones por carpeta) ==')
    P('carpeta | funciones C | líneas | asm sin C | no aplica (n/líneas)')
    tot = collections.Counter()
    for c in sorted({r['carpeta'] for r in inv}):
        rs = [r for r in inv if r['carpeta'] == c]
        fc = [r for r in rs if r['tipo'] != 'asm']; na = [r for r in rs if r['modulo'] == 'NA']
        P('%s | %d | %d | %d | %d/%d' % (c, len(fc), sum(r['lineas'] for r in fc), len(rs) - len(fc), len(na), sum(r['lineas'] for r in na)))
        tot.update(fc=len(fc), l=sum(r['lineas'] for r in fc), asm=len(rs) - len(fc), na=len(na), nal=sum(r['lineas'] for r in na))
    P('TOTAL | %d | %d | %d | %d/%d' % (tot['fc'], tot['l'], tot['asm'], tot['na'], tot['nal']))
    P('tipos:', dict(collections.Counter(r['tipo'] for r in inv)), 'config:', dict(collections.Counter(r['config'] for r in inv)))
    P('estados:', dict(collections.Counter(r['estado'] for r in inv)))
    P('== Documentos ==', len({d['doc'] for d in docs}), 'documentos,', len(docs), 'secciones,', sum(d['lineas'] for d in docs), 'líneas')
    P('== Port ==', len(fns), 'fn,', sum(f['lineas'] for f in fns), 'líneas; pruebas', sum(f['prueba'] == 'si' for f in fns),
      '; sin cita y no prueba', sum(bool(f['modulo']) for f in fns))
    P('por crate (fn / sin cita no prueba / líneas sin cita):')
    for cr in sorted({f['crate'] for f in fns}):
        fs = [f for f in fns if f['crate'] == cr]; sc = [f for f in fs if f['modulo']]
        P('  %s %d / %d / %d' % (cr, len(fs), len(sc), sum(f['lineas'] for f in sc)))
    P('== Módulos ==')
    P('módulo | nombre | funciones | líneas decomp | asm | secciones de docs | fn del port (inverso) | líneas port')
    for m, nom in MODULOS.items():
        rs = [r for r in inv if r['modulo'] == m]; ds = [d for d in docs if d['modulo'] == m]; ps = [f for f in fns if f['modulo'] == m]
        P('%s | %s | %d | %d | %d | %d (%s) | %d | %d' % (m, nom, len(rs), sum(r['lineas'] for r in rs), sum(r['tipo'] == 'asm' for r in rs),
                                                    len(ds), ','.join(sorted({d['doc'] for d in ds})), len(ps), sum(f['lineas'] for f in ps)))
    na = [r for r in inv if r['modulo'] == 'NA']
    P('NA | no aplica | %d | %d' % (len(na), sum(r['lineas'] for r in na)))
    sin = [r for r in inv if not r['modulo']]
    P('== Cobertura ==')
    P('funciones del inventario', len(inv), '; con dueño', len(inv) - len(sin), '; sin dueño', len(sin))
    for r in sin[:20]:
        P('  SIN DUEÑO', r['id'], r['funcion'])
    P('secciones de docs', len(docs), '; sin dueño', sum(not d['modulo'] for d in docs))
    P('ramas LEVEL2P dentro de LEVEL', len(ramas))


def wcsv(path, rows, cols):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore'); w.writeheader(); w.writerows(rows)


COLS_DEC = ['id', 'carpeta', 'archivo', 'linea', 'fin', 'lineas', 'funcion', 'tipo', 'config', 'modulo', 'estado', 'motivo',
            'provisional', 'equivalente_port', 'candidatos_port']
COLS_DOC = ['id', 'doc', 'seccion', 'linea', 'lineas', 'modulo', 'citas']
COLS_PORT = ['id', 'crate', 'archivo', 'linea', 'fin', 'lineas', 'fn', 'prueba', 'modulo', 'citas']


def escribir(out, inv, docs, fns, ramas):
    wcsv(os.path.join(out, 'decomp_funciones.csv'), inv, COLS_DEC)
    wcsv(os.path.join(out, 'decomp_docs.csv'), docs, COLS_DOC)
    wcsv(os.path.join(out, 'port_fn.csv'), fns, COLS_PORT)
    wcsv(os.path.join(out, 'ramas_level2p.csv'), ramas, ['archivo', 'linea', 'directiva', 'funcion', 'id_funcion', 'modulo_dueno'])
    for m in list(MODULOS) + ['NA']:
        wcsv(os.path.join(out, 'modulos', m + '_funciones.csv'), [r for r in inv if r['modulo'] == m], COLS_DEC)
        wcsv(os.path.join(out, 'modulos', m + '_docs.csv'), [d for d in docs if d['modulo'] == m], COLS_DOC)
        wcsv(os.path.join(out, 'modulos', m + '_port.csv'), [f for f in fns if f['modulo'] == m], COLS_PORT)
    os.makedirs(os.path.join(out, 'prompts'), exist_ok=True)
    os.makedirs(os.path.join(out, 'informes'), exist_ok=True)
    for m, nom in MODULOS.items():
        with open(os.path.join(out, 'prompts', m + '.md'), 'w', encoding='utf-8') as fh:
            fh.write(prompt(out, m, nom, inv, docs, fns))


def prompt(out, m, nom, inv, docs, fns):
    rs = [r for r in inv if r['modulo'] == m]; ds = [d for d in docs if d['modulo'] == m]; ps = [f for f in fns if f['modulo'] == m]
    por = collections.OrderedDict()
    for r in rs:
        por.setdefault(r['archivo'], []).append(r)
    lista = NL.join('  - %s (%d fn, %d líneas): %s' % (p, len(v), sum(x['lineas'] for x in v), ', '.join(x['funcion'] for x in v)) for p, v in por.items())
    dl = NL.join('  - %s § %s (línea %d)' % (d['doc'], d['seccion'], d['linea']) for d in ds) or '  (ninguna)'
    tr = NL.join('  - ' + t for t in TRANSVERSALES.get(m, [])) or '  (ninguno)'
    si = NL.join('  - ' + t for t in SINTOMAS.get(m, [])) or '  (ninguno)'
    base = dict(codigo=m, nombre=nom, total=len(MODULOS), out=out, informe=os.path.join(out, 'informes', m + '.md'),
                csv_fn=os.path.join(out, 'modulos', m + '_funciones.csv'), csv_docs=os.path.join(out, 'modulos', m + '_docs.csv'),
                csv_port=os.path.join(out, 'modulos', m + '_port.csv'), n_fn=len(rs), lineas=sum(r['lineas'] for r in rs),
                n_port=len(ps), lineas_port=sum(f['lineas'] for f in ps), lista=lista, docs=dl, transversales=tr, sintomas=si,
                n_docs=len(ds), notas=('Notas: ' + NOTAS[m] + NL) if m in NOTAS else '')
    t = PROMPT_INVERSO if m in GRUPOS_INVERSO else PROMPT_MODULO
    return t.format(**base).replace('@OUT@', out)


PROMPT_COMUN = '''Contexto: openpatterson_rust (C:/Users/Pablo/Documents/Proyectos/openpatterson_rust, esta carpeta) es un port en Rust de
Medal of Honor de PS1. Su decomp está en local en C:/Users/Pablo/Documents/Proyectos/moh99_decomp (src/level, src/level2p,
src/shell, src/main, include, docs/motor): léelo en local, nunca en la web. Esta sesión es uno de {total} módulos de una
auditoría que corre en paralelo; cada función del decomp y cada sección de docs/motor tiene un solo dueño.

Reglas de la sesión: SOLO LECTURA. No edites el repositorio, no hagas commits ni ramas y no arregles nada: otras sesiones
trabajan en esta carpeta. Si compilas o ejecutas algo, usa CARGO_TARGET_DIR en tu carpeta temporal. Imagen del disco para
pruebas: OPENPATTERSON_DISC=C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue.
docs/divergencias.md lista lo distinto a propósito: no lo cuentes como fallo, pero comprueba que el port hace lo que dice;
lo de su sección «Provisional» sí se audita como diferencia. Lo ya arreglado: git log y
C:/Users/Pablo/.claude/plans/1-primero-auditar-comparar-whimsical-wand-of-0ffd36ca-58ee-4904-8a20-4e8b3ca2a656.md.
Inventario completo y mapa de la auditoría: {out} (decomp_funciones.csv, decomp_docs.csv, port_fn.csv).
'''

PROMPT_MODULO = '''# Auditoría {codigo}: {nombre}

''' + PROMPT_COMUN + '''
## Tu alcance

Funciones del decomp: {n_fn} funciones, {lineas} líneas. Lista exacta, con el estado mecánico y las pistas del port:
{csv_fn}
(columnas: id, archivo, línea, fin, líneas, función, tipo, config L/2P, estado, motivo, provisional, equivalente_port,
candidatos_port). Por archivo:
{lista}

Secciones de docs/motor ({n_docs}), lista en {csv_docs}:
{docs}

Comportamientos transversales a tu cargo:
{transversales}

Síntomas vistos jugando a tu cargo:
{sintomas}

{notas}
## Método obligatorio

1. Inventario: una fila por función del CSV, en su orden. El estado del CSV es mecánico (citas en comentarios de Rust y
   archivos candidatos): confírmalo. Sin cita, busca por tema (grep de constantes, banderas, mensajes, órdenes) antes de
   decir «sin equivalente».
2. Lee entera la función del decomp y entera su equivalente en Rust. Compara constantes, orden de las operaciones, ramas,
   casos límite, unidades (16.16, 4.12, pasos frente a fotogramas) y efectos sobre otros objetos. Sigue las llamadas fuera
   de tu módulo lo que haga falta para entender, pero audita solo lo tuyo.
3. Secciones de docs: comprueba que el port cumple lo que describen.
4. Transversales: cómo lo hace el original y cómo el port, con archivo:línea en los dos lados.
5. Síntomas: da la causa raíz de cada uno con archivo:línea en el decomp y en el port, aunque esté fuera de tu módulo. Si
   no la puedes confirmar, di qué falta y cómo comprobarlo (prueba, traza, grabación con tools/replay).

## Entrega

Escribe el informe entero en tu respuesta final y guárdalo también en {informe} (fuera del repositorio).

A. Tabla de inventario: id | función | equivalente (archivo:línea, fn) o «sin equivalente» | estado: igual, difiere,
   falta, no aplica o divergencia declarada | nº de diferencias. Al final, el recuento comprobado: filas = {n_fn} y
   cuántas de cada estado. Si no cuadra, di qué falta.
B. Diferencias: n.º | función | qué hace el original (archivo:línea) | qué hace el port (archivo:línea) | cómo se nota
   jugando | tamaño S/M/L | capa: «sim» si cambia la simulación (crates/sim: cambian las trazas de grabaciones/),
   «dibujo» (render/app) o «app/shell» | ✔ si lo comprobaste leyendo los dos lados.
C. Síntomas: causa raíz, archivo:línea en los dos lados y arreglo propuesto.
D. Arreglos de más a menos visible: n.º de la diferencia, resumen, tamaño, capa y ✔ si está comprobado en los dos lados.
E. Lo que no pudiste cubrir y por qué.

No arregles nada.
'''

PROMPT_INVERSO = '''# Auditoría {codigo}: {nombre}

''' + PROMPT_COMUN + '''
## Tu alcance

El sentido inverso: funciones del port que no citan ninguna función del decomp en sus comentarios (ni en su documentación
ni en su cuerpo) y no son pruebas. {n_port} funciones, {lineas_port} líneas. Lista exacta: {csv_port}
(columnas: id, crate, archivo, línea, fin, líneas, fn, prueba, módulo, citas).

## Método obligatorio

1. Inventario: una fila por función del CSV, en su orden, con una clase:
   a) auxiliar de algo que sí está en el original (di de qué función del decomp, archivo:línea);
   b) infraestructura sin equivalente posible (plataforma, red, disco, formatos, herramientas, serialización);
   c) divergencia declarada en docs/divergencias.md (cita el punto);
   d) comportamiento que el original no tiene o hace distinto y que no está declarado.
   Al final, el recuento comprobado: filas = {n_port} y cuántas de cada clase.
2. Para cada fila de la clase a o d, lee la función del port entera y lo que corresponda en el decomp (busca por tema:
   constantes, banderas, nombres de los comentarios del archivo) y compara.

## Entrega

Escribe el informe entero en tu respuesta final y guárdalo también en {informe} (fuera del repositorio).

A. Tabla de inventario con el recuento final.
B. Diferencias (sobre todo de la clase d): n.º | fn del port (archivo:línea) | qué hace | qué haría el original
   (archivo:línea) o «nada» | cómo se nota | tamaño S/M/L | capa: sim, dibujo o app/shell | ✔ si comprobado en los dos lados.
C. Arreglos de más a menos visible, con ✔ en lo comprobado leyendo los dos lados. Propón también divergencias que habría
   que declarar en docs/divergencias.md.
D. Lo que no pudiste cubrir y por qué.

No arregles nada.
'''

if __name__ == '__main__':
    main()
