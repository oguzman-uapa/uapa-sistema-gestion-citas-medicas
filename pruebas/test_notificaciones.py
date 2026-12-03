import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "notificaciones"))

from notificaciones import CanalCorreo, CanalSMS, CanalWhatsApp, Notificacion

PACIENTE = {"nombre": "Ana", "correo": "ana@mail.com", "telefono": "809-555-0101"}
MENSAJE = "Recuerda tu cita mañana a las 10:00 AM"


# Caso de uso 1: Registrar Paciente - Prueba unitaria - CA-1
def test_cp01_envio_por_correo_con_datos_del_paciente_registrado(capsys):
    Notificacion(PACIENTE, MENSAJE, CanalCorreo()).enviar()
    assert capsys.readouterr().out.strip() == f"[CORREO] Para ana@mail.com: {MENSAJE}"


# Caso de uso 2: Agendar Cita - Prueba de integración - CA-1
def test_cp02_agendar_cita_dispara_notificacion_por_el_canal_elegido(capsys):
    cita = {"paciente": PACIENTE, "fecha": "2026-11-25", "hora": "10:00"}
    texto = f"Cita confirmada el {cita['fecha']} a las {cita['hora']}"
    Notificacion(cita["paciente"], texto, CanalWhatsApp()).enviar()
    salida = capsys.readouterr().out
    assert "[WHATSAPP]" in salida and "809-555-0101" in salida and "2026-11-25" in salida


# Caso de uso 3: Visualizar Agenda Diaria - Prueba de integración - CA-1
def test_cp03_agenda_del_dia_genera_un_recordatorio_por_paciente_en_orden(capsys):
    agenda = [
        ({"nombre": "Ana", "correo": "ana@mail.com", "telefono": "1"}, "Cita 09:00"),
        ({"nombre": "Luis", "correo": "luis@mail.com", "telefono": "2"}, "Cita 10:00"),
        ({"nombre": "Marta", "correo": "marta@mail.com", "telefono": "3"}, "Cita 11:00"),
    ]
    for paciente, texto in agenda:
        Notificacion(paciente, texto, CanalCorreo()).enviar()
    lineas = capsys.readouterr().out.strip().splitlines()
    assert len(lineas) == 3
    assert "ana@mail.com" in lineas[0] and "luis@mail.com" in lineas[1] and "marta@mail.com" in lineas[2]


# Caso de uso 4: Cancelar/Reprogramar Cita - Prueba unitaria (valor límite) - CA-4
@pytest.mark.parametrize("longitud, debe_enviar", [(160, True), (161, False)])
def test_cp04_sms_respeta_el_limite_de_160_caracteres(capsys, longitud, debe_enviar):
    texto = "x" * longitud
    if debe_enviar:
        Notificacion(PACIENTE, texto, CanalSMS()).enviar()
        assert "[SMS]" in capsys.readouterr().out
    else:
        with pytest.raises(ValueError):
            Notificacion(PACIENTE, texto, CanalSMS()).enviar()


# Caso de uso 5: Recibir Notificación de Recordatorio - Prueba unitaria (datos inválidos) - CA-2 y CA-3
@pytest.mark.parametrize("paciente, mensaje", [
    ({"nombre": "Sin correo", "telefono": "809-555-0101"}, MENSAJE),
    (PACIENTE, ""),
])
def test_cp05_rechaza_datos_invalidos_con_error_controlado(paciente, mensaje):
    with pytest.raises(ValueError):
        Notificacion(paciente, mensaje, CanalCorreo()).enviar()

# CP-06 - Prueba adicional tras el análisis de cobertura - CA-2
@pytest.mark.parametrize("canal", [CanalSMS(), CanalWhatsApp()])
def test_cp06_rechaza_paciente_sin_telefono_en_canales_telefonicos(canal):
    paciente = {"nombre": "Sin teléfono", "correo": "x@mail.com"}
    with pytest.raises(ValueError):
        Notificacion(paciente, MENSAJE, canal).enviar()


# Caso de uso 7 - Cambio de CI: nuevo canal Telegram - Prueba unitaria - CA-1 y CA-2
def test_cp07_canal_telegram_envia_con_telefono_y_rechaza_sin_telefono(capsys):
    from notificaciones import CanalTelegram
    Notificacion(PACIENTE, MENSAJE, CanalTelegram()).enviar()
    assert capsys.readouterr().out.strip() == f"[TELEGRAM] Para 809-555-0101: {MENSAJE}"
    with pytest.raises(ValueError):
        Notificacion({"nombre": "Sin teléfono"}, MENSAJE, CanalTelegram()).enviar()



# CP-08 - Rama feature/validar-formato-correo - Prueba unitaria (datos inválidos) - CA-2
@pytest.mark.parametrize("correo", ["ana", "ana@", "@mail.com", "ana@mail", "ana @mail.com"])
def test_cp08_rechaza_correo_con_formato_invalido(correo):
    paciente = {"nombre": "Ana", "correo": correo}
    with pytest.raises(ValueError):
        Notificacion(paciente, MENSAJE, CanalCorreo()).enviar()
