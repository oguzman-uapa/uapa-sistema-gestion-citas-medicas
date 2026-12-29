import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as aplicacion  # noqa: E402


@pytest.fixture
def cliente():
    aplicacion.historial.clear()
    aplicacion.app.config["TESTING"] = True
    return aplicacion.app.test_client()


DATOS = {"nombre": "Ana", "correo": "ana@mail.com", "telefono": "809-555-0101",
         "canal": "correo", "mensaje": "Recordatorio de cita"}


# CP-09 | Prueba de integración (interfaz web) | CA-1: la página principal carga
def test_cp09_pagina_principal_carga(cliente):
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert "Enviar recordatorio de cita" in respuesta.get_data(as_text=True)


# CP-10 | Prueba de integración (flujo completo) | CA-1: envío exitoso por cada canal
@pytest.mark.parametrize("canal", ["correo", "sms", "whatsapp", "telegram"])
def test_cp10_envio_exitoso_por_cada_canal(cliente, canal):
    respuesta = cliente.post("/", data={**DATOS, "canal": canal})
    html = respuesta.get_data(as_text=True)
    assert "Notificación enviada" in html
    assert f"[{canal.upper()}]" in html


# CP-11 | Prueba de integración (datos inválidos) | CA-2: errores controlados en la interfaz
@pytest.mark.parametrize("cambios, mensaje_esperado", [
    ({"correo": "ana"}, "formato válido"),
    ({"correo": ""}, "no tiene correo"),
    ({"canal": "sms", "telefono": ""}, "no tiene teléfono"),
    ({"mensaje": "   "}, "no puede estar vacío"),
    ({"canal": "sms", "mensaje": "x" * 161}, "excede 160"),
    ({"canal": "paloma"}, "canal de envío válido"),
])
def test_cp11_rechaza_datos_invalidos_con_mensaje_claro(cliente, cambios, mensaje_esperado):
    respuesta = cliente.post("/", data={**DATOS, **cambios})
    html = respuesta.get_data(as_text=True)
    assert "No se pudo enviar" in html
    assert mensaje_esperado in html


# CP-12 | Prueba de integración | CA-3: historial registra envíos y se puede limpiar
def test_cp12_historial_registra_y_limpia(cliente):
    cliente.post("/", data=DATOS)
    cliente.post("/", data={**DATOS, "correo": "mal"})
    html = cliente.get("/").get_data(as_text=True)
    assert "Enviado" in html and "Rechazado" in html
    cliente.post("/limpiar")
    assert "Aún no hay envíos registrados" in cliente.get("/").get_data(as_text=True)
