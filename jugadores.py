"""Módulo para administrar los jugadores y guardarlos en un archivo JSON."""
import json
from datetime import date

ARCHIVO = "jugadores.json"
# Tupla con datos fijos: categorías según el récord
CATEGORIAS = ("Principiante", "Intermedio", "Experto")


def cargar_jugadores(ruta=ARCHIVO):
    """Lee el archivo y devuelve la lista de jugadores."""
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("El archivo está dañado. Se inicia una lista vacía.")
        return []


def guardar_jugadores(lista, ruta=ARCHIVO):
    """Guarda la lista en el archivo. Devuelve True si se pudo."""
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(lista, archivo, indent=4, ensure_ascii=False)
        return True
    except OSError:
        print("No se pudo guardar el archivo.")
        return False


def obtener_categoria(puntos):
    """Devuelve la categoría que corresponde a un puntaje."""
    if puntos < 100:
        return CATEGORIAS[0]
    elif puntos < 300:
        return CATEGORIAS[1]
    return CATEGORIAS[2]


def buscar_jugador(lista, nombre):
    """Devuelve el diccionario del jugador, o None si no existe."""
    for jugador in lista:
        if jugador["nombre"].lower() == nombre.strip().lower():
            return jugador
    return None


def agregar_jugador(lista, nombre, record=0):
    """Agrega un jugador. Devuelve False si el nombre está vacío o repetido."""
    nombre = nombre.strip()
    if nombre == "" or buscar_jugador(lista, nombre) is not None:
        return False
    lista.append({"nombre": nombre, "record": record,
                  "partidas": 0, "registro": str(date.today())})
    return True


def modificar_jugador(lista, nombre, nuevo_nombre):
    """Cambia el nombre de un jugador. Devuelve True si se pudo."""
    jugador = buscar_jugador(lista, nombre)
    nuevo_nombre = nuevo_nombre.strip()
    if jugador is None or nuevo_nombre == "":
        return False
    repetido = buscar_jugador(lista, nuevo_nombre)
    if repetido is not None and repetido is not jugador:
        return False
    jugador["nombre"] = nuevo_nombre
    return True


def eliminar_jugador(lista, nombre):
    """Elimina un jugador. Devuelve True si existía."""
    jugador = buscar_jugador(lista, nombre)
    if jugador is None:
        return False
    lista.remove(jugador)
    return True


def registrar_partida(jugador, puntos):
    """Suma una partida y actualiza el récord. Devuelve True si hay récord nuevo."""
    jugador["partidas"] += 1
    if puntos > jugador["record"]:
        jugador["record"] = puntos
        return True
    return False


def formatear_jugador(jugador):
    """Devuelve los datos de un jugador en una línea de texto."""
    return (f"{jugador['nombre']:<15} Récord: {jugador['record']:<5} "
            f"Partidas: {jugador['partidas']:<4} "
            f"{obtener_categoria(jugador['record'])}")


if __name__ == "__main__":
    prueba = []
    print(agregar_jugador(prueba, "Ana"))   # True
    print(agregar_jugador(prueba, "ana"))   # False (repetido)
    print(formatear_jugador(prueba[0]))
