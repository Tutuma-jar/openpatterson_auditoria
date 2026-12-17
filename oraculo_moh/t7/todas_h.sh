# HitIndicator_Show en las grabaciones del port con muchos golpes (piloto_9_1, combate_1_1, piloto_1_3).
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
B='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t7'
printf '%s\n' piloto_9_1 combate_1_1 piloto_1_3 | xargs -P 3 -I{} sh -c "$O"' nativo "$OPENPATTERSON_DISC" grabaciones/{}.opgrab "'"$B"'\w_{}" --vectores "'"$B"'\lista_h.txt" --vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000 --vectores-jugador 1 > "'"$B"'\logh_{}.txt" 2>&1; echo "{} $?"'
echo HECHO
