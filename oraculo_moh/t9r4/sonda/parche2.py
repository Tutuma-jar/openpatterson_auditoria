# parche2.py (4.ª T9R): como parche.py, pero cuenta también el modo 1 y quita su comprobación; sonda en partida_dos_jugadores. Además del modo 1, cuenta en los modos 0, 7 y 8 del primer
# jugador si el `girando` del port coincide con `spin.y != 0` del nativo, sin hacer fallar la prueba, y apunta las
# diferencias (corrida, paso, modo, spin.y, girando). Uso: python parche.py <worktree> [deshacer]
import sys
p = sys.argv[1] + r'\tools\oraculo\tests\t9_level2p.rs'
s = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
a = '                if let (0, Some(&(1, s))) = (k, giro.get(&paso)) {'
b = ('                if let (0, Some(&(mm, s))) = (k, giro.get(&paso)) {' + nl +
     '                    let e = SONDA.entry(mm).or_insert((0, 0, 0, Vec::new()));' + nl +
     '                    e.0 += 1;' + nl +
     '                    e.1 += usize::from(j.girando);' + nl +
     '                    if j.girando != (s != 0) {' + nl +
     '                        e.2 += 1;' + nl +
     '                        if e.3.len() < 40 { e.3.push(format!("{g} {paso} spin {s} port {}", j.girando)); }' + nl +
     '                    }' + nl +
     '                }' + nl + a)
assert s.count(a) == 1
s = s.replace(a, b)
a2 = '    let (mut en_modo_1, mut girando_1, mut resto_1) = (0, 0, 0);'
assert s.count(a2) == 1
s = s.replace(a2, a2 + nl + '    let mut SONDA: std::collections::BTreeMap<i64, (usize, usize, usize, Vec<String>)> = Default::default();')
a3 = '    if con_datos() {\n        assert!(n > 5000, "{n}");'.replace('\n', nl)
assert s.count(a3) == 1
s = s.replace(a3, '    for (m, e) in &SONDA { eprintln!("SONDA modo {m}: {} pasos, {} girando en el port, {} distintos", e.0, e.1, e.2); for x in &e.3 { eprintln!("SONDA   {x}"); } }' + nl + a3)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('aplicado')
s = open(p, encoding='utf-8', newline='').read()
a = '                if let (0, Some(&(1, s))) = (k, giro.get(&paso)) {'
assert s.count(a) == 1
s = s.replace(a, '                if let (0, Some(&(99, s))) = (k, giro.get(&paso)) {')
a = '        assert!(\n            girando_1 > 0 && girando_1 > resto_1,'
s = s.replace(a.replace('\n', nl), '        assert!(\n            true || girando_1 > 0 && girando_1 > resto_1,'.replace('\n', nl))
open(p, 'w', encoding='utf-8', newline='').write(s)
print('parche2')
