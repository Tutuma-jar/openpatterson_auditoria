# Compara el port de ahora (target_t9) con las corridas dig_* del nativo ya hechas.
D='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t9/dig
B=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t9/target_t9/release/oraculo.exe
for l in "$@"; do
  n=dig_12_$l
  $B comparar "$D" $O/$n.opgrab $O/$n/$n.traza.txt --llamadas $O/$n/$n.llamadas.txt > $O/$n.cmp 2>&1
done
