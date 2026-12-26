
class CriarElem:

    def __init__(self):
        pass

    def elementos_ligados(self, no):
        elementos_ligados = []
        for i, elem in self.modelo.elem.elem.items():
            print(f"Elemento {i}: {elem}")
            if no in elem:
                elementos_ligados.append(i)
                print(f"Elementos ligados ao nó {no}: {elementos_ligados}")


    def inserir_elemento(self, event):
        # Snapshot para permitir Ctrl+Z/Ctrl+Y das edições do modelo.
        if hasattr(self, "registrar_estado"):
            self.registrar_estado()
        if event.button  ==  1:
            if event.xdata is None or event.ydata is None:
                return
            x, y  =  event.xdata, event.ydata
            if self.editor.snap_ativado:
                x, y  =  self.snap_to_grid(x, y)
            if self.editor.ponto_inicial is None:
                self.editor.ponto_inicial  =  [x, y]
                if self.editor.ponto_inicial in self.modelo.no.CoordNo:
                    self.editor.posi  =  self.modelo.no.CoordNo.index(self.editor.ponto_inicial) + 1
                    # self.elementos_ligados(self.editor.posi)
                else:
                    self.modelo.no.no(x,y)
                    self.editor.posi  =  self.modelo.no.CoordNo.index([x,y]) + 1
            else:
                x1, y1  =  self.editor.ponto_inicial
                x2, y2  =  x, y
                if [x2,y2] in self.modelo.no.CoordNo:
                    self.editor.posf  =   self.modelo.no.CoordNo.index([x2,y2]) + 1
                else:
                    self.modelo.no.no(x2,y2)
                    self.editor.posf  =  self.modelo.no.CoordNo.index([x2,y2]) + 1

                self.modelo.elem.elemento(self.editor.posi, self.editor.posf)

                linha = self.ax.plot([x1, x2], [y1, y2], 'ro-', linewidth = 1, markersize = 3, markerfacecolor = '#0000FF', picker = 4)[0]

                self.lb_coordenadas['text'] = f'Coordenadas: ({x:.2f},{y:.2f}) - Comprimento: {self.modelo.elem.Lelem[self.modelo.elem.n_elem]:.2f}'
    
                self.editor.elementos[self.modelo.elem.n_elem] = linha

                self.editor.ponto_inicial  =  None

                if self.editor.linha_temporaria:
                    self.editor.linha_temporaria.remove()
                    self.editor.linha_temporaria  =  None

                #self.inserir_no()

                if self.editor.texto_n_elem:
                    self.elemento_text()

                if self.editor.texto_n_no:
                    self.no_text()

                self.canvas.draw_idle()

            if self.editor.posi is not None and self.editor.posf is not None:
                self.editor.posi  =  None
                self.editor.posf  =  None

    def no_movimento(self, event):
        if self.editor.ponto_inicial is not None and event.xdata is not None and event.ydata is not None:
            if self.editor.linha_temporaria:
                self.editor.linha_temporaria.remove()

            if self.editor.snap_ativado:
                x2, y2  =  self.snap_to_grid(event.xdata, event.ydata)
            
            else:
                x2, y2  =  event.xdata, event.ydata

            x1, y1  =  self.editor.ponto_inicial    
                 
            self.estilo_cursor('crosshair')
            
            self.lb_coordenadas['text'] = f'Coordenadas: ({x2:.2f} , {y2:.2f}) - Comprimento: {((x2-x1)**2 + (y2-y1)**2)** .5:.2f}'
        
            self.editor.linha_temporaria =  self.ax.plot([x1, x2], [y1, y2], 'b--', linewidth = .8)[0]

            self.canvas.draw_idle()
