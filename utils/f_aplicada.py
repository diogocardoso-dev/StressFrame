from tkinter import Label, Entry, CENTER, Frame, Button
from tkinter import messagebox
from utils.settings import *
from matplotlib.lines import Line2D
import numpy as np
from utils.gerenciador_no import Gerenciador_No

class Forca_Aplicada(Gerenciador_No):

    def barra_de_propriedade_forcas(self):
        self.editor.confirmacao = not self.editor.confirmacao
        self.barra_prop_forcas  =  Frame(self.root)
        self.barra_prop_forcas.place(relx = .85, rely = 0,  relwidth = .15, relheight = 1)

        self.editor.barra_prop = self.barra_prop_forcas

        self.label_nome_barra_forcas = Label(self.barra_prop_forcas,
                                               text = 'Carregamento nodal', font= fonte_cabecalho)
        self.label_nome_barra_forcas.place(relx = .5, rely = .05, anchor = CENTER)

        self.label_selecionados_forcas = Label(self.barra_prop_forcas,
                                               text = f" ", font= fonte_cabecalho)
        self.label_selecionados_forcas.place(relx=.5, rely = .3, anchor = CENTER)
    
    def botoes_barra_propriedade_forcas(self, set, confirmar, cancelar):

        self.bt_aplicar_forcas  =  Button(self.barra_prop_forcas, text = "Aplicar",font=fonte_texto, command = set)
        self.bt_aplicar_forcas.place(relx = .18, rely = .96, relwidth = .32, anchor  =  CENTER)

        self.bt_ok_forcas  =  Button(self.barra_prop_forcas, text = "OK",font=fonte_texto, command = confirmar)
        self.bt_ok_forcas.place(relx = .465, rely = .96, relwidth = .2, anchor = CENTER)

        self.bt_cancelar_forcas  =  Button(self.barra_prop_forcas, text = "Cancelar",font=fonte_texto, command = cancelar)
        self.bt_cancelar_forcas.place(relx = .78, rely = .96,relwidth = .38 , anchor = CENTER)

    
    def set_forca_aplicada_no(self):
        if self.editor.barra_prop and self.editor.confirmacao:
            self.editor.barra_prop.destroy()
        
        if self.editor.elemento_ativado:
            self.desativar_desenho()

        if not self.editor.confirmacao:
            return
        
        self.forca_aplicada()
    
    def on_control_release(self, event):
        if event.keysym == 'Control_L':  # Verifica se a tecla pressionada for control
            # print("Control liberado")
            self.editor.control_pressed = not self.editor.control_pressed


    def on_control_press(self, event):
        if event.keysym == 'Control_L':  # Verifica se a tecla pressionada for control
            # print("Control pressionado")
            self.editor.control_pressed = not self.editor.control_pressed
            self.inserir_no  =  self.fig.canvas.mpl_connect("button_press_event", self.selecionar_no)


    def forca_aplicada(self):
        # Snapshot para permitir Ctrl+Z/Ctrl+Y das edições do modelo.
        if hasattr(self, "registrar_estado"):
            self.registrar_estado()

        self.barra_de_propriedade_forcas()

        vcdm = self.root.register(apenas_numeros)
        
        #Label/Entry/Unidade da força aplicada horizontalmente
        self.label_Fx  =  Label(self.barra_prop_forcas, text  =  "Fx:")
        self.label_Fx.place(relx  =  .05, rely  =  .1, anchor = 'w')

        self.entry_Fx  =  Entry(self.barra_prop_forcas, validate='key', validatecommand=(vcdm, '%P'))
        self.entry_Fx.place(relx  =  .5, rely  =  .1, relwidth  =  .5, anchor = CENTER)

        self.label_unid_fx  =  Label(self.barra_prop_forcas, text  =  "kN")
        self.label_unid_fx.place(relx  =  .8, rely  =  .1, anchor = 'w')
        
        #Label/Entry/Unidade da força aplicada verticalmente
        self.label_Fy  =  Label(self.barra_prop_forcas, text = "Fy:")
        self.label_Fy.place(relx  =  .05, rely  =  .15, anchor = 'w')

        self.entry_Fy  =  Entry(self.barra_prop_forcas, validate='key', validatecommand=(vcdm, '%P'))
        self.entry_Fy.place(relx =  .5, rely =  .15, relwidth = .5, anchor = CENTER)

        self.label_unid_fy  =  Label(self.barra_prop_forcas, text = "kN")
        self.label_unid_fy.place(relx =  .8, rely =  .15, anchor = 'w')
        
        #Label/Entry/Unidade do momento aplicado
        self.label_M  =  Label(self.barra_prop_forcas, text = "Mz:")
        self.label_M.place(relx =  .05, rely =  .2, anchor = 'w')

        self.entry_M  =  Entry(self.barra_prop_forcas, validate='key', validatecommand=(vcdm, '%P'))
        self.entry_M.place(relx =  .5, rely =  .2,relwidth  =  .5, anchor = CENTER)

        self.label_unid_M  =  Label(self.barra_prop_forcas, text = "kNm")
        self.label_unid_M.place(relx =  .8, rely =  .2, anchor = 'w')

                 
        try:
            self.root.bind('<KeyRelease>', self.on_control_release)

            self.root.bind('<KeyPress>', self.on_control_press)
        except Exception as e:
            pass

        if not self.editor.control_pressed:
            self.inserir_no  =  self.fig.canvas.mpl_connect("button_press_event", self.selecionar_no)


        def set():
            if self.editor.id_no == { }:
                messagebox.showerror('Erro', 'Nenhum elemento desenhado')
            else:

                try:
                    Fx = float(self.entry_Fx.get().replace(',', '.')) if self.entry_Fx.get().strip() else 0.0
                    Fy = float(self.entry_Fy.get().replace(',', '.')) if self.entry_Fy.get().strip() else 0.0
                    M = float(self.entry_M.get().replace(',', '.')) if self.entry_M.get().strip() else 0.0
                    if not np.all(np.isfinite([Fx, Fy, M])):
                        raise ValueError
                except (TypeError, ValueError):
                    messagebox.showerror("Carga inválida", "Informe valores numéricos finitos para Fx, Fy e M.")
                    return

                fx = None
                fy = None
                mz = None

                color = 'b'
                sfac = .8
                lw = 3.5
                

                for pos_forca in self.editor.id_no:
                    try:
                        self.editor.ponto.pop(0).remove()
                    except:
                        pass

                    self.modelo.carga_aplicada.forca_aplicada_no(pos_forca, Fx, Fy, M)

                    if Fx > 0:
                        if pos_forca in self.modelo.no.pos.keys():
                            coordx, coordy  =  self.modelo.no.pos[pos_forca]
                            
                            dx = sfac * np.sign(Fx)
                            dy = 0.
                            ha_my = 'center'
                            x0, y0 = coordx - dx, coordy - dy
                            x0t, y0t = x0, y0
                            label_fx = self.ax.arrow(x0,y0,
                                dx, dy,
                                lw=lw,
                                head_width=0.1 * sfac, 
                                head_length=0.2 * sfac,
                                fc=color, 
                                ec=color,
                                length_includes_head=True, 
                                shape='full',
                                joinstyle='round'
                                )
                            label_fx_arrow = self.ax.text(x0t, 
                                                          y0t, 
                                                          f'{Fx}kN', 
                                                          color=color, 
                                                          va='bottom', 
                                                          ha=ha_my)
                            fx = [label_fx, label_fx_arrow]

                    if Fy > 0:
                        if pos_forca in self.modelo.no.pos.keys():
                            coordx, coordy  =  self.modelo.no.pos[pos_forca]
                            dx = .0
                            dy = sfac * np.sign(Fy)
                            ha_my = 'left'
                            x0, y0 = coordx - dx, coordy - dy
                            x0t, y0t = x0, y0
                            label_fy = self.ax.arrow(x0, y0,
                                dx, dy,
                                lw=lw,
                                head_width=0.1 * sfac, 
                                head_length=0.2 * sfac,
                                fc=color, 
                                ec=color,
                                length_includes_head=True, 
                                shape='full',
                                joinstyle='round'
                                )
                            label_fy_arrow = self.ax.text(x0t, 
                                                          y0t, 
                                                          f'{Fy}kN', 
                                                          color=color, 
                                                          va='bottom', 
                                                          ha=ha_my)
                            fy = [label_fy, label_fy_arrow]

                    if M > 0:
                        if pos_forca in self.modelo.no.pos.keys():
                            coordx, coordy  =  self.modelo.no.pos[pos_forca]
                            marker_type = r'$\curvearrowleft$'
                            momento = self.ax.plot(coordx, coordy, 
                                                   marker=marker_type, 
                                                   markersize=30,
                                                   color=color
                                                   )

                            label = self.ax.text(coordx, coordy, f'\n  {M}kNm', fontsize=10,
                                    color=color, va='top', ha='right')

                            mz = [momento, label]
                           
                    if Fx < 0:
                        if pos_forca in self.modelo.no.pos.keys():
                            coordx, coordy  =  self.modelo.no.pos[pos_forca]
                            dx = sfac * np.sign(Fx)
                            dy = 0.
                            ha_my = 'center'
                            x0, y0 = coordx, coordy
                            x0t, y0t = x0 + dx, y0 +dy
                            label_fx = self.ax.arrow(x0, y0,
                                dx, dy,
                                lw=lw,
                                head_width=0.1 * sfac, head_length=0.2 * sfac,
                                fc=color, ec=color,
                                length_includes_head=True, shape='full',
                                joinstyle='round')
                            label_fx_arrow = self.ax.text(x0t, y0t, f'{-Fx}kN', color=color, va='bottom', ha=ha_my)
                            fx = [label_fx, label_fx_arrow]

                    if Fy < 0:
                        if pos_forca in self.modelo.no.pos.keys():
                            coordx, coordy  =  self.modelo.no.pos[pos_forca]
                            dx = .0
                            dy = sfac * np.sign(Fy)
                            ha_my = 'left'
                            x0, y0 = coordx, coordy
                            x0t, y0t = x0 + dx, y0 + dy
                            label_fy = self.ax.arrow(x0, y0,
                                dx, dy,
                                lw=lw,
                                head_width=0.1 * sfac, head_length=0.2 * sfac,
                                fc=color, ec=color,
                                length_includes_head=True, shape='full',
                                joinstyle='round')
                            label_fy_arrow = self.ax.text(x0t, y0t, f'{-Fy}kN', color=color, va='bottom', ha=ha_my)
                            fy = [label_fy, label_fy_arrow]

                    if M < 0:
                        if pos_forca in self.modelo.no.pos.keys():
                            coordx, coordy  =  self.modelo.no.pos[pos_forca]
                            marker_type = r'$\curvearrowright$'
                            label = self.ax.text(coordx, coordy, f'\n  {-M}kNm', fontsize=10, color=color, va='top', ha='left')

                            momento = self.ax.plot(coordx, coordy, marker=marker_type, markersize=30, color=color)

                            mz = [momento, label]

                    if fx is not None:
                        self.editor.carga_aplicada_x.append(fx)
                    if fy is not None:
                        self.editor.carga_aplicada_y.append(fy)
                    if mz is not None:
                        self.editor.carga_aplicada_z.append(mz)

                self.remover_marcador()

                self.label_selecionados_forcas.configure(text = f'Força aplicada')
                self.canvas.draw()
            
                if self.editor.id_no:
                    self.editor.id_no.clear()
                if self.editor.ponto:
                    self.editor.ponto.clear()

        def confirmar():
            self.editor.confirmacao = not self.editor.confirmacao
            # self.fig.canvas.mpl_disconnect(self.inserir_no)
            self.remover_marcador()
            
            self.fig.canvas.mpl_disconnect(self.inserir_no)
            self.barra_prop_forcas.destroy()

            if self.editor.barra_prop is not None:
                self.editor.barra_prop = None


        def cancelar():
            
            self.editor.confirmacao = not self.editor.confirmacao
            self.fig.canvas.mpl_disconnect(self.inserir_no)
            self.remover_marcador()

            if self.editor.carga_aplicada_x != []:
                for forca in self.editor.carga_aplicada_x:
                    for item in forca:
                        item.remove()
                self.editor.carga_aplicada_x.clear()

            if self.editor.carga_aplicada_y != []:
                for forca in self.editor.carga_aplicada_y:
                    for item in forca:
                        item.remove()
                self.editor.carga_aplicada_y.clear()
            
            if self.editor.carga_aplicada_z != []:
                for forca in self.editor.carga_aplicada_z:
                    for item in forca:
                        try:
                            item.remove()
                        except:
                            item[0].remove()
                            
                self.editor.carga_aplicada_z.clear()
        
            for p in self.editor.ponto:
                p.remove()
            
            if self.editor.ponto != []:
                self.editor.ponto.clear()

            if self.editor.id_no != []:
                self.editor.id_no.clear()

            if self.editor.barra_prop is not None:
                self.editor.barra_prop = None

            self.canvas.draw()

            self.barra_prop_forcas.destroy()


        self.botoes_barra_propriedade_forcas(set, confirmar, cancelar)