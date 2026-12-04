"""Programa principal: menú del juego Limón en patineta."""
import jugadores as jg
from juego import jugar

MENU = ("Agregar jugador", "Listar jugadores", "Buscar jugador",
        "Modificar jugador", "Eliminar jugador", "Jugar", "Salir")


def pedir_opcion(opciones=MENU):
    """Muestra el menú y repite hasta recibir una opción válida."""
    print("\n=== LIMÓN EN PATINETA ===")
    for numero, texto in enumerate(opciones, start=1):
        print(f"{numero}. {texto}")
    while True:
        entrada = input("Elige una opción: ").strip()
        if entrada.isdecimal() and 1 <= int(entrada) <= len(opciones):
            return int(entrada)
        print("Opción no válida.")


def main():
    """Controla el ciclo principal del programa."""
    lista = jg.cargar_jugadores()
    opcion = 0
    while opcion != 7:
        opcion = pedir_opcion()
        if opcion == 1:
            if jg.agregar_jugador(lista, input("Nombre: ")):
                print("Jugador agregado.")
            else:
                print("Nombre vacío o repetido.")
        elif opcion == 2:
            if not lista:
                print("No hay jugadores.")
            for j in sorted(lista, key=lambda x: x["record"], reverse=True):
                print(jg.formatear_jugador(j))
        elif opcion == 3:
            j = jg.buscar_jugador(lista, input("Nombre: "))
            print(jg.formatear_jugador(j) if j else "No encontrado.")
        elif opcion == 4:
            actual = input("Nombre actual: ")
            if jg.modificar_jugador(lista, actual, input("Nombre nuevo: ")):
                print("Jugador modificado.")
            else:
                print("No se pudo modificar.")
        elif opcion == 5:
            if jg.eliminar_jugador(lista, input("Nombre: ")):
                print("Jugador eliminado.")
            else:
                print("No encontrado.")
        elif opcion == 6:
            j = jg.buscar_jugador(lista, input("¿Quién juega? "))
            if j is None:
                print("Primero agrega al jugador.")
                continue
            puntos = jugar()
            print(f"Hiciste {puntos} puntos.")
            if jg.registrar_partida(j, puntos):
                print("¡Nuevo récord!")
        if opcion in (1, 4, 5, 6):
            jg.guardar_jugadores(lista)
    print("¡Adiós!")


if __name__ == "__main__":
    main()
