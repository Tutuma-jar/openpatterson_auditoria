import subprocess, os, sys
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\t6_carga'
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t6_carga'
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t6c'
env['ORACULO_FALLOS'] = '2'
S='crates/assets/src/bsd/skel.rs'; O='crates/assets/src/bsd/objdef.rs'; L='crates/assets/src/bsd/level.rs'; E='crates/assets/src/bsd/entity.rs'
M = [
 ('anims', S, "                Some(k)\n", "                Some(k + usize::from(i == 5))\n", 'scene_def_reloc_anims'),
 ('keys', S, ".checked_add(off)", ".checked_add(off + 4 * usize::from(i == 7))", 'scene_def_reloc_anim_keys'),
 ('bones', S, "sibling: link(at + 0x10)?,", "sibling: if i == 2 { None } else { link(at + 0x10)? },", 'scene_def_reloc_bones'),
 ('bones2', S, "child: link(at + 0xC)?,", "child: link(at + 0x10)?,", 'scene_def_reloc_bones'),
 ('meshes', S, ".map(|k| skin_poly(r, p + k * 0x1C))", ".map(|k| skin_poly(r, p + (k + usize::from(i == 0)) * 0x1C))", 'scene_def_reloc_skin_meshes'),
 ('sets', S, "let range = sub_list(r, base + i * 8, 8, ngroups)?;", "let range = sub_list(r, base + i * 8, 8, ngroups)?; let range = range.start + usize::from(i == 1)..range.end;", 'scene_def_reloc_skin_vert_sets'),
 ('groups', S, "svecs(r, verts.unwrap_or(0) + vr.start * 8, vr.len())", "svecs(r, verts.unwrap_or(0) + vr.start * 8, vr.len() - usize::from(k == 3 && !vr.is_empty()))", 'scene_def_reloc_skin_vert_groups'),
 ('objdef_bones', O, "bones: section(0x9C, 0x14, t.bones)?,", "bones: section(0x9C, 0x14, t.bones)?.map(|b| b + 1),", 'obj_def_relocate'),
 ('objdef_cmds', O, "cmds: u32s(r, at.saturating_add(cmds), num_cmds)?,", "cmds: u32s(r, at.saturating_add(cmds), num_cmds.saturating_sub(usize::from(i == 2)))?,", 'obj_def_relocate'),
 ('objdef_anim', O, ".map(|off| index(off, 8, t.anims, e))", ".map(|off| index(off, 8, t.anims, e).map(|k| k ^ usize::from(i == 1)))", 'obj_def_relocate'),
 ('objdef_parts2', O, "kind: w(8)?,", "kind: w(0xC)?,", 'obj_def_relocate'),
 ('objdef_parts3', O, "radius: w(0x34)?,", "radius: w(0x38)?,", 'obj_def_relocate'),
 ('objdef_parts', O, "(0..num_parts).map(|i| part(r, p + i * 0x48)).collect()", "(0..num_parts).map(|i| part(r, p + i * 0x48 + 4)).collect()", 'obj_def_relocate'),
 ('propsets', L, "pad: r.u8_at(p + 1)?,", "pad: r.u8_at(p)?,", 'load_property_sets'),
 ('paths', L, "let key = r.u16_at(p)?;", "let key = r.u16_at(p + 2)?;", 'load_paths'),
 ('ent_base', E, "tags: list(0x48)?,", "tags: list(0x4C)?,", 'entity_reloc_base_'),
 ('ent_c2', E, "health: r.u8_at(0x5C)?,", "health: r.u8_at(0x5D)?,", 'entity_reloc_class2'),
 ('ent_c3', E, "obj_defs: list(0x74)?,", "obj_defs: list(0x74)?.into_iter().rev().collect(),", 'entity_reloc_class3'),
 ('ent_c6', E, "Some(r.i32_at(0x6C)?)", "Some(r.i32_at(0x68)?)", 'entity_reloc_class6'),
 ('init_ent', E, "                    def_offset,\n", "                    def_offset: def_offset + 4 * usize::from(i == 4),\n", 'scene_init_entities_'),
 ('inicio', 'crates/game/src/nivel.rs', "[d.rot[0], d.rot[1], d.rot[2]],", "[d.rot[0], d.rot[2], d.rot[1]],", 'find_player_start'),
 ('limites', 'crates/app/src/personajes.rs', "+ 0x1E) >> 1) as f32,", "+ 0x1F) >> 1) as f32,", 'obj_set_bounds_from_box'),
]
sel = sys.argv[1:] 
for nombre, f, old, new, test in M:
    if sel and nombre not in sel: continue
    p = os.path.join(W, f)
    s = open(p, encoding='utf-8', newline='').read()
    if '\r\n' in s:
        old = old.replace('\n', '\r\n'); new = new.replace('\n', '\r\n')
    n = s.count(old)
    if n < 1:
        print(nombre, 'NO ENCONTRADO', flush=True); continue
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new, 1))
    r = subprocess.run(['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't6_carga', test, '--', '--exact', '--nocapture'], cwd=W, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    open(p, 'w', encoding='utf-8', newline='').write(s)
    out = r.stdout + r.stderr
    lineas = [l for l in out.splitlines() if 'comparadas' in l or l.startswith('  ') and 'llamada' in l or 'error[' in l or 'panicked' in l]
    print(f'== {nombre} ({test}, {n} sitios): {"FALLA" if r.returncode else "PASA"}', flush=True)
    for l in lineas[:4]: print('   ', l[:300], flush=True)
