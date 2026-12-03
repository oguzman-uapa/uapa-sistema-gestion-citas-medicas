import re
from abc import ABC, abstractmethod


class CanalEnvio(ABC):
    """Estrategia con método plantilla: la validación común vive aquí."""
    CAMPO = None      # dato de contacto que exige el canal
    ETIQUETA = None   # nombre legible del dato, para el mensaje de error

    def enviar(self, paciente, mensaje):
        if not paciente.get(self.CAMPO):
            raise ValueError(f"El paciente no tiene {self.ETIQUETA} registrado")
        self._validar_contacto(paciente[self.CAMPO])
        self._validar_mensaje(mensaje)
        self._transmitir(paciente, mensaje)

    def _validar_contacto(self, valor):
        """Punto de extensión: los canales con formato propio lo sobrescriben."""

    def _validar_mensaje(self, mensaje):
        """Punto de extensión: los canales con reglas propias lo sobrescriben."""

    @abstractmethod
    def _transmitir(self, paciente, mensaje): ...


class CanalCorreo(CanalEnvio):
    CAMPO, ETIQUETA = "correo", "correo"

    def _validar_contacto(self, valor):
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", valor):
            raise ValueError("El correo no tiene un formato válido")

    def _transmitir(self, paciente, mensaje):
        print(f"[CORREO] Para {paciente['correo']}: {mensaje}")


class CanalSMS(CanalEnvio):
    CAMPO, ETIQUETA = "telefono", "teléfono"
    LIMITE = 160

    def _validar_mensaje(self, mensaje):
        if len(mensaje) > self.LIMITE:
            raise ValueError(f"El SMS excede {self.LIMITE} caracteres")

    def _transmitir(self, paciente, mensaje):
        print(f"[SMS] Para {paciente['telefono']}: {mensaje}")


class CanalWhatsApp(CanalEnvio):
    CAMPO, ETIQUETA = "telefono", "teléfono"

    def _transmitir(self, paciente, mensaje):
        print(f"[WHATSAPP] Para {paciente['telefono']}: {mensaje}")


class CanalTelegram(CanalEnvio):
    CAMPO, ETIQUETA = "telefono", "teléfono"

    def _transmitir(self, paciente, mensaje):
        print(f"[TELEGRAM] Para {paciente['telefono']}: {mensaje}")


class Notificacion:
    """Contexto: usa un canal sin conocer su implementación."""
    def __init__(self, paciente, mensaje, canal: CanalEnvio):
        self.paciente = paciente
        self.mensaje = mensaje
        self.canal = canal

    def enviar(self):
        if not self.mensaje or not self.mensaje.strip():
            raise ValueError("El mensaje no puede estar vacío")
        self.canal.enviar(self.paciente, self.mensaje)
