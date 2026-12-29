# Sistema de Gestión de Citas Médicas

Sistema de recordatorios de citas médicas. Envía notificaciones al paciente por correo, SMS, WhatsApp o Telegram, mediante una interfaz web.

## Funcionalidades
- Envío de recordatorios de cita por cuatro canales.
- Validaciones: dato de contacto obligatorio, formato de correo, mensaje no vacío y límite de 160 caracteres en SMS.
- Historial de los últimos envíos, con su estado.

## Arquitectura
Patrón Strategy con Template Method. `CanalEnvio` define el flujo común y cada canal (`CanalCorreo`, `CanalSMS`, `CanalWhatsApp`, `CanalTelegram`) implementa solo lo propio. La interfaz web (Flask) usa estos canales sin conocer su implementación.

## Estructura
- `src/notificaciones/notificaciones.py`: lógica de notificaciones.
- `app.py` y `templates/index.html`: interfaz web.
- `pruebas/`: pruebas unitarias y de integración.
- `.github/workflows/ci.yml`: integración continua.

## Requisitos
Python 3.9 o superior.

## Instalación y ejecución
    pip install -r requirements.txt
    python3 app.py

Abrir http://127.0.0.1:5000 en el navegador.

## Pruebas
    python3 -m pytest pruebas -q --cov=src/notificaciones --cov-branch --cov-fail-under=90

## Versión
Versión actual: v1.0.0. Ver `CHANGELOG.md`.
