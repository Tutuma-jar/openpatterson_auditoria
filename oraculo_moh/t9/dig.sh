# Corridas de LEVEL2P sin sticks (solo botones y cruceta) y con CHEAT_DROPS, desde las de cob/: el port y el nativo
# van juntos más tiempo (los ejes analógicos lineales del port son divergencia declarada).
cd /c/Proyectos/OpenPatterson/openpatterson_rust
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
D='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9/dig
V=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9/target_ver/release/ver.exe
for l in "$@"; do
  n=dig_12_$l
  $V digital /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9/cob/azar_12_$l.opgrab $O/$n.opgrab 1
  mkdir -p $O/$n
  target/release/oraculo.exe nativo "$D" $O/$n.opgrab $O/$n > $O/$n.out 2>&1 || echo "$n falló"
  target/release/oraculo.exe comparar "$D" $O/$n.opgrab $O/$n/$n.traza.txt --llamadas $O/$n/$n.llamadas.txt > $O/$n.cmp 2>&1
  echo "$n hecho"
done
