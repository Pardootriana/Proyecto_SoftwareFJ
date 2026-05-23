from abc import ABC, abstractmethod

from excepciones import ServicioNoDisponibleError


class Servicio(ABC):
    """
    Clase abstracta para los servicios del sistema.
    """

    def __init__(self, nombre, tarifa_base):

        self.nombre = nombre
        self.tarifa_base = tarifa_base

        if tarifa_base <= 0:

            raise ServicioNoDisponibleError(
                "La tarifa base debe ser positiva"
            )

    @abstractmethod
    def calcular_costo(
        self,
        cantidad,
        descuento=0,
        impuesto=0
    ):
        pass

    @abstractmethod
    def descripcion(self):
        pass


class ReservaSala(Servicio):
    """
    Servicio de reserva de salas.
    """

    def calcular_costo(
        self,
        horas,
        descuento=0,
        impuesto=0
    ):

        if horas <= 0:

            raise ServicioNoDisponibleError(
                "Las horas deben ser mayores que cero"
            )

        subtotal = self.tarifa_base * horas

        subtotal -= subtotal * descuento
        subtotal += subtotal * impuesto

        return subtotal

    def descripcion(self):

        return (
            f"Servicio de reserva de salas: "
            f"{self.nombre}"
        )


class AlquilerEquipo(Servicio):
    """
    Servicio de alquiler de equipos.
    """

    def calcular_costo(
        self,
        dias,
        descuento=0,
        impuesto=0
    ):

        if dias <= 0:

            raise ServicioNoDisponibleError(
                "Los días deben ser mayores que cero"
            )

        subtotal = self.tarifa_base * dias

        subtotal -= subtotal * descuento
        subtotal += subtotal * impuesto

        return subtotal

    def descripcion(self):

        return (
            f"Servicio de alquiler de equipos: "
            f"{self.nombre}"
        )


class AsesoriaEspecializada(Servicio):
    """
    Servicio de asesoría especializada.
    """

    def calcular_costo(
        self,
        sesiones,
        descuento=0,
        impuesto=0
    ):

        if sesiones <= 0:

            raise ServicioNoDisponibleError(
                "Las sesiones deben ser mayores que cero"
            )

        subtotal = self.tarifa_base * sesiones

        subtotal -= subtotal * descuento
        subtotal += subtotal * impuesto

        return subtotal

    def descripcion(self):

        return (
            f"Servicio de asesoría especializada: "
            f"{self.nombre}"
        )