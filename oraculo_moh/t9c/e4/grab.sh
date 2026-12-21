#!/bin/bash
# grab.sh ENTRADA PLANTILLA NOMBRE DESTINO: la grabación del port de una entrada del nativo con el arranque de la
# plantilla (vectores_t9/<PLANTILLA>/<PLANTILLA>.opgrab: el nivel y los trucos) y la semilla 1; deja DESTINO/NOMBRE.opgrab.
E4=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9c/e4
mkdir -p $4
SEMILLA=1 $E4/../target_e4/release/herr_t9b.exe $E4/../../vectores_t9/$2/$2.opgrab $1 $4/$3.opgrab
