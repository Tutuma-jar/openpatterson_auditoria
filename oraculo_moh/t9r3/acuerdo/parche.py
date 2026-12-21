# Parche temporal (solo en worktrees/T9R3_mut): partida_dos_jugadores apunta la primera diferencia de cada corrida
# y sigue con la siguiente, en vez de pararse en la primera.
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('fn partida_dos_jugadores()')
j = s.index('fn obj_approx_dist_xz', i)
f = s[i:j]
f2 = f.replace('    for g in grabaciones() {', "    'g: for g in grabaciones() {", 1)
a = 'assert_eq!(Some(valor), nativo, "{g} paso {paso} jugador {k}: {campo}");'
assert a in f2
f2 = f2.replace(a, 'if Some(valor) != nativo { eprintln!("PRIMERA {g} paso {paso} jugador {k}: {campo} port {valor:#x} nativo {nativo:x?}"); continue \'g; }')
s = s[:i] + f2 + s[j:]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
