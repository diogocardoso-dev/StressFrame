from tkinter import Menu
from utils.settings import *

class Menubar():
    def __init__(self):
        pass

    def exibir_menus(self):
        # Adicionando menu
        self.menu  =  Menu(self.root, tearoff  =  0, activebackground = cor_activebackground, activeforeground = cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font = fonte_texto, foreground= cor_letra_menu,type='menubar',)

        #Adicionar menu file
        self.menu_file = Menu(self.menu, tearoff  =  0, activebackground = cor_activebackground, activeforeground = cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font = fonte_texto, relief  =  'sunken')
        self.menu_file.add_command(label =  'Resetar',  command =  self.resetar_elem)
        self.menu_file.add_command(label='Salvar estrutura (JSON)', command=self.salvar_estrutura_json)
        self.menu_file.add_command(label='Abrir estrutura (JSON)', command=self.abrir_estrutura_json)
        self.menu_file.add_command(label =  'Gerar resultados', command =  self.gerarResultado)
        self.menu_file.add_command(label =  'Quit', command =  lambda :self.root.quit())
        self.menu.add_cascade(label =  'File', menu =  self.menu_file)

        #Menu View
        self.menu_view  =  Menu(self.menu, tearoff  =  0, activebackground = cor_activebackground, activeforeground = cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font = fonte_texto, relief  =  'raised')
        self.menu.add_cascade(label =  'View', menu  =  self.menu_view)

        self.menu_n_elem  =  Menu(self.menu, tearoff  =  0, activebackground  =  cor_activebackground, activeforeground  =  cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font  =  fonte_texto, relief  =  'raised' )
        self.menu_n_elem.add_command(label =  'Habilitar', command  =  self.informar_n_elemento)
        self.menu_view.add_cascade(label =  'Número do elemento', menu  =  self.menu_n_elem)

        self.menu_n_no  =  Menu(self.menu, tearoff  =  0, activebackground  =  cor_activebackground, activeforeground  =  cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font  =  fonte_texto, relief  =  'raised')
        self.menu_n_no.add_command(label  =  'Habilitar', command  =  self.informar_n_no)
        self.menu_view.add_cascade(label  =  'Número do nó', menu  =  self.menu_n_no)

        # #Adicionar menu de apoio
        # self.menu_apoio = Menu(self.menu, tearoff  =  0, activebackground = cor_activebackground, activeforeground = cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font = fonte_texto, relief  =  'flat')
        # self.menu_apoio.add_command(label = 'Rolete hoz.', command= lambda: self.set_apoios('Movel_x'))
        # self.menu_apoio.add_command(label = 'Rolete vert.', command= lambda: self.set_apoios('Movel_y'))
        # self.menu_apoio.add_command(label = 'Pino', command= lambda: self.set_apoios('Pino'))
        # self.menu_apoio.add_command(label = 'Engaste', command= lambda: self.set_apoios('Engaste'))
        # self.menu.add_cascade(label = 'Apoio', menu = self.menu_apoio)

        #Adicionar menu de apoio
        
        # self.menu.add_command(label = 'Apoio', command = lambda: self.set_apoios('Apoio'))

        # #Adicionar menu força
        # self.menu_forca  =  Menu(self.menu, tearoff  =  0, activebackground = cor_activebackground, activeforeground = cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font = fonte_texto, relief  =  'flat')
        # self.menu.add_cascade(label = 'Força', menu = self.menu_forca)

        # #Força aplicada
        # self.menu_forca.add_command(label = 'Aplicada', command= lambda: self.set_forca_aplicada_no('Aplicada'))
        
        # #Carga distribuída uniforme e linear
        # self.menu_carga_dist = Menu(self.menu, tearoff = 0, activebackground = cor_activebackground, activeforeground = cor_activeforeground, bg = cor_bg, fg = cor_fg, font = fonte_texto, relief = 'flat')
        # self.menu_carga_dist.add_command(label = 'Uniforme', command= lambda: self.set_carga_uniforme('Uniforme'))
        # self.menu_carga_dist.add_command(label = 'Linear', command= lambda: self.set_carga_linear('Linear'))
        # self.menu_forca.add_cascade(label = 'Distribuída', menu = self.menu_carga_dist)
        

        # # Menu de propriedades
        # self.menu_prop  =  Menu(self.menu, tearoff  =  0, activebackground  =  cor_activebackground, activeforeground  =  cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font  =  fonte_texto, relief  =  'flat')
        # self.menu.add_cascade(label = 'Prop. Elemento', menu = self.menu_prop)
        
        # #Adicionar menu de propriedades do elemento
        # self.menu_prop_elem  =  Menu(self.menu, tearoff  =  0, activebackground  =  cor_activebackground, activeforeground  =  cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font  =  fonte_texto, relief  =  'flat')
        # self.menu_prop_elem.add_command(label = 'Concreto', command = lambda: self.aplicar_prop_elemento('Concreto'))
        # self.menu_prop_elem.add_command(label = 'Aço', command = lambda: self.aplicar_prop_elemento('Aço'))
        # self.menu_prop_elem.add_command(label = 'Genérico', command = lambda: self.aplicar_prop_elemento('Genérico'))
        # self.menu_prop.add_cascade(label = 'Prop. do Material', menu =  self.menu_prop_elem)

        # #Adicionar menu de propriedades da seção
        # self.menu_prop_secao  =  Menu(self.menu, tearoff  =  0, activebackground  =  cor_activebackground, activeforeground  =  cor_activeforeground, bg  =  cor_bg, fg = cor_fg, font  =  fonte_texto, relief  =  'flat')
        # self.menu_prop_secao.add_command(label = 'Retangular', command = lambda: self.aplicar_prop_secao('Retangular'))
        # self.menu_prop_secao.add_command(label = 'Circular', command = lambda: self.aplicar_prop_secao('Circular'))
        # self.menu_prop_secao.add_command(label = 'Genérico', command =  lambda : self.aplicar_prop_secao('Genérico'))
        # self.menu_prop.add_cascade(label = 'Prop. da Seção', menu = self.menu_prop_secao)

        # #Adicionar menu snap
        # self.menu.add_command(label = 'Snap: OFF', command = self.snap, state = 'disabled')
        
        # #Adicionar menu de grid
        # self.menu.add_command(label = 'Grid: OFF', command =  self.grid)

        # #Adicionar menu de desenho de elementos
        # self.menu.add_command(label = 'Elemento: OFF', command =  self.desenho)

        # #Adicionar menu de run
        # self.menu.add_command(label = 'Run', command =  lambda: self.run('Executar'))
        
        
        #Adicionar menu de diagramas
        # self.menu.add_command(label =  'Diagramas',command= lambda: self.diagramas('Diagramas'), state = 'disabled')

        #Diagramas de esforços
        self.menu_diagrama = Menu(self.menu, tearoff=0, activebackground=cor_activebackground, activeforeground=cor_activeforeground, bg = cor_bg, font=fonte_texto, relief='flat')
        self.menu_diagrama.add_command(label='Normal', command=lambda:self.diagramas('N'))
        self.menu_diagrama.add_command(label='Cortante', command=lambda:self.diagramas('V'))
        self.menu_diagrama.add_command(label='Momento', command=lambda:self.diagramas('M'))
        self.menu.add_cascade(label='Diagramas', menu=self.menu_diagrama, state='disabled')

        #Análise de tensões
        self.menu.add_command(label='Análise', command=self.selecionar_ponto, state='disabled')
        
        #Adicionar menu de retorno
        self.menu.add_command(label = '<--', command =self.voltar_elemento, font = ( 'Arial', 10 ,'bold'))
        self.menu.add_command(label='-->', command=self.voltar_estrutura)

        # #Menu de escala dos diagramas
        # self.menu_escala = Menu(self.menu, tearoff=0, activebackground=cor_activebackground, activeforeground=cor_activeforeground, bg = cor_bg, font=fonte_texto, relief='flat')
        # self.menu_escala.add_command(label='Normal', command=lambda:self.ajustar_escala('N'))
        # self.menu_escala.add_command(label='Cortante', command=lambda:self.ajustar_escala('V'))
        # self.menu_escala.add_command(label='Momento', command=lambda:self.ajustar_escala('M'))
        # self.menu_escala.add_separator()
        # self.menu_escala.add_command(label='Definir fatores...', command=self.popup_escala_diagramas)
        # self.menu.add_cascade(label='Escala', menu=self.menu_escala)

        # self.menu.add_command(label='Valores das reações: ON', command=self.alternar_valores_reacoes)


        self.root.config(menu = self.menu)

    def new_file(self):
        print("New file created.")

    def open_file(self):
        print("Open file dialog.")

    def undo_action(self):
        print("Undo action performed.")

    def redo_action(self):
        print("Redo action performed.")