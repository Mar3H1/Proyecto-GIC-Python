# --- Librería estándar de Python (viene con Python) ---
import os

# --- Librerías externas / de terceros (pip install ...) ---
from tabulate import tabulate

# --- Módulos y paquetes propios del proyecto ---


def leer_string(mensaje, permitir_vacio=False):
    while True:
        texto = input(mensaje).strip()

        if permitir_vacio:
            return texto

        if texto == "":
            print("No puede estar vacío. Intenta nuevamente.")
        else:
            return texto


def leer_int(mensaje, minimo=None, maximo=None):
    while True:
        txt = input(mensaje).strip()

        try:
            numero = int(txt)
        except ValueError:
            print("Debes ingresar un número entero válido.")
            continue

        if minimo is not None and numero < minimo:
            print(f"Debe ser mayor o igual a {minimo}.")
            continue

        if maximo is not None and numero > maximo:
            print(f"Debe ser menor o igual a {maximo}.")
            continue

        return numero


def leer_float(mensaje, minimo=None, maximo=None):
    while True:
        txt = input(mensaje).strip().replace(",", ".")  # por si escriben 12,5

        try:
            numero = float(txt)
        except ValueError:
            print("Debes ingresar un número válido (ej: 1990 o 1990.5).")
            continue

        if minimo is not None and numero < minimo:
            print(f"Debe ser mayor o igual a {minimo}.")
            continue

        if maximo is not None and numero > maximo:
            print(f"Debe ser menor o igual a {maximo}.")
            continue

        return numero


def generar_id(diccionario, prefijo="S", largo=9):
    max_num = 0

    for key in diccionario.keys():
        key = str(key)
        if key.startswith(prefijo):
            parte_num = key[len(prefijo):]  # lo que viene después del prefijo
            if parte_num.isdigit():
                num = int(parte_num)
                if num > max_num:
                    max_num = num

    nuevo = max_num + 1
    return f"{prefijo}{nuevo:0{largo}d}"


def imprimir_tabla(datos: dict, headers: list[str] | None = None, formato: str = "grid"):

    if not datos:
        print("No hay datos para mostrar.")
        return

    filas = []

    # Caso 1: diccionario simple
    if not isinstance(next(iter(datos.values())), dict):
        if headers is None:
            headers = ["Clave", "Valor"]

        for clave, valor in datos.items():
            filas.append([clave, valor])

    # Caso 2: diccionario de diccionarios
    else:
        columnas = list(next(iter(datos.values())).keys())

        if headers is None:
            headers = ["Clave"] + columnas

        for clave, subdic in datos.items():
            filas.append([clave] + list(subdic.values()))

    return(tabulate(filas, headers=headers, tablefmt=formato))


def pausa():
    input("\nPresiona ENTER para continuar...")


def limpiar_consola():
    os.system('cls')