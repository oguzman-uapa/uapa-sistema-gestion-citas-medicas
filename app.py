"""Interfaz web (Flask) del módulo de notificaciones de recordatorio de citas."""
import contextlib
import io
import sys
from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

sys.path.insert(0, str(Path(__file__).resolve().parent / "src" / "notificaciones"))
from notificaciones import (  # noqa: E402
    CanalCorreo, CanalSMS, CanalTelegram, CanalWhatsApp, Notificacion,
)

app = Flask(__name__)

CANALES = {
    "correo": CanalCorreo,
    "sms": CanalSMS,
    "whatsapp": CanalWhatsApp,
    "telegram": CanalTelegram,
}
MENSAJE_BASE = "Recordatorio: tiene una cita médica mañana a las 10:00 a.m."
historial = []  # registro en memoria de los envíos realizados


def enviar_recordatorio(datos):
    """Ejecuta el caso de uso y devuelve (ok, detalle)."""
    canal_id = datos.get("canal", "")
    if canal_id not in CANALES:
        return False, "Seleccione un canal de envío válido"
    paciente = {
        "nombre": datos.get("nombre", "").strip(),
        "correo": datos.get("correo", "").strip(),
        "telefono": datos.get("telefono", "").strip(),
    }
    mensaje = datos.get("mensaje", "")
    salida = io.StringIO()
    try:
        with contextlib.redirect_stdout(salida):
            Notificacion(paciente, mensaje, CANALES[canal_id]()).enviar()
    except ValueError as error:
        return False, str(error)
    return True, salida.getvalue().strip()


@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    datos = {"mensaje": MENSAJE_BASE, "canal": "correo"}
    if request.method == "POST":
        datos = request.form.to_dict()
        ok, detalle = enviar_recordatorio(datos)
        resultado = {"ok": ok, "detalle": detalle}
        historial.insert(0, {
            "hora": datetime.now().strftime("%H:%M:%S"),
            "paciente": datos.get("nombre", "").strip() or "(sin nombre)",
            "canal": datos.get("canal", ""),
            "estado": "Enviado" if ok else "Rechazado",
            "detalle": detalle,
        })
        del historial[10:]
    return render_template("index.html", datos=datos, resultado=resultado,
                           historial=historial, canales=CANALES)


@app.post("/limpiar")
def limpiar():
    historial.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
