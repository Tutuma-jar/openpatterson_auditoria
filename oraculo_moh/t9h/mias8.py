# Las mutaciones nuevas del séptimo REHAZ (t9h): se añaden a MUT en mut.py.
# La voz de enfundar está ahora en `sonido_sacar` (mundo.rs, commit f82293d): q1-q3 con el texto nuevo.
SAC = '    let s = crate::sonido::Sonido::new(b, n, Some(h), pos, 0x1_0000);\n    Some(s.tono(0x8000, 0x3334).banderas(banderas))\n'
for i, m in enumerate(MUT):
    if m[0] == 'q1':
        MUT[i] = (m[0], m[1], MU7, SAC, SAC.replace('0x1_0000', '0x1_0001'), m[5])
    elif m[0] == 'q2':
        MUT[i] = (m[0], m[1], MU7, SAC, SAC.replace('0x3334', '0x3330'), m[5])
    elif m[0] == 'q3':
        MUT[i] = (m[0], m[1], MU7, SAC, SAC.replace('.banderas(banderas)', '.banderas(0)'), m[5])
ES = 'crates/game/src/escenario.rs'; RC = 'crates/sim/src/recogible.rs'
MIAS8 = [
 ('h1', 'T9H: la voz de enfundar con alcance 1', MU7, SAC, SAC.replace('.banderas(banderas))', '.banderas(banderas).alcance(1))'), TODO),
 ('h2', 'T9H: la voz de enfundar sin emisor', MU7, SAC, SAC.replace('Some(h)', 'None'), TODO),
 ('h3', 'T9H: la partida con la tabla de armas de LEVEL', ES,
  '            let tabla = if nivel.partida && !nivel.tablas2p.weapons.is_empty() {',
  '            let tabla = if false && nivel.partida && !nivel.tablas2p.weapons.is_empty() {', TODO),
 ('h4', 'T9H: el quejido de la partida del banco 4 para los dos', PY7,
  '                Sonido::new(4 + i as i16, n, Some(h), pos, 0x1_0000).tono(0x8000, 0x1999)',
  '                Sonido::new(4, n, Some(h), pos, 0x1_0000).tono(0x8000, 0x1999)', TODO),
 ('h5', 'T9H: el quejido de la partida con variación de tono 0x1998', PY7,
  '                Sonido::new(4 + i as i16, n, Some(h), pos, 0x1_0000).tono(0x8000, 0x1999)',
  '                Sonido::new(4 + i as i16, n, Some(h), pos, 0x1_0000).tono(0x8000, 0x1998)', TODO),
 ('h6', 'T9H: las voces del locutor se pierden en paso_sonidos', MU7,
  '        self.sonidos.splice(0..0, locutor);\n', '        drop(locutor);\n', TODO),
 ('h7', 'T9H: el disparo con variación de tono 0x1801', PY7,
  '        .tono(0x1_0000, 0x1800)\n        .banderas(banderas)\n}', '        .tono(0x1_0000, 0x1801)\n        .banderas(banderas)\n}', TODO),
 ('h8', 'T9H: las voces del cuerpo con tono 0x8001', PA7,
  '    Sonido::new(0, n, Some(h), pos, v).tono(0x8000, azar)\n', '    Sonido::new(0, n, Some(h), pos, v).tono(0x8001, azar)\n', TODO),
 ('h9', 'T9H: la recarga del recogible con tono 0x7FFE', RC,
  '                        self.sonar(esc, s.tono(0x7FFF, 0).banderas(banderas));',
  '                        self.sonar(esc, s.tono(0x7FFE, 0).banderas(banderas));', TODO),
 ('h10', 'T9H: el anuncio del recogible con variación de tono 0x1998', RC,
  '            self.sonar(esc, s.tono(tono, 0x1999));', '            self.sonar(esc, s.tono(tono, 0x1998));', TODO),
 ('h11', 'T9H: el grito de la muerte con volumen 0x2_0001', PA7,
  '            let s = Sonido::new(4 + i as i16, n, Some(h), pos, 0x2_0000).tono(0x8000, 0x1999);',
  '            let s = Sonido::new(4 + i as i16, n, Some(h), pos, 0x2_0001).tono(0x8000, 0x1999);', TODO),
 ('h12', 'T9H: el aire de la muerte con variación de tono 0x1998', PA7,
  '            let s = Sonido::new(0, snd0::AIRE, Some(h), pos, 0x2_0000).tono(0x8000, 0x1999);',
  '            let s = Sonido::new(0, snd0::AIRE, Some(h), pos, 0x2_0000).tono(0x8000, 0x1998);', TODO),
 ('h13', 'T9H: el disparo nunca puede soltar casquillo', PY7,
  '    !d.es_granada() && tipo != tipo::SALUDO && !callada\n', '    false && !d.es_granada() && tipo != tipo::SALUDO && !callada\n', TODO),
 ('h14', 'T9H: las armas silenciosas también sueltan casquillo', PY7,
  '    !d.es_granada() && tipo != tipo::SALUDO && !callada\n', '    !d.es_granada() && tipo != tipo::SALUDO && { let _ = callada; true }\n', TODO),
]
MUT += MIAS8
