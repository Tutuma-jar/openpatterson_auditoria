#!/bin/bash
# grab_piloto.sh ENTRADA ESC NOMBRE DESTINO: la grabación del port de una corrida de piloto en el escenario ESC del
# nativo (el nivel 12_<ESC+1>), con la plantilla dig_12_<ESC+1> y la semilla 1 del piloto; deja DESTINO/NOMBRE.opgrab.
T9B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b
mkdir -p $4
SEMILLA=1 $T9B/target_herr/release/herr_t9b.exe $T9B/../vectores_t9/dig_12_$(($2+1))/dig_12_$(($2+1)).opgrab $1 $4/$3.opgrab
