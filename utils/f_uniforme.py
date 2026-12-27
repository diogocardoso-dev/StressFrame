import numpy as np
from tkinter import CENTER, Button, Entry, Frame, Label
from tkinter import messagebox
from utils.settings import *
from numpy import array
from utils.plotagem_modelo import plot_load
from utils.deletar_objeto import ObjCarga as obj
from utils.gerenciador_cargas import GerenciadorCarregamento

class Carga_Uniforme(GerenciadorCarregamento):

    def barra_de_propriedade_carga_uniforme(self):
        self.editor.confirmacao = not self.editor.confirmacao #False
        self.barra_prop_uniforme  =  Frame(self.root)
        self.barra_prop_uniforme.place(relx = .85, rely = 0,  relwidth = .15, relheight = 1)

        self.editor.barra_prop = self.barra_prop_uniforme

        self.label_nome_barra_uniforme = Label(self.barra_prop_uniforme,
                                               text = 'Carregamento uniforme', font=fonte_cabecalho)
        self.label_nome_barra_uniforme.place(relx = .5, rely = .05, anchor = CENTER)

        self.label_selecionados_forcas_uniforme = Label(self.barra_prop_uniforme,
                                               text = f" ", font=fonte_cabecalho)
        self.label_selecionados_forcas_uniforme.place(relx=.5, rely = .35, anchor = CENTER)
    
    def botoes_barra_propriedade_forcas_uniforme(self, set_, confirmar, cancelar):

        self.bt_aplicar_forcas_uniforme = Button(self.barra_prop_uniforme, text = "Aplicar",font=fonte_texto, command = set_)
        self.bt_aplicar_forcas_uniforme.place(relx = .18, rely = .96, relwidth = .32, anchor  =  CENTER)

        self.bt_ok_forcas_uniforme  =  Button(self.barra_prop_uniforme, text = "OK",font=fonte_texto, command = confirmar)
        self.bt_ok_forcas_uniforme.place(relx = .465, rely = .96, relwidth = .2, anchor = CENTER)

        self.bt_cancelar_forcas_uniforme  =  Button(self.barra_prop_uniforme, text = "Cancelar",font=fonte_texto, command = cancelar)
        self.bt_cancelar_forcas_uniforme.place(relx = .78, rely = .96,relwidth = .38 , anchor = CENTER)

        self.bt_remover_carga_uniforme  =  Button(self.barra_prop_uniforme, text = "Remover",font=fonte_texto, command = self._delete_carregamento)
        self.bt_remover_carga_uniforme.place(relx = .2, rely = .22,relwidth = .38 , anchor = CENTER)
        
    def set_carga_uniforme(self):
        
        if self.editor.elemento_ativado:
            self.desativar_desenho()
            
        if self.editor.barra_prop and self.editor.confirmacao:
            self.editor.barra_prop.destroy()
            
        if not self.editor.confirmacao:
            return 
        
        self.carga_distribuida_uniforme()
    
    def carga_distribuida_uniforme(self): 
        # Snapshot para permitir Ctrl+Z/Ctrl+Y das edições do modelo.
        if hasattr(self, "registrar_estado"):
            self.registrar_estado()
        
        self.selecao()
        self.resetar_selecao_elemento()
        self.barra_de_propriedade_carga_uniforme()

        vcdm = self.root.register(apenas_numeros)

        self.label_qx  =  Label(self.barra_prop_uniforme, text = "Qx:")
        self.label_qx.place(relx = .1, rely =  .1, anchor = CENTER)

        self.entry_qx = Entry(self.barra_prop_uniforme, validate = "key", validatecommand = (vcdm, "%P"))
        self.entry_qx.place(relx =  .5, rely =  .1, relwidth = .5,anchor = CENTER)
        #label de unidades de medida do carregamento
        self.label_unidade_0  =  Label(self.barra_prop_uniforme, text = "kN/m")
        self.label_unidade_0.place(relx =  .85, rely =  .1, anchor = CENTER)

        self.label_qy  =  Label(self.barra_prop_uniforme, text = "Qy:")
        self.label_qy.place(relx =  .1, rely =  .15, anchor = CENTER)

        self.entry_qy  =  Entry(self.barra_prop_uniforme, validate = "key", validatecommand = (vcdm, "%P"))
        self.entry_qy.place(relx =  .5, rely =  .15, relwidth = .5, anchor = CENTER)

        #label de unidades de medida do carregamento
        self.label_unidade_1 = Label(self.barra_prop_uniforme, text = "kN/m")
        self.label_unidade_1.place(relx = .85, rely =  .15, anchor = CENTER)

        def set():
            if self.editor.id_elemento == []:
                messagebox.showerror('Erro', 'Nenhum elemento desenhado')
            else:        
                try:
                    Qx = float(self.entry_qx.get().replace(',', '.')) if self.entry_qx.get().strip() else 0.0
                    Qy = float(self.entry_qy.get().replace(',', '.')) if self.entry_qy.get().strip() else 0.0
                    if not np.all(np.isfinite([Qx, Qy])):
                        raise ValueError
                except (TypeError, ValueError):
                    messagebox.showerror("Carga inválida", "Informe valores numéricos finitos para Qx e Qy.")
                    return
                for id in self.editor.id_elemento:
                    self._delete_carregamento()
                    # self.ax_copy = self.ax
                    self.modelo.carga_distribuida.carga_dist(id,'Uniforme', Qx, Qx, Qy, Qy)

                    carga_uniforme = plot_load(self.modelo, ax=True, ax_= self.ax, n_elem= id)
                    self.plot_f_uniforme(carga_uniforme, id)

                    self.editor.elementos[id].set_color('red')

                self.editor.id_elemento.clear()
                self.label_selecionados_forcas_uniforme.configure(text = 'Carregamento aplicado')
                # self.editor.confirmacao = not self.editor.confirmacao #True
                self.canvas.draw()     

        def cancelar():
            self.editor.confirmacao = not self.editor.confirmacao
            # print(self.editor.confirmacao)
            # self.fig.canvas.mpl_disconnect(self.id)
                         
            self.canvas.draw()
                    
            self.desativar_selecao_elemento()

            if self.editor.barra_prop is not None:
                self.editor.barra_prop = None
                
            self.barra_prop_uniforme.destroy()

        def confirmar():
            self.editor.confirmacao = not self.editor.confirmacao #True
            # self.fig.canvas.mpl_disconnect(self.id)

            try:
                self.desativar_selecao_elemento()
            except:
                pass

            if self.editor.barra_prop is not None:
                self.editor.barra_prop = None

            self.barra_prop_uniforme.destroy()

        self.botoes_barra_propriedade_forcas_uniforme(set, confirmar, cancelar)
    
    def _delete_carregamento(self):
        if self.editor.id_elemento != []:
            for i in self.editor.id_elemento:
                if i in self.modelo.carga_distribuida.carregamento.keys():
                    obj(self.editor.artistas_carga_uniforme).del_objeto(i)
                    self.modelo.carga_distribuida._del_carregamento(i)
        else:
            return
        
        self.canvas.draw()
    
    def plot_f_uniforme(self, parametros,id):
        if parametros[0] == 'Uniforme':
            objeto = []
            for linha, valor in parametros[1].items():
                objeto.append(self.ax.arrow(valor[0],valor[1],valor[2],valor[3],lw = .5, head_width=valor[5], head_length=valor[6], fc='r', ec='r', length_includes_head=True, shape = 'full', joinstyle='round'))

            #Plotando a linha de referência
            args = parametros[2]
            linha_ref = self.ax.plot(*args)
            objeto.append(linha_ref)

            #plotando texto
            args_text = parametros[3]
            text_ref = self.ax.text(args_text[0], args_text[1], args_text[2], va = args_text[3], ha = args_text[4], color = args_text[5])
            objeto.append(text_ref)
            q_h = None
            if parametros[4] != None:
                #Plotando a carga horizontal
                arg_h = parametros[4]
                q_h = self.ax.quiver(arg_h[0], arg_h[1], arg_h[2], arg_h[3], scale_units='xy', angles='xy', scale = 0.5, color = 'm')

                objeto.append(q_h)
            
            obj(self.editor.artistas_carga_uniforme).set_objeto(id, objeto)
            
            # print(obj(self.editor.artistas_carga_uniforme).__str__(id))
