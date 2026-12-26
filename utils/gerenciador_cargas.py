import numpy as np
from utils.settings import *
from tkinter import messagebox

class GerenciadorCarregamento:
    def plot_carregamento(self, modelo, id_elem, tipo, k = .1):

        self.remover_artistas(id_elem)

        x_aux, y_aux = 0, 0 

        xi,xj,yi,yj = modelo.elem.coord_elem[id_elem]
        L = modelo.elem.Lelem[id_elem]
        n = int(L) * 5
        theta = modelo.elem.arct[id_elem]
        # tipo = modelo.carga_distribuida.carregamento[id_elem][0]

        qxi, qxj, qyi, qyj = 0, 0, 0, 0

        if tipo == "Uniforme":
            qxi, qxi = modelo.carga_distribuida.carregamento[id_elem][1::2]
            qxi, qyi = -qxi, -qyi  # Invertendo

        elif tipo == "Linear":
            qxi, qxj, qyi, qyj = modelo.carga_distribuida.carregamento[id_elem][1:]
            qyi, qyj = -qyi, -qyj

        p = lambda x: ((qxj - qxi)/L) * x + qxi
        f = lambda x: ((qyj - qyi)/L) * x + qyi

        artistas = []
        
        
        if qyi != 0 or qyj != 0:
            Lx = np.linspace(0,L, n)
            #Pontos no elemeto
            x, y = coord_local_estrutura(xi, yi, theta,0, Lx, k)
            #Gráfico do carregamento vertical
            xv, yv = coord_local_estrutura(xi, yi, theta, f(Lx), Lx, k)
            linha = self.ax.plot(xv, yv, '-', linewidth=.5, color='red')[0]
            u = (x - xv)
            v = (y - yv)
            quiver = self.ax.quiver(xv,yv,u,v,angles='xy', scale_units='xy', scale=1, color='red', width=0.001)

            objs = (linha, quiver)

            for i in objs:
                artistas.append(i)

        if qxi != 0 or qxj != 0:
            #TODO: CONSIDERAR PARA CARGAS NEGATIVAS -> O PONTO DE INÍCIO SOME E ATRIBUI O PONTO FINAL
            n = 10
            m = n - 1
            Lx = np.linspace(0,L, n)
            xh, yh = coord_local_estrutura(xi, yi, theta,.5, Lx, k) 
            u = p(Lx) * k 
            v = np.zeros(n)
            u,v = rotacao(u,v,theta)
            quiver = self.ax.quiver(xh[:m],yh[:m],u[:m],v[:m],angles='xy', scale_units='xy', scale=1, color='m', width=0.002)

            artistas.append(quiver)

        #TEXTO DO CARREGAMENTO
        if qxi != 0 and qxj == 0:
            if qxi < 0:
                qxi *=-1
            texto = self.ax.text(xh[0],yh[0],f'{qxi} kN/m',rotation=theta,ha="center", va="bottom")
        elif qxj != 0 and qxi ==0:
            if qxj < 0:
                 qxj *=-1
            texto = self.ax.text(xh[-1],yh[-1],f'{qxj} kN/m',rotation=theta,ha="center", va="bottom")
        elif qxi == qxj and qxi !=0 and qxj !=0:
            if qxi < 0:
                qxi *= -1
            if qxj < 0:
                qxj *= -1
            texto = self.ax.text(xh[5],yh[5],f'{qxi} kN/m',rotation=theta,ha="center", va="bottom")
        elif qxi !=0 and qxj !=0:
            if qxi < 0:
                qxi *= -1
            if qxj < 0:
                qxj *= -1
            texto1 = self.ax.text(xh[0],yh[0],f'{qxi} kN/m',rotation=theta,ha="center", va="bottom")
            artistas.append(texto1)
            texto2 = self.ax.text(xh[-1],yh[-1],f'{qxj} kN/m',rotation=theta,ha="center", va="bottom")
            artistas.append(texto2)

        if qyi != 0 and qyj == 0:
            if qyi < 0:
                qyi *=-1
            texto = self.ax.text(xv[0],yv[0],f'{qyi} kN/m',rotation=theta,ha="center", va="bottom")
        elif qyj != 0 and qyi ==0:
            if qyj < 0:
                qyj *=-1
            texto = self.ax.text(xv[-1],yv[-1],f'{qyj} kN/m',rotation=theta,ha="center", va="bottom")
        elif qyi == qyj and qyi != 0 and qyj != 0:
            if qyi < 0:
                qyi *= -1
            if qyj < 0:
                qyj *= -1
            texto = self.ax.text(xv[5],yv[5],f'{qyi} kN/m',rotation=theta,ha="center", va="bottom")
        elif qyi !=0 and qyj !=0:
            if qyi < 0:
                qyi *= -1
            if qyj < 0:
                qyj *= -1
            texto1 = self.ax.text(xv[0],yv[0],f'{qyi} kN/m',rotation=theta,ha="center", va="bottom")
            artistas.append(texto1)
            texto2 = self.ax.text(xv[-1],yv[-1],f'{qyj} kN/m',rotation=theta,ha="center", va="bottom")
            artistas.append(texto2)

        try:
            artistas.append(texto)
        except:
            pass
        self.editor.artistas_carregamento[id_elem] = artistas


    # -----------------------------------------
    # REMOVER ARTISTAS
    # -----------------------------------------
    def remover_artistas(self, id_elem):
        if id_elem in self.editor.artistas_carregamento:
            for artista in self.editor.artistas_carregamento[id_elem]:
                artista.remove()    
            del self.editor.artistas_carregamento[id_elem]
    
    # -----------------------------------------
    # REMOVER CARREGAMENTO
    # -----------------------------------------
    
    def remover_carregamento(self, id_elem = None):
        if self.editor.id_elemento == []:
            messagebox.showwarning(
                "Atenção",
                "Selecione um elemento no gráfico."
            )
            return
        if id_elem not in self.modelo.carga_distribuida.carregamento.keys():
             messagebox.showinfo(
                "Informação",
                "Este elemento não possui carga.")
             return
        
        self.remover_artistas(id_elem)
        self.canvas.draw_idle()