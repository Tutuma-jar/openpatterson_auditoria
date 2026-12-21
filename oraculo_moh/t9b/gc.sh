#!/bin/bash
# commit con la identidad de los commits del repo, sin tocar la configuración
exec git -c user.name="Pablo Ramírez Romero" -c user.email="pabloramirezromero94@gmail.com" commit "$@"
