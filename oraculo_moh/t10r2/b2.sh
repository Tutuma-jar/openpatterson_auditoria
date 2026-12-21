#!/bin/bash
# T10R2: qué ondas tocan las 15 corridas de la shell (para la mutación «mitad»). Instrumenta SsVabOpenHead de forma
# temporal (eprintln de cada onda: índice, dirección y tamaño) y corre cada entrada con --registro.
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T10R2
O=$B/t10r2/ondas; mkdir -p $O
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t10r2_nat'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp'
cd $W/tools/nativo || exit 1
python - <<'PY'
p='src/shell_sdk.rs'; s=open(p,encoding='utf-8').read()
a='    c[n as usize] = (h, (dir + 15) & !15, tam);\n'
b=a+'''    {
        let mut o = (dir + 15) & !15;
        eprintln!("VAB {n} base 0x{o:05X} vs {vs} tam 0x{tam:X}");
        for i in 1..=vs.min(255) {
            let t = crate::mem::r16(tabla + 2 * i) as u32 * 8;
            eprintln!("ONDA {n} {i} 0x{o:05X} 0x{t:X}");
            o += t;
        }
    }
'''
assert a in s; open(p,'w',encoding='utf-8').write(s.replace(a,b))
PY
cargo build --release --bin nativo_shell > $O/build.log 2>&1 || { echo build mal; git checkout HEAD -- src/shell_sdk.rs; exit 1; }
git checkout HEAD -- src/shell_sdk.rs
N="$B/target_t10r2_nat/i686-pc-windows-msvc/release/nativo_shell.exe"
[ -f "$N" ] || N="$B/target_t10r2_nat/release/nativo_shell.exe"
G=$W/grabaciones/oraculo
for e in $G/shell_*.entrada; do
  x=$(basename $e .entrada)
  P=$(python -c "import sys
t=0
for l in open(sys.argv[1]):
  l=l.strip()
  if not l or l[0] in '#@': continue
  t+=int(l.split('*')[0]) if '*' in l else 1
print(t)" $e)
  V=""; [ -f $G/$x.vuelta ] && V="--vuelta $G/$x.vuelta"
  "$N" --disco "$OPENPATTERSON_DISC" --entrada $e --pasos $P $V --registro $O/$x.reg > $O/$x.out 2> $O/$x.err
  echo "$x $?" >> $O/estado.txt
done
git status --short > $O/status.txt
echo fin >> $O/estado.txt
