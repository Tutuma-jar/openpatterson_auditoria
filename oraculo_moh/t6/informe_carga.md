# T6, funciones de carga de M05: informe

Prueba: `tools/oraculo/tests/t6_carga.rs` (17 pruebas, una por función). Corrida:

```
OPENPATTERSON_DISC='...\Medal of Honor (USA).cue' ORACULO_VECTORES='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\vectores_t6c' \
cargo test --release -p oraculo --test t6_carga -- --nocapture
```

Resultado: 17 de 17 pasan. No encontré ninguna diferencia del port. `cargo fmt --all -- --check` y
`cargo clippy -p oraculo --all-targets -- -D warnings` pasan.

## Cómo compara

- El port no reubica nada: su parser (`assets::bsd`, el que llama `game::nivel::cargar_con`) deja índices o el contenido ya
  leído. Por eso cada prueba lee del nativo todos los punteros que deja la función, tanto de los campos `despues` como de las
  líneas `mem`, y todas las líneas `mem` tienen que quedar explicadas. Cada puntero se compara con el port así:
  - un puntero dentro de una tabla de la escena pasa a índice, `(puntero − tabla) / tamaño`, y se compara con el índice del port;
  - un puntero a datos del archivo se compara por lo que hay en el `.BSD` en `puntero − escena`, que es donde lo lee el C tras
    reubicar.
- La escena del nivel es `Bsd::parse` del `.BSD`, sin herencia, porque `LoadScene` hereda después de reubicar. Para
  `FindPlayerStart` y `Obj_SetBoundsFromBox` se usa el nivel cargado por el juego.
- En LEVEL2P, los `.BSD` de personajes y armas salen de las opciones de partida de la grabación
  (`grabaciones/oraculo/<g>.opgrab`, `arranque.partida`), igual que en `cargar_con`. A cada llamada desde
  `LoadExtraObjDefs` le toca el de los tres cuyas secciones y cuyos ids de `ObjDef` coinciden con los de la llamada.
- Los campos que la llamada ve y no cambia se comparan con los del parser. Si el parser no los lee, se comparan con los bytes
  que guarda (`raw`).

## Por función

| Función | Llamadas | Grabaciones | Resultado | Mutación del port (copia en worktree) | ¿Falla la prueba? |
|---|---|---|---|---|---|
| SceneDef_RelocAnims | 34 | 28 | igual | `parse_anims`: `first_key` + 1 en la animación 5 | sí (`anims[5].frames`) |
| SceneDef_RelocAnimKeys | 34 | 28 | igual | `parse_keys`: los cuaterniones del fotograma 7 leídos 4 bytes más allá | sí (`animKeys[7].quats`) |
| SceneDef_RelocBones | 34 | 28 | igual | `parse_bones`: `child` leído de +0x10 | sí; la primera mutación (`sibling` del hueso 2 a `None`) no la pilla, porque ningún hueso 2 de los 28 niveles tiene hermano |
| SceneDef_RelocSkinMeshes | 34 | 28 | igual | `parse_skin_meshes`: los polígonos de la malla 0 corridos uno | sí |
| SceneDef_RelocSkinVertSets | 34 | 28 | igual | `parse_skin_vert_sets`: el conjunto 1 empieza un grupo más allá | sí |
| SceneDef_RelocSkinVertGroups | 34 | 28 | igual (0 grupos sin conjunto) | `parse_skin_vert_sets`: un vértice menos en el grupo 3 | sí |
| ObjDef_Relocate | 1018 | 28 | igual | `bones` + 1; `cmds` del programa 2 con una palabra menos; entrada 1 de `anim` cambiada; `parts.radius` leído de +0x38 | sí, las cuatro; `kind` leído de +0xC no la pilla, porque en todas las piezas del disco `kind == baseKind` |
| LoadPropertySets | 28 | 28 | igual | `pad` leído de +0 | sí |
| Entity_RelocBase | 3621 | 28 | igual | `tags` leído de +0x4C | sí |
| Entity_RelocClass2 | 576 | 28 | igual | `health` leído de +0x5D | sí |
| Entity_RelocClass3 | 957 | 26 | igual | `obj_defs` al revés | sí |
| Entity_RelocClass6 | 289 | 19 | igual | `x6c` leído de +0x68 | sí |
| Scene_InitEntities | 28 | 28 | igual | `def_offset` + 4 en la entidad 4 | sí |
| LoadPaths | 26 | 26 | igual | `key` leído de +2 | sí |
| FindPlayerStart | 30 | 28 | igual | `Nivel::inicio`: los ángulos y y z cambiados | sí |
| AlignUp | 35 | 13 | igual | no se puede: ver abajo | no aplica |
| Obj_SetBoundsFromBox | 6 (1 apartada) | 2 | igual | `limites_caja`: `+ 0x1F` en lugar de `+ 0x1E` | sí (`boundRadius` 189 frente a 188) |

### Qué compara cada una

- **SceneDef_Reloc\***: de cada entrada de la tabla, el campo reubicado (`frames`, `quats`, `child` y `sibling`, `polys`,
  `groups`, `verts`). Tiene que estar en `mem`: un `−1` pasa a NULL, y si no, `antes` es el desplazamiento.
  - Anims y Bones: el índice.
  - AnimKeys: los cuaterniones del port frente a `unpack_quats` de las palabras del archivo donde apunta el nativo, con el
    `numJoints` del fotograma.
  - SkinMeshes: cada `SkinPoly` del port, escrito en los 0x1C bytes del C, frente al archivo. Los `numPolys` son los del archivo.
  - VertSets: el número de grupos y los vértices de cada uno.
  - VertGroups: los vértices de cada grupo, desde el puntero del nativo, frente al grupo del port en su conjunto.
- **ObjDef_Relocate**: de cada `ObjDef`, su número en la escena sale de `(def − sdef − 0x5A8) / 0x100`. Se comparan:
  - `anim`, con cada entrada de la tabla de animaciones por número;
  - `skinMesh`, `skinVerts` y `bones`, como índices;
  - los disparadores, palabra a palabra;
  - `verts`, `normals` y `colors`;
  - `vertFile`: ninguno en el disco;
  - `animFile` y lo de `ObjDef_RelocAnims`: `numAnims`, `firstAnim`, `anims = animFile + 8`, y de cada programa `classes`,
    `chance`, `numCmds` y sus órdenes ya reubicadas;
  - `unused24`;
  - `tris` y `trisFirst`, campo a campo de `MeshTri`, y `trisColored`;
  - `parts`: `raw` y cada campo de `ObjPart` del C;
  - los campos que no cambia: `id`, `unused20`, `unused28`, `extent`, `height`, `scale`, `soundBank`, `throwJoint` y
    `throwJoint2`, `parentId`, `altModels`, `type`.

  Cualquier campo `despues` fuera de esa lista cuenta como fallo, y también cualquier línea `mem` sin explicar.
- **LoadPropertySets**: la sección (`file − escena`) y `d[0]`. Cada conjunto del port tiene que estar donde apunta
  `g_PropertySets[i]`: el número de volúmenes es la distancia al siguiente puntero (el último, por su `invCount`), y los
  volúmenes y el relleno son los del archivo.
- **LoadPaths**: la sección, `vuelve`, `g_PathCount` y, de cada ruta, la clave, `numPoints` y los puntos (posición y relleno)
  que hay en el archivo donde apunta `points`.
- **Entity_Reloc\***: la entidad del port es la que tiene la definición en `edef − g_pEntityData`, sacado del
  `Scene_InitEntities` de la misma grabación.
  - Cabecera: todos los campos que escribe el nativo (`type`, `pad4`, `klass`, `pos`, `rot`, `scriptFlags`, `var0`, `size`,
    los bits 14–17, `var4`, `var5`, `var18`, `script`).
  - Los 7 punteros de la base y `objDefs`: las listas contadas del archivo frente a las del port, y `ptr50` como desplazamiento.
  - Los campos de la clase 2/6 o de la 3: los que lee el parser, con su valor; los otros, con `raw`.
  - Todas las líneas `mem` tienen que ser de esos campos.
- **Scene_InitEntities**: `numEntities`, `entityList`, `entityData` y `g_pEntityData` frente a la sección del port, cada
  `ent->def` frente a `def_offset`, y cada campo que reubica cada definición según su clase. Un campo distinto de 0 tiene que
  cambiar y compararse; ninguna otra línea `mem`.
- **FindPlayerStart**: la entidad que devuelve (su número en la lista y su definición) frente a `Nivel::inicio(id)`, que da su
  posición y sus ángulos.
- **AlignUp**: `vuelve` frente a `usize::next_multiple_of`.
- **Obj_SetBoundsFromBox**: `lo` y `hi` frente a `corners[0]` y `corners[7]` de la `ObjDef` del port (la de
  `obj.render.def.id`), y `boundLocal` y `boundRadius` frente a `app::limites_caja`.

## Llamadas apartadas, sin llamadas y avisos

- **Apartada, Obj_SetBoundsFromBox, 1 llamada** (1_2, paso 14), por quién llama: `BoxProp_Create`. Esa caja se monta con el
  tamaño de la entidad en la pila (`prop.c:686`) y el port no la tiene como función.
- **Ninguna función se queda sin llamadas.**
- **AlignUp no tiene equivalente en el port.** El intérprete del juego (`sim::guion`) y el decodificador
  (`assets::bsd::guion`, método privado `alinea`) usan directamente `usize::next_multiple_of(2|4)`. La prueba compara con esa
  expresión, que es de la biblioteca estándar, así que no hay código del port que mutar. Las 35 llamadas son con `align` 2 o 4,
  donde `val & (align − 1)` del C coincide con el resto.
- **Flags de los disparadores**: `ObjDef_RelocAnims` pone `triggers[i].flags` a 0 y el port guarda los del archivo. El port
  no los lee (solo usa `triggers.len()`), y en los 28 niveles los del archivo ya valen 0: hay 0 casos.
- `corners` y `throwPoint` del `ObjDef` (tablas de `SVECTOR`) no salen en los vectores del nativo, así que no se comparan. La
  función no los toca.

## Fuera de mi archivo

- `crates/app/src/lib.rs`: `limites_caja` reexportado (`pub use personajes::{Postura, limites_caja, mezcla, postura};`),
  porque `personajes` es privado. Es lo mismo que ya se hace con `postura` y `mezcla` para el oráculo.
- No toqué nada más del port, ni hice commits.

## Datos

- Vectores nuevos: `C:\Users\Pablo\Documents\Proyectos\oraculo_moh\vectores_t6c\<grabación>\` (28 grabaciones; `LEEME.md`
  dice cómo se hicieron). Son las 17 funciones con `--vectores-max 5000 --vectores-mem 100000`, y ningún archivo tiene
  líneas `mem` cortadas. Los de `vectores_t6` no valían: cortaban `mem` a 300 líneas en `ObjDef_Relocate`,
  `SceneDef_RelocAnimKeys`, `SceneDef_RelocBones` y `Scene_InitEntities`.
- Guion y registros de la extracción: `oraculo_moh\t6c\` (`todas.sh`, `lista.txt`, `log_*.txt`, `w_*`). Mutaciones:
  `oraculo_moh\t6c\mut\mutar.py` y `resultado*.txt`. El worktree y su `target` temporal ya están borrados.
