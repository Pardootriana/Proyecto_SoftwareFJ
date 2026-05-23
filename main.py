from cliente import Cliente

from servicio import (
    ReservaSala,
    AlquilerEquipo,
    AsesoriaEspecializada
)

from reserva import Reserva

from excepciones import (
    ClienteInvalidoError,
    ServicioNoDisponibleError,
    ReservaError
)

from logger import registrar_log



# LISTAS DEL SISTEMA

clientes = []
servicios = []
reservas = []


print("=" * 60)
print("SISTEMA SOFTWARE FJ")
print("=" * 60)




# Cliente válido
try:

    cliente1 = Cliente(
        "Carlos Perez",
        "carlos@gmail.com",
        30
    )

    clientes.append(cliente1)

    print(cliente1.mostrar_informacion())

    registrar_log(
        "INFO: Cliente válido registrado"
    )

except ClienteInvalidoError as error:

    print(error)

    registrar_log(
        f"ERROR CLIENTE: {error}"
    )




# Cliente inválido

try:

    cliente2 = Cliente(
        "",
        "correo_invalido",
        -5
    )

    clientes.append(cliente2)

except ClienteInvalidoError as error:

    print(f"Error detectado: {error}")

    registrar_log(
        f"ERROR CLIENTE: {error}"
    )



# Servicio válido



try:

    sala = ReservaSala(
        "Sala Ejecutiva",
        50000
    )

    servicios.append(sala)

    print(sala.descripcion())

    registrar_log(
        "INFO: Servicio Sala creado correctamente"
    )

except ServicioNoDisponibleError as error:

    print(error)

    registrar_log(
        f"ERROR SERVICIO: {error}"
    )


#
# Servicio inválido
try:

    equipo = AlquilerEquipo(
        "Portátil Gamer",
        -1000
    )

    servicios.append(equipo)

except ServicioNoDisponibleError as error:

    print(f"Error detectado: {error}")

    registrar_log(
        f"ERROR SERVICIO: {error}"
    )



# Segundo servicio válido

try:

    asesoria = AsesoriaEspecializada(
        "Asesoría Python",
        120000
    )

    servicios.append(asesoria)

    print(asesoria.descripcion())

    registrar_log(
        "INFO: Servicio asesoría creado"
    )

except ServicioNoDisponibleError as error:

    print(error)

    registrar_log(
        f"ERROR SERVICIO: {error}"
    )

# Reserva válida


try:

    reserva1 = Reserva(
        cliente1,
        sala,
        3
    )

    reservas.append(reserva1)

    costo = reserva1.procesar()

    print(reserva1.mostrar_reserva())

    print(f"Costo total: {costo}")

    registrar_log(
        "INFO: Reserva realizada correctamente"
    )

except ReservaError as error:

    print(error)

    registrar_log(
        f"ERROR RESERVA: {error}"
    )



# Reserva inválida por cantidad negativa
try:

    reserva2 = Reserva(
        cliente1,
        asesoria,
        -2
    )

    reservas.append(reserva2)

except ReservaError as error:

    print(f"Error detectado: {error}")

    registrar_log(
        f"ERROR RESERVA: {error}"
    )




# Error por parámetro inválido

try:

    costo = sala.calcular_costo(0)

    print(costo)

except ServicioNoDisponibleError as error:

    print(f"Error detectado: {error}")

    registrar_log(
        f"ERROR CÁLCULO: {error}"
    )




# Cancelación de reserva


try:

    reserva1.cancelar()

    print("Reserva cancelada correctamente")

    print(reserva1.mostrar_reserva())

    registrar_log(
        "INFO: Reserva cancelada"
    )

except Exception as error:

    print(error)

    registrar_log(
        f"ERROR CANCELACIÓN: {error}"
    )



# Encadenamiento de excepciones

try:

    try:

        numero = int("abc")

    except ValueError as error_original:

        raise ReservaError(
            "Error de conversión numérica"
        ) from error_original

except ReservaError as error:

    print(f"Error encadenado: {error}")

    registrar_log(
        f"ERROR ENCADENADO: {error}"
    )



# RESUMEN FINAL

print("\n")

print("=" * 60)
print("RESUMEN DEL SISTEMA")
print("=" * 60)

print(f"Clientes registrados: {len(clientes)}")
print(f"Servicios registrados: {len(servicios)}")
print(f"Reservas registradas: {len(reservas)}")

print("\nSistema ejecutado correctamente")