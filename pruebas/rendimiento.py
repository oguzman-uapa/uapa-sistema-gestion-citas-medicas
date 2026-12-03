import sys, time, io, contextlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "notificaciones"))
from notificaciones import CanalCorreo, CanalSMS, CanalWhatsApp, Notificacion

PACIENTE = {"nombre": "Ana", "correo": "ana@mail.com", "telefono": "809-555-0101"}
MENSAJE = "Recuerda tu cita mañana a las 10:00 AM"


def medir(canal, n):
    buf = io.StringIO()
    inicio = time.perf_counter()
    with contextlib.redirect_stdout(buf):
        for _ in range(n):
            Notificacion(PACIENTE, MENSAJE, canal).enviar()
    return time.perf_counter() - inicio


for n in (1, 100, 1000, 10000):
    for nombre, canal in (("Correo", CanalCorreo()), ("SMS", CanalSMS()), ("WhatsApp", CanalWhatsApp())):
        t = medir(canal, n)
        print(f"{nombre:9} {n:>6} notificaciones: {t:8.4f} s  ({t/n*1000:.4f} ms c/u)")