from excepciones import ClienteInvalidoError


class Cliente:
    """
    Clase que representa un cliente del sistema.
    """

    def __init__(self, nombre, correo, edad):

        self.__nombre = nombre
        self.__correo = correo
        self.__edad = edad

        self.validar_datos()

    def validar_datos(self):
        """
        Valida los datos del cliente.
        """

        if not self.__nombre.strip():
            raise ClienteInvalidoError("El nombre no puede estar vacío")

        if "@" not in self.__correo:
            raise ClienteInvalidoError("Correo electrónico inválido")

        if self.__edad <= 0:
            raise ClienteInvalidoError("La edad debe ser positiva")

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def get_edad(self):
        return self.__edad

    def set_nombre(self, nuevo_nombre):

        if not nuevo_nombre.strip():
            raise ClienteInvalidoError("Nombre inválido")

        self.__nombre = nuevo_nombre

    def mostrar_informacion(self):

        return (
            f"Cliente: {self.__nombre} | "
            f"Correo: {self.__correo} | "
            f"Edad: {self.__edad}"
        )