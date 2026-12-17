export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
ls -la target/release/oraculo.exe
./target/release/oraculo nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/arma_fija_9_4.opgrab "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t4b\af94" --vectores "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t4b\lista.txt" --vectores-max 400 > /c/Users/Pablo/Documents/Proyectos/oraculo_moh/t4b/af94.log 2>&1; echo "fin $?"
