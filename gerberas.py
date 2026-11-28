"""Animacion de rosas rojas que forman un ramo.

Ejecuta con: python gerberas.py
Haz clic o presiona espacio para repetir la animacion.
"""

import math
import tkinter as tk


ANCHO, ALTO = 900, 700
FONDO = "#fff8f6"
VERDE = "#426b45"
VERDE_CLARO = "#668d55"
ROJO = ["#8e1029", "#ad1734", "#c21d3d", "#d52b4b", "#e3435b"]
CENTRO = "#78132a"

# Posiciones en forma de domo, como el ramo de la imagen.
FLORES = [
    (365, 215, 30), (450, 195, 34), (535, 215, 30),
    (320, 270, 30), (405, 270, 34), (495, 270, 34), (580, 270, 30),
    (285, 330, 31), (365, 325, 34), (450, 325, 37),
    (535, 325, 34), (615, 330, 31),
    (320, 390, 30), (405, 385, 34), (495, 385, 34), (580, 390, 30),
    (365, 440, 28), (450, 435, 32), (535, 440, 28),
]


def limitar(valor, minimo=0.0, maximo=1.0):
    return max(minimo, min(maximo, valor))


def suave(valor):
    valor = limitar(valor)
    return valor * valor * (3 - 2 * valor)


class RamoAnimado:
    def __init__(self, raiz):
        self.raiz = raiz
        raiz.title("Para mi capitana hermosa")
        raiz.configure(bg=FONDO)
        raiz.resizable(False, False)
        self.canvas = tk.Canvas(raiz, width=ANCHO, height=ALTO,
                                bg=FONDO, highlightthickness=0)
        self.canvas.pack()
        self.inicio = None
        self.duracion = 17.0
        self.canvas.bind("<space>", self.reiniciar)
        self.canvas.bind("<Button-1>", self.reiniciar)
        self.animar()

    def reiniciar(self, _evento=None):
        self.inicio = None

    def animar(self):
        ahora = self.raiz.tk.call("clock", "milliseconds") / 1000
        if self.inicio is None:
            self.inicio = ahora
        tiempo = (ahora - self.inicio) % self.duracion
        self.dibujar(tiempo)
        self.raiz.after(33, self.animar)

    def dibujar(self, tiempo):
        c = self.canvas
        c.delete("all")

        # Fondo suave con algunos destellos discretos.
        c.create_oval(175, 105, 725, 660, fill="#fff0ee", outline="")
        for x, y, r in [(205, 190, 3), (700, 205, 4), (210, 460, 3),
                        (690, 465, 3), (735, 350, 2), (168, 340, 2)]:
            c.create_oval(x-r, y-r, x+r, y+r, fill="#e8b7b6", outline="")

        c.create_text(450, 53, text="Para mi capitana hermosa",
                      fill="#8d3e53", font=("Georgia", 27, "italic"))
        base_x, base_y = 450, 584

        # Primero crecen los tallos y aparecen las hojas.
        for indice, (x, y, radio) in enumerate(FLORES):
            retraso = indice * 0.13
            crecimiento = suave((tiempo - retraso) / 4.8)
            punta_x = base_x + (x - base_x) * crecimiento
            punta_y = base_y + (y + radio * .5 - base_y) * crecimiento
            c.create_line(base_x, base_y, punta_x, punta_y,
                          fill=VERDE, width=3, smooth=True, capstyle=tk.ROUND)
            hoja = suave((tiempo - 1.1 - retraso) / 3.0)
            if hoja > .01:
                hx = base_x + (punta_x - base_x) * .48
                hy = base_y + (punta_y - base_y) * .48
                self.dibujar_hoja(hx, hy, -1 if indice % 2 == 0 else 1, hoja)

        # Las rosas aparecen de una en una y sus capas se despliegan.
        for indice, (x, y, radio) in enumerate(FLORES):
            apertura = suave((tiempo - 2.0 - indice * .24) / 2.6)
            if apertura > .01:
                self.dibujar_rosa(x, y, radio, apertura, indice)

        envolver = suave((tiempo - 10.6) / 1.4)
        if envolver > .01:
            self.dibujar_papel(envolver)
        mono = suave((tiempo - 11.5) / 1.2)
        if mono > .01:
            self.dibujar_mono(mono)

        if tiempo > 12.2:
            c.create_text(450, 653, text="Te quiero mucho, mi capitana",
                          fill="#a45268", font=("Georgia", 18, "italic"))
        c.create_text(450, 686,
                      text="Haz clic o presiona espacio para volver a ver la animacion",
                      fill="#b49a9c", font=("Arial", 9))

    def dibujar_hoja(self, x, y, lado, avance):
        largo = 42 * avance
        x2, y2 = x + lado * largo, y - 11 * avance
        self.canvas.create_polygon(
            x, y, x + lado*largo*.46, y - 19*avance, x2, y2,
            x + lado*largo*.55, y + 5*avance,
            fill=VERDE_CLARO, outline=VERDE, smooth=True,
        )
        self.canvas.create_line(x, y, x2, y2, fill="#b8c98c", width=1)

    def dibujar_rosa(self, x, y, radio, apertura, indice):
        c = self.canvas
        # Capas de petalos redondeados, alternando tonos para dar volumen.
        capas = [(12, 1.00, .48), (9, .70, .36), (6, .43, .27)]
        for capa, (cantidad, escala, ancho_rel) in enumerate(capas):
            distancia = radio * escala * apertura
            ancho = radio * ancho_rel * apertura
            for petalo in range(cantidad):
                angulo = math.tau * petalo / cantidad + indice * .19 + capa * .18
                ux, uy = math.cos(angulo), math.sin(angulo)
                px, py = -uy, ux
                centro_x = x + ux * distancia
                centro_y = y + uy * distancia
                mitad_largo = radio * (.42 if capa == 0 else .34) * apertura
                mitad_ancho = ancho * .60
                puntos = [
                    centro_x - ux*mitad_largo - px*mitad_ancho,
                    centro_y - uy*mitad_largo - py*mitad_ancho,
                    centro_x + px*mitad_ancho,
                    centro_y + py*mitad_ancho,
                    centro_x + ux*mitad_largo - px*mitad_ancho,
                    centro_y + uy*mitad_largo - py*mitad_ancho,
                    centro_x + ux*mitad_largo + px*mitad_ancho,
                    centro_y + uy*mitad_largo + py*mitad_ancho,
                    centro_x - px*mitad_ancho,
                    centro_y - py*mitad_ancho,
                ]
                color = ROJO[(petalo + capa + indice) % len(ROJO)]
                c.create_polygon(puntos, fill=color, outline="#8e1730",
                                 width=1, smooth=True)

        centro = radio * .22 * apertura
        c.create_oval(x-centro, y-centro, x+centro, y+centro,
                      fill=CENTRO, outline="#650d22", width=1)
        if apertura > .5:
            c.create_arc(x-centro*.72, y-centro*.72, x+centro*.72,
                         y+centro*.72, start=35, extent=280, style=tk.ARC,
                         outline="#ec7580", width=2)

    def dibujar_papel(self, avance):
        c = self.canvas
        arriba = 430 + (1-avance)*55
        c.create_polygon(310, arriba, 590, arriba, 515, 604, 385, 604,
                         fill="#efd3c4", outline="#d9b5a5", width=2)
        c.create_polygon(310, arriba, 450, arriba+37, 385, 604,
                         fill="#f8e7dc", outline="")
        c.create_polygon(590, arriba, 450, arriba+37, 515, 604,
                         fill="#e8c8b9", outline="")
        c.create_line(450, arriba+37, 450, 588, fill="#d9b5a5", width=2)

    def dibujar_mono(self, avance):
        c = self.canvas
        y, r = 552, 22 * avance
        c.create_oval(450-r*1.7, y-r*.7, 450, y+r*.7,
                      fill="#d7798d", outline="#a84c63", width=2)
        c.create_oval(450, y-r*.7, 450+r*1.7, y+r*.7,
                      fill="#e695a3", outline="#a84c63", width=2)
        c.create_oval(450-r*.35, y-r*.38, 450+r*.35, y+r*.38,
                      fill="#bf526c", outline="#984057")
        c.create_polygon(446, y+8, 430, y+36*avance, 449, y+29*avance,
                         fill="#d7798d", outline="#a84c63")
        c.create_polygon(454, y+8, 470, y+36*avance, 451, y+29*avance,
                         fill="#e695a3", outline="#a84c63")


if __name__ == "__main__":
    ventana = tk.Tk()
    RamoAnimado(ventana)
    ventana.mainloop()
