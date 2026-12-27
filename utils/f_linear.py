import numpy as np
from numpy import array, linalg
from tkinter import Label, Entry, CENTER, Frame, Button
from tkinter import messagebox
from utils.settings import *
from utils.plotagem_modelo import plot_load
from utils.gerenciador_cargas import GerenciadorCarregamento



class Carga_Linear(GerenciadorCarregamento):
        
    def barra_de_propriedade_carga_linear(self):
        self.editor.confirmacao = not self.editor.confirmacao
        self.barra_prop_linear =  Frame(self.root)
        self.barra_prop_linear.place(relx = .85, rely = 0,  relwidth = .15, relheight = 1)

        self.editor.barra_prop = self.barra_prop_linear

        self.label_nome_barra_linear = Label(self.barra_prop_linear,
                                               text = 'Carregamento linear', font=fonte_cabecalho)
        self.label_nome_barra_linear.place(relx = .5, rely = .05, anchor = CENTER)

        self.label_selecionados_forcas_linear = Label(self.barra_prop_linear,
                                               text = f" ")
        self.label_selecionados_forcas_linear.place(relx=.5, rely = .3, anchor = CENTER)
    
    def botoes_barra_propriedade_forcas_linear(self, set_, confirmar, cancelar):

        self.bt_aplicar_forcas_linear  =  Button(self.barra_prop_linear, text = "Aplicar",font=fonte_texto, command = set_)
        self.bt_aplicar_forcas_linear.place(relx = .18, rely = .96, relwidth = .32, anchor  =  CENTER)

        self.bt_ok_forcas_linear  =  Button(self.barra_prop_linear, text = "OK",font=fonte_texto, command = confirmar)
        self.bt_ok_forcas_linear.place(relx = .465, rely = .96, relwidth = .2, anchor = CENTER)

        self.bt_cancelar_forcas_linear  =  Button(self.barra_prop_linear, text = "Cancelar",font=fonte_texto, command = cancelar)
        self.bt_cancelar_forcas_linear.place(relx = .78, rely = .96,relwidth = .38 , anchor = CENTER)

    def carga_distribuida_linear(self):
        # Snapshot para permitir Ctrl+Z/Ctrl+Y das edições do modelo.
        if hasattr(self, "registrar_estado"):
            self.registrar_estado()

        self.selecao()
        self.resetar_selecao_elemento()
        self.barra_de_propriedade_carga_linear()

        vcdm = self.root.register(apenas_numeros)

        #Carregamento horizontal inicial
        self.label_qxi  =  Label(self.barra_prop_linear, text = "Qxi:")
        self.label_qxi.place(relx =  .1, rely =  .1, anchor = CENTER)

        self.entry_qxi  =  Entry(self.barra_prop_linear, validate = "key", validatecommand = (vcdm, "%P"))
        self.entry_qxi.place(relx =  .5, rely =  .1,relwidth = .5, anchor = CENTER)

        self.label_unid_qxi  =  Label(self.barra_prop_linear, text = "kN/m")
        self.label_unid_qxi.place(relx =  .85, rely =  .1, anchor = CENTER)

        #Carregamento vetical inicial
        self.label_qyi  =  Label(self.barra_prop_linear, text = "Qyi:")
        self.label_qyi.place(relx =  .1, rely =  .15, anchor = CENTER)

        self.entry_qyi  =  Entry(self.barra_prop_linear, validate = "key", validatecommand = (vcdm, "%P"))
        self.entry_qyi.place(relx =  .5, rely =  .15,relwidth = .5, anchor = CENTER)

        self.label_unid_qyi  =  Label(self.barra_prop_linear, text = "kN/m")
        self.label_unid_qyi.place(relx =  .85, rely =  .15, anchor = CENTER)

        #Carregamento horizontal final
        self.label_qxj  =  Label(self.barra_prop_linear, text = "Qxj:")
        self.label_qxj.place(relx =  .1, rely =  .2, anchor = CENTER)

        self.entry_qxj  =  Entry(self.barra_prop_linear, validate = "key", validatecommand = (vcdm, "%P"))
        self.entry_qxj.place(relx =  .5, rely =  .2,relwidth = .5, anchor = CENTER)

        self.label_unid_qxj  =  Label(self.barra_prop_linear, text = "kN/m")
        self.label_unid_qxj.place(relx =  .85, rely =  .2, anchor = CENTER)

        #Carregamento vertical final
        self.label_qyj  =  Label(self.barra_prop_linear, text = "Qyj:")
        self.label_qyj.place(relx =  .1, rely =  .25, anchor = CENTER)

        self.entry_qyj  =  Entry(self.barra_prop_linear, validate = "key", validatecommand = (vcdm, "%P"))
        self.entry_qyj.place(relx =  .5, rely =  .25,relwidth = .5, anchor = CENTER)

        self.label_unid_qyj  =  Label(self.barra_prop_linear, text = "kN/m")
        self.label_unid_qyj.place(relx =  .85, rely =  .25, anchor = CENTER)

        def set():
            if self.editor.id_elemento == []:
                messagebox.showerror('Erro', 'Nenhum elemento desenhado')
            else:        
                try:
                    Qxi, Qyi, Qxj, Qyj = [float(e.get().replace(',', '.')) if e.get().strip() else 0.00
                        for e in (self.entry_qxi, self.entry_qyi, self.entry_qxj, self.entry_qyj)]
                    if not np.all(np.isfinite([Qxi, Qyi, Qxj, Qyj])):
                        raise ValueError
                except (TypeError, ValueError):
                    messagebox.showerror("Carga inválida", "Informe valores numéricos finitos para as quatro intensidades.")
                    return
                for id in self.editor.id_elemento:
                    if id in self.modelo.carga_distribuida.carregamento.keys():
                        self.remover_carregamento(id)
                    self.modelo.carga_distribuida.carga_dist(id, "Linear", Qxi, Qxj, Qyi, Qyj)
                    carga_linear = self.plot_carregamento(self.modelo, id, 'Linear')

                    self.editor.elementos[id].set_color('red')

            self.editor.id_elemento.clear()
            self.canvas.draw_idle()

        def cancelar():
            self.editor.confirmacao = not self.editor.confirmacao
            self.editor.barra_prop = None
            # self.fig.canvas.mpl_disconnect(self.id)
                          
            try:
                for id in self.modelo.carga_distribuida.carregamento.keys():
                    try:
                        self.modelo.carga_distribuida._del_carregamento(id)
                        self.remover_carregamento(id)

                        self.canvas.draw()
                    except:
                        pass
                    
                self.desativar_selecao_elemento()

            except:
                pass
                
            self.barra_prop_linear.destroy()

        def confirmar():
            self.editor.confirmacao = True
            self.editor.barra_prop = None
            # self.fig.canvas.mpl_disconnect(self.id)

            try:
                self.desativar_selecao_elemento()
            except:
                pass

            self.barra_prop_linear.destroy()

        self.botoes_barra_propriedade_forcas_linear(set, confirmar, cancelar)

    def set_carga_linear(self):
        
        if self.editor.elemento_ativado:
            self.desativar_desenho()

        if self.editor.barra_prop and self.editor.confirmacao:
            self.editor.barra_prop.destroy()

        if not self.editor.confirmacao:
            return 
        
        self.carga_distribuida_linear()