export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
date
./target/release/oraculo nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/nivel_1_3.opgrab "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t4c\q13" --vectores "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t4c\lista_q.txt" --vectores-max 6000 > /c/Users/Pablo/Documents/Proyectos/oraculo_moh/t4c/q13.log 2>&1; echo "fin $?"
date
