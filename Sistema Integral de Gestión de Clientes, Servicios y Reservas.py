from abc import ABC, abstractmethod
from datetime import datetime

# ==========================================
# ARCHIVO LOG
# ==========================================

def registrar_log(mensaje):
    with open("logs.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{datetime.now()} - {mensaje}\n")


# ==========================================
# EXCEPCIONES PERSONALIZADAS
# ==========================================

class ClienteError(Exception):
    pass


class ServicioError(Exception):
    pass


class ReservaError(Exception):
    pass


# ==========================================
# CLASE ABSTRACTA PERSONA
# ==========================================

class Persona(ABC):

    @abstractmethod
    def mostrar_datos(self):
        pass


# ==========================================
# CLASE CLIENTE
# ==========================================

class Cliente(Persona):

    def __init__(self, nombre, documento, correo):

        if not nombre.strip():
            raise ClienteError("El nombre no puede estar vacío")

        if len(documento) < 5:
            raise ClienteError("Documento inválido")

        if "@" not in correo:
            raise ClienteError("Correo inválido")

        self.__nombre = nombre
        self.__documento = documento
        self.__correo = correo

    def mostrar_datos(self):
        return f"Cliente: {self.__nombre} - Documento: {self.__documento}"

    @property
    def nombre(self):
        return self.__nombre


# ==========================================
# CLASE ABSTRACTA SERVICIO
# ==========================================

class Servicio(ABC):

    def __init__(self, nombre, tarifa):

        if tarifa <= 0:
            raise ServicioError("La tarifa debe ser mayor que cero")

        self.nombre = nombre
        self.tarifa = tarifa

    @abstractmethod
    def calcular_costo(self, horas):
        pass

    @abstractmethod
    def descripcion(self):
        pass


# ==========================================
# SERVICIO SALAS
# ==========================================

class ReservaSala(Servicio):

    def calcular_costo(self, horas, descuento=0):

        if horas <= 0:
            raise ServicioError("Las horas deben ser mayores que cero")

        total = self.tarifa * horas
        total -= total * descuento

        return total

    def descripcion(self):
        return f"Servicio de reserva de sala - Tarifa: {self.tarifa}"


# ==========================================
# SERVICIO EQUIPOS
# ==========================================

class AlquilerEquipo(Servicio):

    def calcular_costo(self, horas, impuesto=0.19):

        if horas <= 0:
            raise ServicioError("Horas inválidas")

        total = self.tarifa * horas
        total += total * impuesto

        return total

    def descripcion(self):
        return f"Servicio de alquiler de equipos - Tarifa: {self.tarifa}"


# ==========================================
# SERVICIO ASESORIAS
# ==========================================

class AsesoriaEspecializada(Servicio):

    def calcular_costo(self, horas, adicional=50000):

        if horas <= 0:
            raise ServicioError("Duración inválida")

        return (self.tarifa * horas) + adicional

    def descripcion(self):
        return f"Asesoría especializada - Tarifa: {self.tarifa}"


# ==========================================
# CLASE RESERVA
# ==========================================

class Reserva:

    def __init__(self, cliente, servicio, horas):

        if horas <= 0:
            raise ReservaError("La duración debe ser positiva")

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.estado = "Pendiente"

    def confirmar(self):

        try:
            costo = self.servicio.calcular_costo(self.horas)
            self.estado = "Confirmada"

            mensaje = (
                f"Reserva confirmada para {self.cliente.nombre} "
                f"Servicio: {self.servicio.nombre} "
                f"Costo: ${costo}"
            )

            print(mensaje)
            registrar_log(mensaje)

        except Exception as e:
            registrar_log(f"Error al confirmar reserva: {e}")
            raise ReservaError("No fue posible confirmar la reserva") from e

    def cancelar(self):
        self.estado = "Cancelada"
        registrar_log("Reserva cancelada")
        print("Reserva cancelada")


# ==========================================
# SIMULACIÓN DE OPERACIONES
# ==========================================

def simulacion():

    operaciones = []

    # OPERACIÓN 1
    try:
        cliente1 = Cliente("Ana Torres", "12345", "ana@gmail.com")
        operaciones.append(cliente1)
        print(cliente1.mostrar_datos())

    except Exception as e:
        registrar_log(e)

    # OPERACIÓN 2 INVÁLIDA
    try:
        cliente2 = Cliente("", "12", "correo")
        operaciones.append(cliente2)

    except Exception as e:
        print("Error:", e)
        registrar_log(e)

    # OPERACIÓN 3
    try:
        servicio1 = ReservaSala("Sala VIP", 80000)
        print(servicio1.descripcion())

    except Exception as e:
        registrar_log(e)

    # OPERACIÓN 4
    try:
        servicio2 = AlquilerEquipo("Computadores", 50000)
        print(servicio2.descripcion())

    except Exception as e:
        registrar_log(e)

    # OPERACIÓN 5
    try:
        servicio3 = AsesoriaEspecializada("Asesoría TI", 120000)
        print(servicio3.descripcion())

    except Exception as e:
        registrar_log(e)

    # OPERACIÓN 6 INVÁLIDA
    try:
        servicio4 = ReservaSala("Sala básica", -500)

    except Exception as e:
        print("Error:", e)
        registrar_log(e)

    # OPERACIÓN 7
    try:
        reserva1 = Reserva(cliente1, servicio1, 3)
        reserva1.confirmar()

    except Exception as e:
        print(e)

    # OPERACIÓN 8
    try:
        reserva2 = Reserva(cliente1, servicio2, 2)
        reserva2.confirmar()

    except Exception as e:
        print(e)

    # OPERACIÓN 9 INVÁLIDA
    try:
        reserva3 = Reserva(cliente1, servicio3, -2)
        reserva3.confirmar()

    except Exception as e:
        print("Error:", e)
        registrar_log(e)

    # OPERACIÓN 10
    try:
        reserva4 = Reserva(cliente1, servicio3, 1)
        reserva4.cancelar()

    except Exception as e:
        registrar_log(e)

    finally:
        print("Simulación finalizada correctamente")
        registrar_log("Fin de simulación")


# ==========================================
# EJECUCIÓN PRINCIPAL
# ==========================================

if __name__ == "__main__":
    simulacion()