#!/bin/sh
# vectores.sh: los vectores de la lista V de T10 en cada escenario de t10/, en vectores_t10/<escenario>/vectores.
B=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp
L=$(tr '\n' ',' < $B/t10/lista_v.txt | sed 's/,$//')
for d in s11b t1 t2 t3 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11; do
  P=$(grep -c "" $B/t10/$d/volcado.txt)
  O=$B/vectores_t10/$d; mkdir -p $O/vectores
  V=""; [ -f $B/t10/$d/vuelta.txt ] && { V="--vuelta $B/t10/$d/vuelta.txt"; cp $B/t10/$d/vuelta.txt $O/; }
  cp $B/t10/$d/entrada.txt $O/
  $B/target/i686-pc-windows-msvc/release/nativo_shell.exe --entrada $B/t10/$d/entrada.txt --pasos $P $V --vectores $B/t10/lista_v.txt --vectores-dir $O/vectores --vectores-max 4000 > $O/nativo.log 2>&1 || echo "falla $d"
done
echo hecho
