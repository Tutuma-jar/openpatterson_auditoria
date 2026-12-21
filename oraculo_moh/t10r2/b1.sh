#!/bin/bash
# T10R2: B1 y mutaciones de shell_sdk.rs en worktrees/T10R2 (1cf54ae). Registros en t10r2/b1/.
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T10R2
O=$B/t10r2/b1; mkdir -p $O; : > $O/estado.txt
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t10r2_nat'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp'
cd $W/tools/nativo || exit 1
F=src/shell_sdk.rs
prueba() { # nombre
  cargo test --release --test programas las_voces_de_la_shell_acaban -- --nocapture > $O/$1.log 2>&1
  echo "$1 $?" >> $O/estado.txt
}
# 1. 1cf54ae por sí solo (HEAD): fmt, clippy, todas las pruebas del nativo.
cargo fmt --check > $O/nat_fmt.log 2>&1; echo "nat_fmt $?" >> $O/estado.txt
cargo clippy --all-targets -- -D warnings > $O/nat_clippy.log 2>&1; echo "nat_clippy $?" >> $O/estado.txt
cargo test --release --no-fail-fast > $O/nat_test.log 2>&1; echo "nat_test $?" >> $O/estado.txt
prueba head
# 2. Arreglo deshecho: shell_sdk.rs y spu.rs de ee65cd5^.
git checkout ee65cd5^ -- src/shell_sdk.rs src/spu.rs
prueba sin_arreglo
git checkout HEAD -- src/shell_sdk.rs src/spu.rs
# 3. Mutaciones.
mut() { # nombre sed
  sed -i "$2" $F
  git diff --stat -- $F >> $O/$1.diff; git diff -- $F >> $O/$1.diff
  prueba $1
  git checkout HEAD -- $F
}
mut mitad 's|let tam: u32 = (1..=vs.min(255))|let tam: u32 = (1..=vs.min(255) / 2)|'
mut primera 's|let tam: u32 = (1..=vs.min(255))|let tam: u32 = (1..=vs.min(1))|'
mut dirfija 's|    CUERPOS.lock().unwrap()\[(vab \& 0xF) as usize\].1$|    0x1010 + (vab \& 0xF) * 0x8000|'
mut sin_copia 's|    crate::spu::escribe_cuerpo(dir, b, tam);|    let _ = (dir, b, tam);|'
mut tam_x4 's|r16(tabla + 2 \* i) as u32 \* 8)|r16(tabla + 2 * i) as u32 * 4)|'
mut sin_cero 's|^        .unwrap_or(0x1010);|        .unwrap_or(0x2000);|'
git status --short >> $O/status.txt
echo fin >> $O/estado.txt
