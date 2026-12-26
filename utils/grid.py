from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from tkinter import Toplevel, Label, Entry, Button, CENTER, StringVar
from matplotlib.ticker import MultipleLocator

class Grid:
    def __init__(self):
        pass

#-------------------------JANELA GRÁFICA USANDO MATLIBPLOT----------------------------------#
    def janela_grafica(self):
        # Criando a figura do Matplotlib
        self.fig, self.ax = plt.subplots(figsize = (12, 6), dpi = 100)

        # Configurando o canvas do Matplotlib no CustomTkinter
        self.canvas = FigureCanvasTkAgg(self.fig, master = self.root)
        # Reserva espaço para a barra superior, painel de ferramentas e status.
        self.canvas.get_tk_widget().place(relx=.155, rely=.01, relwidth=.84, relheight=.95)

        self.fig.subplots_adjust(left = .035, right = .99, bottom = .035, top = .97)
        self.ax.set_xlim(self.editor.limExIn, self.editor.limExFi)
        self.ax.set_ylim(self.editor.limEyIn, self.editor.limEyFi)

        self.ax.axhline(y = 0, color = "#F70808", linewidth = .8)
        self.ax.axvline(x = 0, color = "#FF001E", linewidth = .8)

        # Forçar os ticks a aparecerem em todas as unidades inteiras
        self.set_major_locator_x  =  self.ax.xaxis.set_major_locator(MultipleLocator(self.editor.localizador_mult_x))
        self.set_major_locator_y  =  self.ax.yaxis.set_major_locator(MultipleLocator(self.editor.localizador_mult_y))

        #Desabilitar números nos eixos
        self.ax.xaxis.set_ticklabels([])
        self.ax.yaxis.set_ticklabels([])

        #Desabilitar minor ticks
        self.ax.tick_params(which = 'minor', length = 0)

        #Desabilitar major ticks
        self.ax.tick_params(which = 'major', length = 0)

        self.estilo_cursor('crosshair')
    

    def estilo_cursor(self, estilo):
        '''
        "arrow" - Setinha normal 
        "circle" - Círculo
        "clock" - Relógio (esperando)
        "cross" - Cruz fina
        "crosshair" - Cruz tipo mira
        "dotbox" - Caixa pontilhada
        "exchange" - Setas cruzadas
        "fleur" - Quatro setas (mover)
        "heart" - Coração 
        "man" - Bonequinho
        "mouse" - Ícone de mouse
        "pirate" - Caveira
        "plus" - Sinal de mais
        "shuttle" - Nave (antigo)
        "sizing" - Setas para redimensionar
        "spider" - Aranha
        "spraycan" - Spray
        "star" - Estrela
        "target" - Alvo
        "tcross" - Cruz grossa
        "trek" - Trekker (?)
        "watch" - Relógio (espera)
        '''
        
        self.canvas.get_tk_widget().config(cursor  =  estilo)


    def snap_to_grid(self, x, y):

        grid_size_x  =  self.editor.localizador_mult_x
        grid_size_y  =  self.editor.localizador_mult_y

        snapped_x  =  round(x / grid_size_x) * grid_size_x
        snapped_y  =  round(y / grid_size_y) * grid_size_y

        return snapped_x, snapped_y


    def ativar_snap(self):
        # self.menu.entryconfig('Snap: OFF', label = 'Snap: ON')
        self.editor.snap_ativado  =  not self.editor.snap_ativado


    def desativar_snap(self):
        # self.menu.entryconfig('Snap: ON', label = 'Snap: OFF')
        self.editor.snap_ativado  =  not self.editor.snap_ativado


    def snap(self):
        if not self.editor.snap_ativado:
            self.ativar_snap()
        else:
            self.desativar_snap()


    def ativar_grid(self):
        
        self.editor.grid_ativado  =  not self.editor.grid_ativado
        
        # Mostrar a grade principal
        self.ax.grid(self.editor.grid_ativado, which = 'major', color = '#C0C0C0', linestyle = 'dotted', linewidth =  1)
        
        # Mostrar a grade secundária
        self.ax.grid(self.editor.grid_ativado, which = 'minor', color = "#C0C0C0", linestyle = 'dotted', linewidth =  1)

        self.canvas.draw_idle()


    def desativar_grid(self):

        self.editor.grid_ativado  =  not self.editor.grid_ativado

        # Mostrar a grade principal
        self.ax.grid(self.editor.grid_ativado, which = 'major')

        #Desabilitar grid secundário
        self.ax.grid(self.editor.grid_ativado, which = 'minor')
    
        #Desabilitar snap e ajuste grid
        if self.editor.snap_ativado:
            self.desativar_snap()

        # self.bt_grid_ajuste['state'] = 'disabled'

        self.canvas.draw_idle()


    def grid(self):
        if not self.editor.grid_ativado:
            self.ativar_grid()
        else:
            self.desativar_grid()


    def ajuste_grid(self):

        if self.editor.janela_ajuste_grid is None or not self.editor.janela_ajuste_grid.winfo_exists():

            self.editor.janela_ajuste_grid = Toplevel(self.root)
            self.editor.janela_ajuste_grid.title('Ajuste grid')
            self.editor.janela_ajuste_grid.geometry('200x200')
            self.editor.janela_ajuste_grid.resizable(False,False)
            self.editor.janela_ajuste_grid.grab_set()
            self.editor.janela_ajuste_grid.focus_set()

            self.lb_ajuste_x = Label(self.editor.janela_ajuste_grid, text = 'X:')
            self.lb_ajuste_x.place(relx = .15, rely = .1)
            
            # variable_x = StringVar(self.root, self.editor.localizador_mult_x)
            self.entry_ajuste_x = Entry(self.editor.janela_ajuste_grid,
                                          #show=f'{self.editor.localizador_mult_x}m'
                                          #textvariable =  f'{self.editor.localizador_mult_x}m'
                                          )
            self.entry_ajuste_x.place(relx = .25, rely = .1, relwidth = .5)

            self.lb_ajuste_y = Label(self.editor.janela_ajuste_grid, text = 'Y:')
            self.lb_ajuste_y.place(relx = .15, rely = .4)
            
            self.entry_ajuste_y = Entry(self.editor.janela_ajuste_grid, 
                                        #   textvariable = f'{self.editor.localizador_mult_y}m'
                                        )
            self.entry_ajuste_y.place(relx = .25, rely = .4, relwidth = .5)

            def get_ajustes():
                self.editor.localizador_mult_x = float(self.entry_ajuste_x.get()) if self.entry_ajuste_x.get() != '' else self.editor.localizador_mult_x
                
                self.editor.localizador_mult_y = float(self.entry_ajuste_y.get()) if self.entry_ajuste_y.get() != '' else self.editor.localizador_mult_y

                self.set_major_locator_x = self.ax.xaxis.set_major_locator(MultipleLocator(self.editor.localizador_mult_x))
                
                self.set_major_locator_y = self.ax.yaxis.set_major_locator(MultipleLocator(self.editor.localizador_mult_y))

                if self.editor.janela_ajuste_grid !=  None:
                    self.editor.janela_ajuste_grid.destroy()

            self.bt_ok = Button(self.editor.janela_ajuste_grid, text = 'Ok', command =  get_ajustes, anchor =  CENTER)
            self.bt_ok.place(relx  = .5, rely  = .65)
        
        else:
            
            self.editor.janela_ajuste_grid.grab_set()
            self.editor.janela_ajuste_grid.focus_set()
        
        self.canvas.draw()

    def zoom(self, event):
        try:
            escala_base = .8

            xlim_atual = self.ax.get_xlim()
            ylim_atual = self.ax.get_ylim()

            xdata = event.xdata
            ydata = event.ydata

            fator_escala = escala_base if event.button  ==  'up' else 1 / escala_base

            nova_largura = (xlim_atual[1] - xlim_atual[0]) * fator_escala
            nova_altura = (ylim_atual[1] - ylim_atual[0]) * fator_escala
            relx = (xlim_atual[1] - xdata) / (xlim_atual[1] - xlim_atual[0])
            rely = (ylim_atual[1] - ydata) / (ylim_atual[1] - ylim_atual[0])

            self.ax.set_xlim([xdata - nova_largura * (1 - relx), xdata + nova_largura * relx])
            self.ax.set_ylim([ydata - nova_altura * (1 - rely), ydata + nova_altura * rely])
        except:
            return
        
        self.fig.canvas.draw()


    def on_press(self,event):
        if event.inaxes:
            if event.button  ==  2:
                self.editor.press['x'], self.editor.press['y']  =  event.xdata, event.ydata

    def on_motion(self,event):
        if 'x' in self.editor.press and event.inaxes:
            dx  =  self.editor.press['x'] - event.xdata
            dy  =  self.editor.press['y'] - event.ydata

            x0, x1  =  self.ax.get_xlim()
            y0, y1  =  self.ax.get_ylim()
            self.ax.set_xlim(x0 + dx, x1 + dx)
            self.ax.set_ylim(y0 + dy, y1 + dy)

            self.estilo_cursor('fleur')

            self.fig.canvas.draw_idle()


    def on_release(self,event):
        try:
            self.estilo_cursor('crosshair')
            self.editor.press.clear()
            self.fig.canvas.draw_idle()
        except:
            pass

    def resetar_grafico(self):
        self.ax.clear()
        #Limite dos eixos X e Y
        self.ax.set_xlim(self.editor.limExIn, self.editor.limExFi)
        self.ax.set_ylim(self.editor.limEyIn, self.editor.limEyFi)
        #Linhas de referência princial
        self.ax.axhline(y = 0, color = "#F70808", linewidth = .8)
        self.ax.axvline(x = 0, color = "#FF001E", linewidth = .8)
        # Forçar os ticks a aparecerem em todas as unidades inteiras
        self.set_major_locator_x  =  self.ax.xaxis.set_major_locator(MultipleLocator(self.editor.localizador_mult_x))
        self.set_major_locator_y  =  self.ax.yaxis.set_major_locator(MultipleLocator(self.editor.localizador_mult_y))
        #Desabilitar números nos eixos
        self.ax.xaxis.set_ticklabels([])
        self.ax.yaxis.set_ticklabels([])
        #Desabilitar minor ticks
        self.ax.tick_params(which = 'minor', length = 0)
        #Desabilitar major ticks
        self.ax.tick_params(which = 'major', length = 0)