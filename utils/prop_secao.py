from tkinter import Label, Entry, CENTER, Frame, Button, Canvas
from tkinter import END, messagebox
from tkinter import ttk
from tkinter import StringVar, OptionMenu
from utils.settings import *
from modules.recursos_avancados import SectionCatalog
import math


class Prop_Secao:


    def barra_de_propriedade_secao(self):
        self.editor.confirmacao = not self.editor.confirmacao
        self.barra_prop_secao =  Frame(self.root)
        self.barra_prop_secao.place(relx = .85, rely = 0,  relwidth = .15, relheight = 1)

        self.editor.barra_prop = self.barra_prop_secao

        self.label_nome_barra_secao = Label(self.barra_prop_secao,
                                               text = 'Propriedade da seção', font = fonte_cabecalho)
        self.label_nome_barra_secao.place(relx = .5, rely = .05, anchor = 'center')

        self.label_nome_tipo_secao = Label(self.barra_prop_secao,
                                               text = ' ', font=fonte_cabecalho)
        self.label_nome_tipo_secao.place(relx = .5, rely = .1, anchor = 'center')

        self.label_selecionados_secao = Label(self.barra_prop_secao,
                                               text = " ", anchor='center')
        self.label_selecionados_secao.place(relx=.5, rely = .26, anchor = 'n')
    
    def botoes_barra_propriedade_secao(self, set_, confirmar, cancelar):

        self.bt_aplicar_secao = Button(self.barra_prop_secao, text = "Aplicar", font = fonte_texto, command = set_)
        self.bt_aplicar_secao.place(relx = .18, rely = .96, relwidth = .32, anchor  =  CENTER)

        self.bt_ok_secao = Button(self.barra_prop_secao, text = "OK", font = fonte_texto, command = confirmar)
        self.bt_ok_secao.place(relx = .465, rely = .96, relwidth = .2, anchor = CENTER)

        self.bt_cancelar_secao  =  Button(self.barra_prop_secao, text = "Cancelar",font=fonte_texto, command = cancelar)
        self.bt_cancelar_secao.place(relx = .78, rely = .96,relwidth = .38 , anchor = CENTER)


    def aplicar_prop_secao(self):
            """Seleciona barras e aplica seçao escolhido em uma Combobox."""
            if hasattr(self, "registrar_estado"):
                self.registrar_estado()
    
            if self.editor.elemento_ativado:
                self.desativar_desenho()
    
            if self.editor.barra_prop and self.editor.confirmacao:
                self.editor.barra_prop.destroy()

            if not self.editor.confirmacao:
                return
            else:
                self.selecao()
    
            self.resetar_selecao_elemento()

            self.barra_de_propriedade_secao()

            vcmd = (self.root.register(apenas_numeros), '%P')
            labels = {
                        "Retangular":["b","h"],
                        "Circular":["d"],
                        "Circular vazada":["D","e"],
                        "Perfil I":["h","bf","tf","tw"],
                        "Perfil U/C":["h","bf","tf","tw"],
                        "Cantoneira":["a","b","t"],
                        "Genérico":["A", "I"]
                                  }
            secoes_cadastradas = list(labels.keys())
            secao_aplicada = {}
            tipo = StringVar(value = 'Retangular')
            combo = ttk.Combobox(self.barra_prop_secao, textvariable = tipo, values = secoes_cadastradas,state = 'readonly', font = fonte_texto)
            combo.place(relx=.5, rely=.1, anchor=CENTER)
            campos = {}
            frame = None
            frame = Frame(self.barra_prop_secao)
            frame.place(relx = .5, rely=.3, anchor='n')
            w_canvas = 180
            h_canvas = w_canvas // 2
            preview = Canvas(self.barra_prop_secao, width = w_canvas, height = h_canvas, bg = "white",highlightthickness = 1,highlightbackground = "#c8c8c8")
            preview.place(relx=.5, rely=.2, anchor= CENTER)
            
            def rebuild(*_):
                self.label_selecionados_secao['text'] = " "
                for w in frame.winfo_children(): w.destroy()
                campos.clear()
                preview.delete("all")
                # Esboço ilustrativo da família de seção selecionada.
                if tipo.get() == "Retangular": 
                    preview.create_rectangle((w_canvas//4 + w_canvas//8),(h_canvas//8),(w_canvas//2 + w_canvas//8),(h_canvas - h_canvas//8),outline="#000000",width=1)
                elif tipo.get() in ("Circular", "Circular vazada"):
                    preview.create_oval(55,12,125,82,outline="#000000",width=1)
                    if tipo.get() == "Circular vazada": 
                        preview.create_oval(69,26,111,68,outline="#000000",width=1)
                elif tipo.get() == "Perfil I":
                    for coords in ((45,15,135,29),(82,29,98,61),(45,61,135,75)):
                        preview.create_rectangle(*coords,outline="#000000",width=1,fill="#dce8f2")
                elif tipo.get() == "Perfil U/C":
                    preview.create_line(55,15,55,75,125,75,125,61,70,61,70,29,125,29,125,15,55,15,fill="#000000",width=1)
                elif tipo.get() == "Cantoneira": 
                    preview.create_line(55,15,55,75,55,15,125,15,fill="#000000",width = 5)
                else:
                    preview.create_line(55,90,55,75,55,15,125,15,fill="#000000",width = 5)

                for i , nome in enumerate(labels[tipo.get()]):
                    Label(frame,text=f'{nome}:').grid(row = i,column=0,sticky = "w", pady = 0)
                    e = Entry(frame, validate = "key", validatecommand = vcmd, width = 15)
                    e.grid(row = i, column=1,sticky="ew",pady=0)
                    campos[nome] = e

                frame.columnconfigure(1,weight=1)

            tipo.trace_add("write",rebuild)
            rebuild()

            def set():
                try:
                    dados_secao = {lb : float(dado.get().replace(",",".")) for lb, dado in campos.items()}
                    
                    if self.editor.id_elemento:
                        for id_elem in self.editor.id_elemento:
                            secao_aplicada[id_elem] = tipo
                            if tipo.get() == 'Retangular':
                                self.modelo.prop_secao.retangular(dados_secao['b'], dados_secao['h'], id_elem)
                            elif tipo.get() == 'Circular':
                                self.modelo.prop_secao.circular(dados_secao['d'], id_elem)
                            elif tipo.get() == 'Generico':
                                self.modelo.prop_secao.generico(dados_secao['A'], dados_secao['I'], id_elem)

                        self.label_selecionados_secao['text'] = "Seção aplicada"

                        self.desativar_selecao_elemento()

                    else:
                        messagebox.showinfo("Propriedades da seção",
                            "Selecione uma ou mais barras para aplicar a seção.",parent=self.barra_prop_secao,  icon = 'info')
                except Exception as exc: 
                    messagebox.showerror("",'Informe os dados de entrada da seção.',parent=self.barra_prop_secao)
        
            def confirmar():
                self.editor.confirmacao = not self.editor.confirmacao
                # self.fig.canvas.mpl_disconnect(self.id)

                try:
                    self.desativar_selecao_elemento()
                except:
                    pass

                self.barra_prop_secao.destroy()

            def cancelar():
                self.editor.confirmacao = not self.editor.confirmacao
                self.fig.canvas.mpl_disconnect(self.id)
                
                try:
                    for id in secao_aplicada.keys():
                        self.modelo.prop_secao.secao_elem.pop(id)

                    self.desativar_selecao_elemento()
                except:
                    pass

                self.barra_prop_secao.destroy()
            
            self.botoes_barra_propriedade_secao(set, confirmar, cancelar)