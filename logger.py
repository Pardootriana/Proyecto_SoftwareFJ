from datetime import datetime


def registrar_log(mensaje):
    """
    Registra eventos y errores en el archivo logs.txt
    """

    with open("logs.txt", "a", encoding="utf-8") as archivo:
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        archivo.write(f"[{fecha}] {mensaje}\n")