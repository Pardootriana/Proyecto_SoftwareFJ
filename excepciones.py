class ClienteInvalidoError(Exception):
    """Excepción para clientes inválidos"""
    pass


class ServicioNoDisponibleError(Exception):
    """Excepción para servicios no disponibles"""
    pass


class ReservaError(Exception):
    """Excepción para errores de reservas"""
    pass