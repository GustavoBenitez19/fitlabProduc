"""Arma el correo que avisa que hay un build nuevo. Imprime el JSON que espera Resend."""
import json
import os
import subprocess

titulo = subprocess.run(
    ["git", "log", "-1", "--format=%s", "--", "index.html"],
    check=True, capture_output=True, encoding="utf-8",
).stdout.strip()
cambio = titulo.removeprefix("Actualizar build: ")

texto = f"""Hola, Joel:

Actualizamos fitlabProduc. Qué cambió: {cambio}.

Ejecutá esto para sincronizar tu fork, así se actualiza fitlabpy.com:

gh repo sync Dawnett67/fitlabProduc

Si el comando te da un error de permisos, usá el botón "Sync fork" en https://github.com/Dawnett67/fitlabProduc

Este es un aviso automático de Fit-Lab."""

print(json.dumps({
    "from": "Fit-Lab <no-reply@fitlabpy.com>",
    "to": [os.environ["CORREO_JOEL"]],
    "subject": "Fit-Lab: hay una actualización para sincronizar",
    "text": texto,
}))
