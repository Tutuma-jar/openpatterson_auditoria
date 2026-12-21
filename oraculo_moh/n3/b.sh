# Construye los tres programas del nativo (salida en n3/build.out).
cd /c/Proyectos/OpenPatterson/openpatterson_rust/tools/nativo
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
timeout 590 cargo build --release > /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/n3/build.out 2>&1; rc=$?
echo build rc=$rc
grep -E "^(error|warning)" -A8 /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/n3/build.out | grep -v 'note: "C' | head -40
