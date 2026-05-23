from excepciones import ReservaError


class Reserva:
    """
    Clase que representa una reserva.
    """

    def __init__(self, cliente, servicio, cantidad):

        self.cliente = cliente
        self.servicio = servicio
        self.cantidad = cantidad
        self.estado = "Pendiente"

        if cantidad <= 0:
            raise ReservaError(
                "La cantidad debe ser mayor que cero"
            )

    def confirmar(self):
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar(self):

        try:
            costo = self.servicio.calcular_costo(
                self.cantidad,
                descuento=0.05,
                impuesto=0.19
            )

        except Exception as error:
            raise ReservaError(
                "Error al procesar la reserva"
            ) from error

        else:
            self.confirmar()
            return costo

        finally:
            print("Proceso de reserva finalizado")

    def mostrar_reserva(self):

        return (
            f"Cliente: {self.cliente.get_nombre()} | "
            f"Servicio: {self.servicio.nombre} | "
            f"Estado: {self.estado}"
        )