from abc import ABC, abstractmethod


class CanalEnvio(ABC):
    """Estrategia: define cómo se envía un mensaje."""
    @abstractmethod
    def enviar(self, paciente, mensaje): ...


class CanalCorreo(CanalEnvio):
    def enviar(self, paciente, mensaje):
        print(f"[CORREO] Para {paciente['correo']}: {mensaje}")


class CanalSMS(CanalEnvio):
    def enviar(self, paciente, mensaje):
        print(f"[SMS] Para {paciente['telefono']}: {mensaje}")


class Notificacion:
    """Contexto: usa un canal sin conocer su implementación."""
    def __init__(self, paciente, mensaje, canal: CanalEnvio):
        self.paciente = paciente
        self.mensaje = mensaje
        self.canal = canal

    def enviar(self):
        self.canal.enviar(self.paciente, self.mensaje)


# Nuevo canal agregado SIN modificar Notificacion ni los canales existentes
class CanalWhatsApp(CanalEnvio):
    def enviar(self, paciente, mensaje):
        print(f"[WHATSAPP] Para {paciente['telefono']}: {mensaje}")


if __name__ == "__main__":
    paciente = {"nombre": "Ana", "correo": "ana@mail.com", "telefono": "809-555-0101"}
    msg = "Recuerda tu cita mañana a las 10:00 AM"
    for canal in (CanalCorreo(), CanalSMS(), CanalWhatsApp()):
        Notificacion(paciente, msg, canal).enviar()
