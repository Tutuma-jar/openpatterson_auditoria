cd /c/Proyectos/OpenPatterson/openpatterson_rust
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t1'
echo "== fmt"; cargo fmt --all -- --check; echo "rc=$?"
echo "== clippy"; cargo clippy --workspace --all-targets --release -- -D warnings 2>&1 | tail -3; echo "rc=${PIPESTATUS[0]}"
echo "== clippy wasm"; cargo clippy --workspace --target wasm32-unknown-unknown --release -- -D warnings 2>&1 | tail -3; echo "rc=${PIPESTATUS[0]}"
echo "== test"; cargo test --release --workspace 2>&1 | grep -E "^test result|FAILED|panicked|failed" ; echo "rc=${PIPESTATUS[0]}"
echo "== todas"; cargo run --release -q -p replay -- todas "$OPENPATTERSON_DISC" grabaciones 2>&1 | tail -4; echo "rc=${PIPESTATUS[0]}"
echo "== oraculo"; cargo run --release -q -p replay -- oraculo "$OPENPATTERSON_DISC" 2>&1 | tail -2; echo "rc=${PIPESTATUS[0]}"
echo fin
