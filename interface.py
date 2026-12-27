import numpy as np
from application.analise import SessaoAnalise
from application.relatorio import gerar_txt
from model.estrutura import ModeloEstrutural
from utils.estado_editor import EstadoEditor
from utils.recursos_ui import RecursosUI
import os
from tkinter import Button, CENTER, Label, Frame, Entry, Toplevel, Checkbutton
from tkinter import messagebox
from matplotlib.lines import Line2D
# from PIL import Image,ImageTk

#Módulos criados para analise estrutural
from utils.grid import Grid
from utils.criarElem import CriarElem
from utils.f_linear import Carga_Linear
from utils.f_aplicada import Forca_Aplicada
from utils.prop_elem import Prop_Elemento
from utils.prop_secao import Prop_Secao
from utils.prop_apoio import Prop_Apoio
from utils.f_uniforme import Carga_Uniforme
from utils.settings import *
from utils.back_next import BackNext
from utils.secao import SecaoAnalise
from utils.print import Print_Resultado
from utils.menubar import Menubar
from modules.diagrama.diagrama_esforcos import DiagramaEsforcos

class FrameStructure(
                     RecursosUI,
                     Grid,
                     CriarElem,
                     Forca_Aplicada,
                     Carga_Uniforme, 
                     Carga_Linear, 
                     Prop_Elemento, 
                     Prop_Secao,
                     Prop_Apoio,
                     BackNext,
                     SecaoAnalise,
                     Menubar,
                     DiagramaEsforcos
                     ):
    def __init__(self, root):
        super().__init__()
        
        self.root  =  root

        self.modelo = ModeloEstrutural()
        self.editor = EstadoEditor(self.root)
        self.analise = SessaoAnalise()

        self.configure_root()
        self.janela_grafica()
        self.frames()
        self.widget()
        self.mpl_connect_events()
        self.estilo_cursor('crosshair')

    def configure_root(self):
        
        # Paleta visual consistente
        self.ui = {
                    "navy": "#142B4A", "blue": "#2463A6", "accent": "#2F80C9",
                    "bg": "#EEF2F6", "panel": "#FFFFFF", "text": "#243447",
                    "muted": "#718096", "border": "#D8E0E8", "green": "#16856B"
                }
        self.root.configure(bg=self.ui["bg"])
        self.root.option_add("*Font", "{Segoe UI} 9")

#-------------------------MÉTODOS DE INTERAÇÃO COM O GRÁFICO----------------------------------#
    def mpl_connect_events(self):
        self.fig.canvas.mpl_connect('motion_notify_event', self.move_mouse)
        self.canvas.mpl_connect('scroll_event', self.zoom)
        self.fig.canvas.mpl_connect('button_press_event', self.on_press)
        self.fig.canvas.mpl_connect('motion_notify_event', self.on_motion)
        self.fig.canvas.mpl_connect('button_release_event', self.on_release)
#-------------------------FRAMES DA INTERFACE----------------------------------#
    def frames(self):
        # Painel lateral de ferramentas
        self.sidebar = Frame(self.root, bg=self.ui["panel"], highlightthickness=1,
                                     highlightbackground=self.ui["border"])
        self.sidebar.place(relx=.002, rely=.01, relwidth=.15, relheight=.98)

        self.barra_inferior = Frame(self.root, bg="#E3EAF1", highlightthickness=1,
                                            highlightbackground=self.ui["border"])
        self.barra_inferior.place(relx=0, rely=1, anchor="sw", relwidth=1, height=34)

#-------------------------WIDGETS DA INTERFACE----------------------------------#
    def widget(self):
        """Monta a interface principal mantendo os comandos e módulos ligados."""
        
        # Menu nativo continua disponível para os comandos avançados
        self.exibir_menus()

        def section_title(text):
            Label(self.sidebar, text=text.upper(), bg=self.ui["panel"], fg=self.ui["muted"],
                  font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=14, pady=(13, 5))
            
        def tool_button(text, command, accent = False, cor_bg = '', state = True):
            color_bg = self.ui["muted"] if accent else "#F4F7FA"
            color = color_bg if cor_bg == '' else cor_bg
            state_ = 'normal' if state  else 'disabled'
            fg = "white" if accent else self.ui["text"]
            b = Button(self.sidebar, text=text, command=command, anchor="center", padx=12, bg=color, fg=fg, activebackground=self.ui["accent"], activeforeground="white", relief="flat", bd=0,
            font=("Segoe UI", 9, "bold" if accent else "normal"), cursor="hand2", state = state_)
            b.pack(fill="x", padx=10, pady=2, ipady=6)
            return b
        
        section_title("Estrutura")
        self.bt_desenho = tool_button("Desenhar elemento", self.desenho, True)
        tool_button("Apoios", self.set_apoios)
        tool_button("Força nodal", self.set_forca_aplicada_no)
        tool_button("Carga distribuída", self.set_carga_uniforme)
        tool_button("Carga linear", self.set_carga_linear)

        section_title("Propriedades")
        tool_button("Material", self.aplicar_prop_elemento)
        tool_button("Geometria", self.aplicar_prop_secao)

        section_title("Análise")
        self.bt_run = tool_button("Executar", self.run, True, self.ui['blue'])
        self.bt_analise_tensoes = tool_button("Análise de tensões", self.selecionar_ponto, state = False)
        # tool_button("Diagramas de esforços", lambda: self.diagramas("M"))

        section_title("Visualização")
        # tool_button("Ajustar Grid", self.ajuste_grid)
        tool_button("Escala dos diagramas", self.popup_escala_diagramas)

        # LABEL DAS COORDENADAS
        self.lb_coordenadas = Label(self.barra_inferior, text = f"Coordenadas: ( -- , -- )",
                                    bg="#E3EAF1", fg=self.ui["text"], font=("Segoe UI", 9), anchor='w', width=100)
        self.lb_coordenadas.place(relx = .001, rely = .5, anchor='w')

        #CKECKBUTTON DO GRID
        self.check_grid = Checkbutton(self.barra_inferior, text = 'Grid', onvalue = True, offvalue = False,variable = self.editor.grid_ativado, bg="#E3EAF1", anchor='w', command = self.grid, fg=self.ui["text"], font=("Segoe UI", 9), cursor = 'hand2')
        self.check_grid.place(relx = .7, rely = .5, anchor='w')
        
        #CKECKBUTTON DO SNAP
        self.check_snap = Checkbutton(self.barra_inferior, text = 'Snap', onvalue = True, offvalue = False,variable = self.editor.snap_ativado, bg = "#E3EAF1", anchor='w', command = self.snap, fg=self.ui["text"], font=("Segoe UI", 9), cursor = 'hand2', state='disabled')
        self.check_snap.place(relx = .75, rely = .5, anchor='w')

        self.ajuste_grid()

        # Atalhos de teclado preservados
        self.root.bind('<b>', self.retorno_desenho)
        self.root.bind('<B>', self.retorno_desenho)
        self.root.bind('<s>', self.retorno_snap)
        self.root.bind('<S>', self.retorno_snap)
        self.root.bind('<g>', self.retorno_grid)
        self.root.bind('<G>', self.retorno_grid)
        self.root.bind('<Key>', self.cancelar_acao)
        # self.root.bind_all('<Control-z>', lambda e: self.desfazer_estado())
        self.root.bind_all('<Control-y>', lambda e: self.voltar_estrutura)
#--------------------------------------------------------------------------------------------------------------------------------------------------
    def gerarResultado(self):
        if self.analise.resultado_atual(self.modelo) is None:
            messagebox.showinfo('Gerar resultado','Sem dados de análise.')
            return
        #Criar um popup para solicitar o nome do arquivo
        self.popup = Toplevel(self.root)
        caminho_icon_frame = os.path.join(os.path.dirname(__file__),'assets','icon', 'icon_frame.ico')
        self.popup.iconbitmap(caminho_icon_frame)
        self.popup.title('Salvar Resultado')
        self.popup.geometry('200x150')
        self.popup.resizable(False, False)

        self.lb_arquivo = Label(self.popup, text = 'Nome do arquivo:')
        self.lb_arquivo.place(relx = .5, rely = .3, anchor = CENTER)

        self.entry_arquivo = Entry(self.popup)
        self.entry_arquivo.place(relx = .5, rely = .5, anchor = CENTER)
 
        self.bt_salvar = Button(self.popup, text = 'Gerar', command = lambda: self.salvar_resultado(self.entry_arquivo.get()))
        self.bt_salvar.place(relx = .5, rely = .7, anchor = CENTER)

    def salvar_resultado(self, nome_arquivo):
        if nome_arquivo == '':
            # print(nome_arquivo)
            messagebox.showinfo(title = 'Warning', message = 'Preencha o nome do arquivo', icon = 'warning')
        else:
            # print(nome_arquivo)
            Print_Resultado().geraResultado(nome_arquivo, self.analise.resultado_atual(self.modelo))
            
    def cancelar_acao(self, event):
        if event.keysym == 'Escape':
            #Cancelando a ação de desenho
            # if self.editor.elemento_ativado:
            #     self.desativar_desenho()
            #Cancelando a ação de desenho de elementos
            if self.editor.linha_temporaria:
                    self.editor.linha_temporaria.remove()
                    self.editor.linha_temporaria  =  None
            
            if self.editor.ponto_inicial:
                self.editor.ponto_inicial  =  None
            

            for elem in self.modelo.elem.elem.values():
                self.editor.ponto_elem.extend(elem)
            
            for pos in self.editor.ponto_elem:
                if self.editor.ponto_elem.count(pos) > 1:
                    ind = self.editor.ponto_elem.index(pos)
                    self.editor.ponto_elem.pop(ind)

            for pos_no in self.modelo.no.pos.keys():
                if pos_no not in self.editor.ponto_elem:
                    self.editor.ponto_cancelado.append(pos_no)
        
            #--------------------Nó-------------------#

            if len(self.editor.ponto_elem) != len(self.modelo.no.CoordNo):
                #Deletando os nós do último elemento inserido
                self.modelo.no.CoordNo.pop(-1)
                        
                #Deletando as restrições do último elemento inserido
                intervalo = 3
                for indice in range(intervalo):
                    self.modelo.no.restricao.pop(-1)

                #Deletando as posições do nó cancelado
                for ponto in self.editor.ponto_cancelado:
                    self.modelo.no.pos.pop(ponto)

                # Deletando as forças do último elemento inserido
                for indice in range(intervalo):
                    self.modelo.no.forca_no.pop(-1)

                # Deletando as forças globais estimadas do último elemento inserido
                for indice in range(intervalo):
                    self.modelo.no.vetor_forca_global_est.pop(-1)
                        
                # Deletando as cargas totais do último elemento inserido
                for indice in range(intervalo):
                    self.modelo.no.carga_total.pop(-1)

                # Deletando as reações do último elemento inserido
                for indice in range(intervalo):
                    self.modelo.no.reacoes_apoio.pop(-1)
                        
                # Deletando os deslocamentos do último elemento inserido
                for indice in range(intervalo):
                    self.modelo.no.deslocamento.pop(-1)

                self.modelo.no.n_no -= 1
                
                self.editor.ponto_elem.clear()
                self.editor.ponto_cancelado.clear()

            else:
                
                self.editor.ponto_elem.clear()
                self.editor.ponto_cancelado.clear()
   
            self.canvas.draw()
            
        return

    def move_mouse(self, event):
        x, y  =  event.xdata, event.ydata
        if x is not None and y is not None:
            self.lb_coordenadas.configure(text =  f'Coordenadas: ({x:.2f} , {y:.2f})')

    
    def retorno_desenho(self, event):
        if event.keysym  ==  'b' or event.keysym  ==  'B':
            if not self.editor.elemento_ativado:
                self.ativar_desenho()
            else:
                self.desativar_desenho()

    def retorno_grid(self, event):
        if event.keysym  ==  'g' or event.keysym  ==  'G':
            if not self.editor.grid_ativado:
                self.check_grid.select()
                self.ativar_grid()
            else:
                self.check_grid.deselect()
                self.desativar_grid()

    def retorno_snap(self, event):
        if event.keysym  ==  's' or event.keysym  ==  'S':
            if self.editor.grid_ativado and not self.editor.snap_ativado:
                self.ativar_snap()
            elif self.editor.snap_ativado:
                self.desativar_snap()
            else:
                pass
    

    def ativar_desenho(self):
        self.bt_desenho['bg'] = self.ui['blue']        
        self.editor.elemento_ativado  =  not self.editor.elemento_ativado
        #Conectando eventos de clique e movimento do mouse no gráfico
        self.inserir_elem  =  self.fig.canvas.mpl_connect("button_press_event", self.inserir_elemento)
        self.movimento  =  self.fig.canvas.mpl_connect("motion_notify_event", self.no_movimento)
    

    def desativar_desenho(self):
        self.bt_desenho['bg'] = self.ui['muted']
        self.editor.elemento_ativado  =  not self.editor.elemento_ativado
        self.fig.canvas.mpl_disconnect(self.inserir_elem)
        self.fig.canvas.mpl_disconnect(self.movimento)


    def desenho(self):
        if not self.editor.elemento_ativado:
            self.ativar_desenho()
        else:
            self.desativar_desenho()
    
    def inserir_no(self):
        '''Retorna o ponto inserido'''
        for pos, coord in self.modelo.no.pos.items():
            ponto_  =  self.ax.scatter(coord[0], coord[1], color = '#0000FF', marker = 'o', s = 10, picker = True)


    def no_text(self):
        for pos, text_info in self.editor.texto_n_no.items():
            text_info.remove()

        for pos, coord in self.modelo.no.pos.items():
            self.editor.texto_n_no[pos]  =  self.ax.text(coord[0], coord[1], f'{pos}', fontsize  =  10, color  =  "#0A4C1E")

        self.canvas.draw()


    def informar_n_no(self):
        '''Retorna a numeração do ponto, na ordem inserida'''

        if self.modelo.no.CoordNo == []:
            messagebox.showerror("Erro", "Nenhum elemento foi inserido")
        
        else:

            try:
                self.menu_n_no.entryconfig('Habilitar', label  =  'Desabilitar')
                self.no_text()

            except:
                self.menu_n_no.entryconfig('Desabilitar', label  =  'Habilitar')

                for pos, text_info in self.editor.texto_n_no.items():
                    text_info.remove()

                self.editor.texto_n_no.clear()

                self.canvas.draw()


    def elemento_text(self):
        for pos, text_info in self.editor.texto_n_elem.items():
            text_info.remove()

        for n_elem, coord_elem in self.modelo.elem.coord_elem.items():
            ponto_medio  =  [(coord_elem[0] + coord_elem[1]) / 2, (coord_elem[2] + coord_elem[3]) / 2]

            self.editor.texto_n_elem[n_elem]  =  self.ax.text(ponto_medio[0], ponto_medio[1], f'{n_elem}', fontsize = 10, color = '#0000FF')

        self.canvas.draw()


    def informar_n_elemento(self):
        '''Retorna a numeração do elemento, na ordem inserida'''
        if self.modelo.no.CoordNo  ==  []:
            messagebox.showerror("Erro", "Nenhum elemento foi inserido")
        
        else:

            try:
                self.menu_n_elem.entryconfig('Habilitar', label  =  'Desabilitar')
                self.elemento_text()

            except:
                self.menu_n_elem.entryconfig('Desabilitar', label  =  'Habilitar')

                for pos, text_info in self.editor.texto_n_elem.items():
                    text_info.remove()

                self.editor.texto_n_elem.clear()

                self.canvas.draw()

 
    def selecao(self):
        self.id = self.fig.canvas.mpl_connect("pick_event", self.selecionar_elementos)
        self.canvas.mpl_connect('button_press_event', self.cancelar_selecao_elemento)

    def cancelar_selecao_elemento(self, event):
            if event.button  ==  3:
                self.fig.canvas.mpl_disconnect(self.id)

    def selecionar_elementos(self, event):
        elemento  =  event.artist
        if elemento in self.editor.elementos.values() or elemento in self.editor.artistas_esforcos.values():
            id  =  list(self.editor.elementos.values()).index(elemento) + 1
            if id not in self.editor.id_elemento:
                self.editor.id_elemento.append(id)
                elemento.set_color("blue") #marca o elemento
    
    def desativar_selecao_elemento(self):
        for id_elem in self.editor.id_elemento:
            self.editor.elementos[id_elem].set_color('red')

        self.editor.id_elemento.clear()
        self.canvas.draw_idle()

    def cancelar_selecao_nos(self, event):
        if event.button  ==  3:
            self.fig.canvas.mpl_disconnect(self.editor.id_n)


    def resetar_selecao_elemento(self):
        if self.editor.id_elemento:
            self.editor.id_elemento.clear()


    def resetar_selecao_no(self):
        if self.editor.id_no:
            self.editor.id_no.clear()

    def resetar_elem(self):
        if self.editor.elemento_ativado:
            self.desativar_desenho()
        if self.editor.grid_ativado:
            self.desativar_grid()
        if self.editor.snap_ativado:
            self.desativar_snap()

        self.modelo = ModeloEstrutural()
        self.editor = EstadoEditor()
        self.analise = SessaoAnalise()
        self.menu.entryconfig('Diagramas', state='disabled')
        self.menu.entryconfig('Análise', state='disabled')
        self.resetar_grafico()
        self.canvas.draw()

    def run(self):
        if not self.modelo.no.CoordNo:
            messagebox.showinfo("Execução", "Insira uma estrutura.")
            return
        try:
            resultado = self.analise.calcular(self.modelo)
            gerar_txt(resultado)
            Print_Resultado().geraResultado(resultado=resultado)
        except (ValueError, OSError) as erro:
            messagebox.showerror("Erro na análise", str(erro))
            return
        self.menu.entryconfig('Diagramas', state='active')
        

    def ajustar_escala(self, event):
        # Os fatores são editáveis no diálogo "Escala > Definir fatores".
        if event in ("N", "V", "M"):
            self.popup_escala_diagramas()
            return
        try:
            fator = float(str(event).replace(',', '.'))
            if not np.isfinite(fator) or fator <= 0:
                raise ValueError
        except (TypeError, ValueError):
            messagebox.showerror("Escala", "Informe um fator numérico, finito e positivo.")
            return
        self.editor.sfacN=self.editor.sfacV=self.editor.sfacM=fator
        self.canvas.draw_idle()

    def diagramas(self,event):

        resultado = self.analise.resultado_atual(self.modelo)

        if resultado is None:
            messagebox.showerror("Erro", "Nenhum resultado foi gerado. Execute o cálculo de esforços internos primeiro.")
            return

        self.ax.clear()

        #Desabilitar números nos eixos
        self.ax.xaxis.set_ticklabels([])
        self.ax.yaxis.set_ticklabels([])
        
        self.estilo_cursor('crosshair')

        # self.editor.diagrama_atual = event

        if event == 'N':
            self.esforcos_internos(self.modelo, resultado, event, self.ax)
        elif event == 'V':
            self.esforcos_internos(self.modelo, resultado, event, self.ax)
        elif event == 'M':
            self.menu.entryconfig('Análise', state='normal')
            self.bt_analise_tensoes['state'] = 'normal'
            self.esforcos_internos(self.modelo, resultado, event, self.ax)

        self.canvas.draw_idle()
        
    def get_ponto_apoio(self, event):

        if isinstance(event.artist, Line2D):
            ponto = event.artist
            xdata = ponto.get_xdata()
            ydata = ponto.get_ydata()
            ind = event.ind
            print(ind)
            x , y = xdata[ind], ydata[ind]
            if [x, y] in self.modelo.no.CoordNo:
                id  =  self.modelo.no.CoordNo.index([x, y]) + 1
                print(f'Nó selecionado: {id}')

    def get_ponto_elemento(self, event):

        if isinstance(event.artist, Line2D):
            ponto = event.artist
            xdata = ponto.get_xdata()
            ydata = ponto.get_ydata()
            ind = event.ind
            print(ind)
            x , y = xdata[ind], ydata[ind]
            if [x, y] in self.modelo.no.CoordNo:
                id  =  self.modelo.no.CoordNo.index([x, y]) + 1
                print(f'Nó selecionado: {id}')
      

    def fechar_com_seguranca(self):
        #Mensagem de confirmação
        if messagebox.askokcancel("Sair", "Você tem certeza que deseja sair?"):
            if os.path.exists('reacoes.txt') and os.path.exists('desloc.txt'):
                os.remove('reacoes.txt')
                os.remove('desloc.txt')
            try:
                self.canvas.get_tk_widget().quit()
            except:
                pass

            self.root.quit()