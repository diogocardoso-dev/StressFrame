from matplotlib.lines import Line2D
from matplotlib.collections import PatchCollection
from tkinter import messagebox
from tkinter.ttk import Combobox, Checkbutton
from tkinter import Label, Entry, CENTER, Frame, Button, IntVar
from utils.settings import *
from utils.plotagem_modelo import plot_apoio, gerar_apoio
import numpy as np
from utils.gerenciador_no import Gerenciador_No
from utils.gerenciador_apoios import GerenciadorApoios


class Prop_Apoio(Gerenciador_No,
                 GerenciadorApoios):
    def __init__(self):
        super().__init__()

    def barra_de_propriedade_apoio(self):
        self.editor.confirmacao = not self.editor.confirmacao
        self.barra_prop_apoio  =  Frame(self.root)
        self.barra_prop_apoio.place(relx = .85, rely = 0,  relwidth = .15, relheight = 1)

        self.editor.barra_prop = self.barra_prop_apoio

        self.label_nome_barra_apoio = Label(self.barra_prop_apoio,
                                               text = 'CONDIÇÕES DE APOIO', font= fonte_cabecalho)
        self.label_nome_barra_apoio.place(relx = .5, rely = .05, anchor = CENTER)

        self.label_selecionados_apoio = Label(self.barra_prop_apoio,
                                               text = f" ", font= fonte_cabecalho)
        self.label_selecionados_apoio.place(relx=.5, rely = .3, anchor = CENTER)
   
    
    def botoes_barra_propriedade_apoio(self, set, confirmar, cancelar):

        self.bt_aplicar_apoios  =  Button(self.barra_prop_apoio, text = "Aplicar",font=fonte_texto, command = set)
        self.bt_aplicar_apoios.place(relx = .18, rely = .96, relwidth = .32, anchor  =  CENTER)

        self.bt_ok_apoios = Button(self.barra_prop_apoio, text = "OK",font=fonte_texto, command = confirmar)
        self.bt_ok_apoios.place(relx = .465, rely = .96, relwidth = .2, anchor = CENTER)

        self.bt_cancelar_apoios = Button(self.barra_prop_apoio, text = "Cancelar",font=fonte_texto, command = cancelar)
        self.bt_cancelar_apoios.place(relx = .78, rely = .96,relwidth = .38 , anchor = CENTER)

    def set_apoios(self):

        
        if self.editor.barra_prop and self.editor.confirmacao:
            self.editor.barra_prop.destroy()

        if self.editor.elemento_ativado:
                self.desativar_desenho()
                
        if not self.editor.confirmacao:
            return
        
        self.apoio_()

    def apoio_(self):

        self.barra_de_propriedade_apoio()

        try:
            self.root.bind('<KeyRelease>', self.on_control_release)
            self.root.bind('<KeyPress>', self.on_control_press)
        except Exception as e:
            pass
        
        if not self.editor.control_pressed:
            self.inserir_no  =  self.fig.canvas.mpl_connect("button_press_event", self.selecionar_no)
        
        def check():
            x = int(self.var_apoio_x.get())
            y = int(self.var_apoio_y.get())
            z = int(self.var_apoio_rot.get())

            rest = [x, y, z]

            if rest == RESTRICOES[0]:
                self.editor.tipo_apoio = 0
            
            elif rest == RESTRICOES[1]:
                self.editor.tipo_apoio = 1

            elif rest == RESTRICOES[2]:
                self.editor.tipo_apoio = 2

            elif rest == RESTRICOES[3]:
                self.editor.tipo_apoio = 3

            elif rest == RESTRICOES[4]:
                self.editor.tipo_apoio = 4
            else:
                self.editor.tipo_apoio = None
        
        #------------------------CHECKBOX DE FIXAÇÃO DO POIO-----------------#

        #Check de restrição do apoio no eixo x
        self.var_apoio_x = IntVar(value = 0)

        #Checkbox de fixação do apoio
        self.label_desl_x = Label(self.barra_prop_apoio, text = 'Deslocamento X', font= fonte_cabecalho)
        self.label_desl_x.place(relx = .05, rely = .1, anchor = 'w')

        self.check_box_apoio_x_livre = Checkbutton(self.barra_prop_apoio, text = 'Livre', command = check, onvalue = 0, offvalue = 1, variable=self.var_apoio_x)
        self.check_box_apoio_x_livre.place(relx = .35, rely = .15, anchor = CENTER)

        self.check_box_apoio_x_fixo = Checkbutton(self.barra_prop_apoio, text = 'Restrito', command = check, onvalue = 1, offvalue = 0, variable=self.var_apoio_x)
        self.check_box_apoio_x_fixo.place(relx = .8, rely = .15, anchor = CENTER)
        
        #Check de restrição do apoio no eixo y
        self.var_apoio_y = IntVar(value=0)

        #Checkbox de fixação do apoio
        self.label_desl_y = Label(self.barra_prop_apoio, text = 'Deslocamento Y', font= fonte_cabecalho)
        self.label_desl_y.place(relx = .05, rely = .2, anchor = 'w')

        self.check_box_apoio_y_livre = Checkbutton(self.barra_prop_apoio, text = 'Livre', command = check, onvalue = 0, offvalue = 1, variable=self.var_apoio_y)
        self.check_box_apoio_y_livre.place(relx = .35, rely = .25, anchor = CENTER)

        self.check_box_apoio_y_fixo = Checkbutton(self.barra_prop_apoio, text = 'Restrito', command = check, onvalue = 1, offvalue = 0, variable=self.var_apoio_y)
        self.check_box_apoio_y_fixo.place(relx = .8, rely = .25, anchor = CENTER)

        #Check de restrição do apoio na rotação
        self.var_apoio_rot = IntVar(value=0)

        #Checkbox de fixação do apoio
        self.label_rot = Label(self.barra_prop_apoio, text = 'Rotação Z', font= fonte_cabecalho)
        self.label_rot.place(relx = .05, rely = .3, anchor = 'w')

        self.check_box_apoio_rot_livre = Checkbutton(self.barra_prop_apoio, text = 'Livre', command = check, onvalue = 0, offvalue = 1, variable=self.var_apoio_rot)
        self.check_box_apoio_rot_livre.place(relx = .35, rely = .35, anchor = CENTER)

        self.check_box_apoio_rot_fixo = Checkbutton(self.barra_prop_apoio, text = 'Restrito', command = check, onvalue = 1, offvalue = 0, variable=self.var_apoio_rot)
        self.check_box_apoio_rot_fixo.place(relx = .8, rely = .35, anchor = CENTER)

        #Ângulo dos apoios
        vcdm = self.root.register(apenas_numeros)
        
        self.lb_angle = Label(self.barra_prop_apoio, text = 'Ângulo(°):')
        self.lb_angle.place(relx = .2, rely = .4, anchor=CENTER)

        self.entry_angle = Entry(self.barra_prop_apoio, validate='key', validatecommand=(vcdm,"%P"))
        self.entry_angle.place(relx = .52, rely=.4, relwidth=.35, anchor=CENTER)

        # self.entry_angle.insert(0,'0.00')
        
        self.botoes_barra_propriedade_apoio(self.aplicar_apoio, self.confirmar_apoio, self.cancelar_apoio)

    def on_control_release(self, event):
        if event.keysym == 'Control_L':  # Verifica se a tecla pressionada for control
                # print("Control liberado")
            self.editor.control_pressed = not self.editor.control_pressed
    
    def on_control_press(self, event):
        if event.keysym == 'Control_L':  # Verifica se a tecla pressionada for control
            # print("Control pressionado")
            self.editor.control_pressed = not self.editor.control_pressed
            self.inserir_no  =  self.fig.canvas.mpl_connect("button_press_event", self.selecionar_no)
        
    def aplicar_apoio(self): 
        # Snapshot para permitir Ctrl+Z/Ctrl+Y das edições do modelo.
        if hasattr(self, "registrar_estado"):
            self.registrar_estado()

        if self.editor.id_no == {}:
            messagebox.showerror('Erro', 'Nenhum nó selecionado')
            return
        
        apoio = None
        for pos_apoio in self.editor.id_no.keys():
            if pos_apoio in self.editor.id_no.keys():
                x, y = self.modelo.no.CoordNo[pos_apoio - 1]
                angulo = int(self.entry_angle.get()) if self.entry_angle.get() != "" else 0.00
                
                if self.editor.tipo_apoio  ==  1:
                    self.modelo.apoio.rolete_hoz(pos_apoio)
                    # self.remover_apoio(pos_apoio)
                    self.aplicar_restricao(pos_apoio, self.editor.tipo_apoio,angulo)
                elif self.editor.tipo_apoio  ==  2:
                    self.modelo.apoio.pino(pos_apoio)
                    # self.remover_apoio(pos_apoio)
                    self.aplicar_restricao(pos_apoio, self.editor.tipo_apoio, angulo)
                elif self.editor.tipo_apoio  ==  3:
                    self.modelo.apoio.engaste(pos_apoio)
                    # self.remover_apoio(pos_apoio)
                    self.aplicar_restricao(pos_apoio, self.editor.tipo_apoio, angulo)        
                elif self.editor.tipo_apoio  ==  4:
                    self.modelo.apoio.rolete_vert(pos_apoio)
                    # self.remover_apoio(pos_apoio)
                    self.aplicar_restricao(pos_apoio, self.editor.tipo_apoio, angulo)
                elif self.editor.tipo_apoio  ==  0:
                    # self.remover_apoio(pos_apoio)
                    apoio = self.remover_apoio_(pos_apoio)

        self.remover_marcador()

        if self.editor.id_no != {}:
            self.editor.id_no = {}
        
        self.canvas.draw_idle()

    def remover_apoio_(self, pos_apoio):
        # Snapshot para permitir Ctrl+Z/Ctrl+Y das edições do modelo.
        if hasattr(self, "registrar_estado"):
            self.registrar_estado()
        if pos_apoio in self.modelo.apoio.apoios:
            # print('removendo apoio')
            self.modelo.no.remove_restricao(pos_apoio)
            # print(self.modelo.no.restricao)
            self.modelo.apoio.remover_apoio(pos_apoio)

            return None

    def cancelar_apoio(self):
        self.editor.confirmacao = not self.editor.confirmacao
        self.canvas.mpl_disconnect(self.inserir_no)
        self.remover_marcador()

        if self.editor.tipo_apoio is not None:
            self.editor.tipo_apoio  =  None
                    
        if self.editor.barra_prop is not None:
            self.editor.barra_prop = None

        self.barra_prop_apoio.destroy()


        self.canvas.draw()


    def confirmar_apoio(self):
        if self.modelo.apoio.apoios == {}:
            check = messagebox.askyesno('Confirmação', 'Nenhum apoio aplicado. Deseja sair?')
            if not check:
                return
        
        self.editor.confirmacao = not self.editor.confirmacao
        self.remover_marcador()
        # self.fig.canvas.mpl_disconnect(self.inserir_apoio)

    
        if self.editor.tipo_apoio is not None:
            self.editor.tipo_apoio  =  None

        # if self.editor.apoios_aplicados != []:
        #     self.editor.apoios_aplicados.clear()
        
        if self.editor.barra_prop is not None:
            self.editor.barra_prop = None

        self.fig.canvas.mpl_disconnect(self.inserir_no)

        self.barra_prop_apoio.destroy()