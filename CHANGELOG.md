# Changelog

## [1.0.0]
### Agregado
- Interfaz web con Flask y Bootstrap para enviar recordatorios por los cuatro canales.
- Historial de envíos y mensajes de error claros.
- Pruebas de integración CP-09 a CP-12.
- README con instalación, ejecución y pruebas.
### Mejorado
- Validación de correo con expresión regular compilada una sola vez.

## [0.2.0]
### Agregado
- Validación del formato del correo en `CanalCorreo` (hook `_validar_contacto` en `CanalEnvio`).
- Prueba CP-08 con 5 formatos de correo inválidos.
### Antes en la v0.1.0
- Patrón Strategy con Template Method y canales Correo, SMS, WhatsApp y Telegram.
- Integración continua con GitHub Actions y umbral de cobertura del 90%.
