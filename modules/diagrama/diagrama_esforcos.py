import numpy as np
import matplotlib.pyplot as plt
from utils.settings import *
from modules.calc_esforcos.calc_esforcos import *
from tkinter import messagebox

class DiagramaEsforcos:
    def __init__(self):
        super().__init__()

    def esforcos_internos(self, modelo, resultado, tipo_diagrama = None, ax = None):
        elementos = modelo.elem.elem                    #{id_elem : [posi, posf]}
        nos = modelo.no.pos                             #{id_no:[coordx, coordy]}
        cargas = modelo.carga_distribuida.carregamento  #{id_elem : [tipo, qxi, qxj, qyi, qyj]}
        esforcos = resultado.esforcos                   #{id_elem : [Nxi, Vyi, Mzi, Nxj, Vyj, Mzj]}
        L_elem = modelo.elem.Lelem                      #{id_elem : comp_elem}
        arct_elem = modelo.elem.arct                    #{id_elem : theta_elem(°)}
        fator_k = 1                                     #escala do diagrama de esforços
        artistas = []

        for id_elem, (pos_i, pos_j) in elementos.items():

            self.remover_artista_esforco(id_elem)

            xi, yi = nos[pos_i]
            xf, yf = nos[pos_j]

            L = L_elem[id_elem]
            L_x = np.linspace(0,L, num=100)
            theta = arct_elem[id_elem]

            tipo_carga = cargas[id_elem][0] if id_elem in cargas.keys() else None
            
            q1, q2 = cargas[id_elem][3:] if id_elem in cargas.keys() else (0.0 , 0.0)
            p1, p2 = cargas[id_elem][1:3] if id_elem in cargas.keys() else (0.0 , 0.0)
            n1,f1,m1 = esforcos[id_elem][:3]
            
            funcao = None
            if tipo_diagrama == 'N':
                normal = esforco_normal(p1, p2,L,n1,L_x)
                funcao = normal
            elif tipo_diagrama == 'V':
                cortante = esforco_cortante(q1,q2,L,f1,L_x)
                funcao = cortante
            elif tipo_diagrama == 'M':
                momento = - momento_fletor(q1,q2,L,f1,m1,L_x)      
                funcao = momento
            else:
                return
            
            #Gráfico do elemento com deformação
            x_, y_ = coord_local_estrutura(xi, yi, theta, funcao, L_x, fator_k)
            # linha, = ax.plot(x_, y_, '-', linewidth=.5, color='red')
            #Pontos no elemeto
            x, y = coord_local_estrutura(xi, yi, theta, 0, L_x, fator_k)
            # quiver = ax.quiver(x_,y_,(x-x_), (y-y_), angles='xy', scale_units='xy', scale=1, color='red', width=0.001)

            if tipo_diagrama == 'N':
                artistas.extend(self.grafico_esforcos(ax, x_, y_, x, y, xi, yi, xf, yf))
            elif tipo_diagrama == 'V':
                artistas.extend(self.grafico_esforcos(ax, x_, y_, x, y, xi, yi, xf, yf))
            elif tipo_diagrama == 'M':
                artistas.extend(self.grafico_esforcos(ax, x_, y_, x, y, xi, yi, xf, yf))
            else:
                return

            self.editor.artista_esforco[id_elem] = artistas

    def grafico_esforcos(self, ax, x_, y_, x, y, xi, yi, xf, yf):
        #Plotar elemento
        elemento = ax.plot([xi, xf], [yi, yf], 'ro-', linewidth = 1.5, markersize = 3.5, markerfacecolor = "#000000", picker = 4)[0]
        #linha do gráfico
        linha, = ax.plot(x_, y_, '-', linewidth=.5, color='red')
        #verticais
        u = (x - x_)
        v = (y - y_)
        # quiver = ax.quiver(x_,y_,u, v, angles = 'xy', scale_units = 'xy', scale = 1, color = 'red', width = 0.001)
        start_x_, *_, end_x_ = x_
        start_x, *_, end_x = x
        start_y_, *_, end_y_ = y_
        start_y, *_, end_y = y
        linha_vertical_i, = ax.plot([start_x_, start_x], [start_y_,start_y], '-', linewidth=.5, color='red')
        linha_vertical_j, = ax.plot([end_x_, end_x], [end_y_,end_y], '-', linewidth=.5, color='red')
        
        return elemento, linha, linha_vertical_i, linha_vertical_j #, quiver
    # -----------------------------------------
    # REMOVER ARTISTAS
    # -----------------------------------------
    def remover_artista_esforco(self, id_elem):

        artistas = self.editor.artista_esforco.get(id_elem, [])

        for artista in artistas[:]:
            if artista.axes is not None:
                artista.remove()

        self.editor.artista_esforco.pop(id_elem, None)

        self.canvas.draw()
    # -----------------------------------------
    # REMOVER ESFORÇOS
    # -----------------------------------------
    
    def remover_esforco(self, esforco, id_elem = None):
        if self.editor.id_elemento == []:
            messagebox.showwarning(
                "Atenção",
                "Selecione um elemento no gráfico."
            )
            return
        if id_elem not in esforco.keys():
             messagebox.showinfo(
                "Informação",
                "Este elemento não possui esforço interno.")
             return
        
        self.remover_artista_esforco(id_elem)
        self.canvas.draw()
    
        # #Scaler para ajustar o tamanho do gráfico
        # ax.set_aspect('equal', adjustable='box')

        # import matplotlib.widgets as widgets

        # slider = widgets.Slider(ax=plt.axes([0.25, 0.01, 0.65, 0.03]), label='Deformação', valmin=.001, valmax=1, valinit=0, valstep=0.0001)

        # def update(val):
        #     k = slider.val
            
        #     #Gráfico do elemento com deformação
        #     x_, y_ = coord_local_estrutura(xi, yi, L_x,normal, k, theta)
        #     linha.set_xdata(x_)
        #     linha.set_ydata(y_)
        #     #Pontos no elemeto
        #     x, y = grafico_elemento(xi, yi, L_x, 0, k, theta)

        #     quiver.set_offsets(list(zip(x_, y_)))
        #     quiver.set_UVC((x-x_), (y-y_))

        #     m = np.max(momento)
        #     print(m)

        #     ax.set_aspect('equal', adjustable='box')
        #     plt.draw()

        # slider.on_changed(update)
        # plt.show()