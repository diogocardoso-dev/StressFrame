import numpy as np

class Gerenciador_No:
    def selecionar_no(self, event):
        if event.inaxes != self.ax:
            return
        if event.xdata is None:
            return
        clique = np.array([event.x, event.y])
        distancias = {}
        for id_no, coordenada in self.modelo.no.pos.items():
             px = self.ax.transData.transform(coordenada)
             distancias[id_no] = np.linalg.norm(clique - px)
        id_no = min(distancias, key=distancias.get)
        if distancias[id_no] <= 15:
            if self.editor.control_pressed:    
                self.editor.id_no[id_no] = self.modelo.no.pos[id_no] 
            else:
                self.editor.id_no.clear()
                self.editor.id_no[id_no] = self.modelo.no.pos[id_no]
            
            self.atualizar_marcador(id_no)

            # if id_no in self.modelo.apoio.apoios.keys():
            #     pass
            # else:
            #     print('Nenhum apoio aplicado.')
    # -----------------------------------------
    # MARCADOR DO NÓ SELECIONADO
    # -----------------------------------------
    def remover_marcador(self):
        if self.editor.marcador is not None:
            self.editor.marcador.remove()
            self.editor.marcador = None
            self.canvas.draw_idle()
             
    def atualizar_marcador(self, id):
        self.remover_marcador()
        x, y = self.editor.id_no[id]
        self.editor.marcador, = self.ax.plot(
                x, y,
                marker="o",
                markersize=13,
                markerfacecolor="none",
                markeredgecolor="red",
                markeredgewidth=1.5,
                zorder=10
            )
        self.canvas.draw_idle()