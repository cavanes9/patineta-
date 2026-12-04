"""Módulo del minijuego: Limón, la ranita patinadora (hecho con tkinter)."""
import random
import tkinter as tk

ANCHO, ALTO, SUELO = 800, 300, 240
X_RANA = 100
# Tupla de obstáculos fijos: (nombre, ancho, alto, color)
OBSTACULOS = (("cono", 25, 35, "orange"),
              ("caja", 35, 30, "sienna"),
              ("bote", 22, 45, "gray"))


def calcular_velocidad(puntos, base=7):
    """Devuelve la velocidad: sube 1 cada 100 puntos, con máximo de 16."""
    return min(base + puntos // 100, 16)


def mover_salto(altura, impulso, gravedad=1):
    """Calcula la nueva altura y el nuevo impulso de la ranita."""
    altura += impulso
    impulso -= gravedad
    if altura <= 0:
        return 0, 0
    return altura, impulso


def hay_choque(altura, x_obstaculo, ancho, alto):
    """Devuelve True si el obstáculo toca a la ranita."""
    se_cruzan = x_obstaculo < X_RANA + 40 and x_obstaculo + ancho > X_RANA
    return se_cruzan and altura < alto


def dibujar_rana(lienzo, altura):
    """Dibuja a Limón sobre su patineta."""
    y = SUELO - altura
    lienzo.create_oval(X_RANA, y - 45, X_RANA + 40, y - 10, fill="limegreen")
    for x in (X_RANA + 6, X_RANA + 22):
        lienzo.create_oval(x, y - 55, x + 13, y - 42, fill="white")
        lienzo.create_oval(x + 6, y - 51, x + 10, y - 47, fill="black")
    lienzo.create_rectangle(X_RANA - 8, y - 12, X_RANA + 48, y - 7, fill="purple")
    for x in (X_RANA - 2, X_RANA + 34):
        lienzo.create_oval(x, y - 8, x + 8, y, fill="black")


def jugar():
    """Abre la ventana del juego y devuelve los puntos obtenidos."""
    ventana = tk.Tk()
    ventana.title("Limón en patineta - ESPACIO para saltar")
    lienzo = tk.Canvas(ventana, width=ANCHO, height=ALTO, bg="lightblue")
    lienzo.pack()
    estado = {"altura": 0, "impulso": 0, "x": ANCHO, "puntos": 0,
              "cuadros": 0, "fin": False,
              "obstaculo": random.choice(OBSTACULOS)}

    def saltar(evento=None):
        """Inicia un salto solo si la ranita está en el suelo."""
        if estado["altura"] == 0 and not estado["fin"]:
            estado["impulso"] = 15

    def actualizar():
        """Avanza un cuadro del juego."""
        estado["altura"], estado["impulso"] = mover_salto(
            estado["altura"], estado["impulso"])
        estado["x"] -= calcular_velocidad(estado["puntos"])
        nombre, ancho, alto, color = estado["obstaculo"]
        if estado["x"] + ancho < 0:
            estado["x"] = ANCHO + random.randint(0, 250)
            estado["obstaculo"] = random.choice(OBSTACULOS)
            estado["puntos"] += 10
            nombre, ancho, alto, color = estado["obstaculo"]
        estado["cuadros"] += 1
        if estado["cuadros"] % 5 == 0:
            estado["puntos"] += 1

        lienzo.delete("all")
        lienzo.create_rectangle(0, SUELO, ANCHO, ALTO, fill="darkgray")
        dibujar_rana(lienzo, estado["altura"])
        lienzo.create_rectangle(estado["x"], SUELO - alto,
                                estado["x"] + ancho, SUELO, fill=color)
        lienzo.create_text(700, 25, text=f"Puntos: {estado['puntos']}",
                           font=("Consolas", 14))

        if hay_choque(estado["altura"], estado["x"], ancho, alto):
            estado["fin"] = True
            lienzo.create_text(ANCHO / 2, 100, font=("Consolas", 18),
                               text=f"¡Chocaste con un {nombre}! Cierra la ventana")
        else:
            ventana.after(30, actualizar)

    ventana.bind("<space>", saltar)
    ventana.bind("<Up>", saltar)
    ventana.focus_force()
    actualizar()
    ventana.mainloop()
    return estado["puntos"]


if __name__ == "__main__":
    print("Puntos:", jugar())
