from tkinter import messagebox
from matplotlib.patches import Polygon, Circle
import numpy as np

class GerenciadorApoios:
    def __init__(self):
        pass
    # -----------------------------------------
    # APLICAR OU SUBSTITUIR APOIO
    # -----------------------------------------

    def aplicar_restricao(self, id_no, genero=None, angulo = 0):

        restricoes = {
            0: [0, 0, 0],
            1: [0, 1, 0],
            2: [1, 1, 0],
            3: [1, 1, 1],
            4: [1, 0, 0]
        }

        # Apagar apoio anterior
        self.remover_artista(id_no)

        # Registrar novo apoio
        self.editor.apoios[id_no] = {
            "genero": genero,
            "restricoes": restricoes[genero].copy()
        }

        # Desenhar
        self.desenhar_apoio(id_no, genero, angulo)

        self.canvas.draw_idle()

    # -----------------------------------------
    # DESENHAR APOIO
    # -----------------------------------------

    def desenhar_apoio(self, id_no, genero, angulo):

        x, y = self.modelo.no.pos[id_no]

        #Limite de grid
        s = (self.ax.get_ylim()[1] - self.ax.get_ylim()[0]) / (self.ax.get_xlim()[1] - self.ax.get_xlim()[0])

        p_vertice = s * 2

        # Rotação do sistema local
        theta = np.radians(angulo)
        artistas = []

        def transformar(px, py):
            X = px * np.cos(theta) - py * np.sin(theta)
            Y = px * np.sin(theta) + py * np.cos(theta)

            return x + X * s, y + Y * s

        def linha(p1, p2, **kwargs):
            p1 = transformar(*p1)
            p2 = transformar(*p2)

            obj, = self.ax.plot(
            [p1[0], p2[0]],
            [p1[1], p2[1]],
            **kwargs
            )
            artistas.append(obj)
            
        if genero in (1, 2):

            vertices = [
            transformar(-p_vertice, -p_vertice),
            transformar(p_vertice, -p_vertice),
            transformar(0, 0)
            ]

            triangulo = Polygon(
                vertices,
                closed=True,
                facecolor="#FFFFFF",
                edgecolor="#01AA01",
                linewidth=1.2,
                zorder=5
            )

            self.ax.add_patch(triangulo)
            artistas.append(triangulo)

            if genero == 1:

                for px in [-1, 0, 1]:
                    cx , cy = transformar(px,-p_vertice-.1)

                    circulo = Circle(
                        (cx, cy),
                        0.15*s,
                        facecolor="white",
                        edgecolor="#006600",
                        zorder=6
                    )

                    self.ax.add_patch(circulo)
                    artistas.append(circulo)

                nivel = -0.5*s

            else:

                nivel = 0
            #Linha
            linha((-p_vertice - .3, -p_vertice + nivel), (p_vertice + .3, -p_vertice + nivel),
              color = "#006000", linewidth = 1)
            #Hachuras
            for i in np.linspace(-0.2 - p_vertice, 0.2 + p_vertice, 6):
                linha((i, -p_vertice + nivel), (i - 0.1 , -1.5 + nivel),
                  color = "#006000", linewidth = 1)

        elif genero == 3:

             # Parede vertical à esquerda
            linha((0, -p_vertice), (0, p_vertice),
              color="#006600", linewidth=1.5)

            # Hachuras
            for py in np.linspace(-p_vertice, p_vertice, 7):
                linha((0, py), (-0.4, py - 0.15),
                  color="#006600", linewidth=1.5)


        self.editor.artistas[id_no] = artistas

    # -----------------------------------------
    # REMOVER DESENHO ANTERIOR
    # -----------------------------------------

    def remover_artista(self, id_no):
        if id_no in self.editor.artistas:
            for artista in self.editor.artistas[id_no]:
                artista.remove()

            del self.editor.artistas[id_no]

    # -----------------------------------------
    # REMOVER APOIO
    # -----------------------------------------

    def remover_apoio(self, id_no = None):
        
        if not self.editor.id_no:
            messagebox.showwarning(
                "Atenção",
                "Selecione um nó no gráfico."
            )
            return

        if id_no not in self.modelo.apoio.apoios.keys():

            messagebox.showinfo(
                "Informação",
                "Este nó não possui apoio."
            )
            return
        
        self.remover_artista(id_no)
        del self.editor.apoios[id_no]

        self.canvas.draw_idle()