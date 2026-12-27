from tkinter import Label, Entry, CENTER, Frame, Button, StringVar
from tkinter import messagebox
from tkinter import ttk
from utils.settings import *

class Prop_Elemento:
    
    def barra_de_propriedade_material(self):
        self.editor.confirmacao = not self.editor.confirmacao
        self.barra_prop_material =  Frame(self.root)
        self.barra_prop_material.place(relx = .85, rely = 0,  relwidth = .15, relheight = 1)

        self.editor.barra_prop = self.barra_prop_material

        self.label_nome_barra_material = Label(self.barra_prop_material,
                                               text = 'Propriedade do material', font=fonte_cabecalho)
        self.label_nome_barra_material.place(relx = .5, rely = .025, anchor = CENTER)

        self.separador = Frame(self.barra_prop_material, bg = "#090C10")
        # self.separador.place(relx = .05, rely = .2, relwidth = .9, relheight = .005)

        self.lb_tipo_material = Label(self.barra_prop_material, text='Tipo de material',
                      font=fonte_texto)
        self.lb_tipo_material.place(relx=.5, rely=.08, anchor='center')

        self.label_selecionados_material = Label(self.barra_prop_material,
                                               text = f" ")
        self.label_selecionados_material.place(relx=.5, rely = .3, anchor = CENTER)
    
    def botoes_barra_propriedade_material(self, set_, confirmar, cancelar):

        self.bt_aplicar_material  =  Button(self.barra_prop_material, text = "Aplicar",font=fonte_texto, command = set_)
        self.bt_aplicar_material.place(relx = .18, rely = .96, relwidth = .32, anchor  =  CENTER)

        self.bt_ok_material  =  Button(self.barra_prop_material, text = "OK",font=fonte_texto, command = confirmar)
        self.bt_ok_material.place(relx = .465, rely = .96, relwidth = .2, anchor = CENTER)

        self.bt_cancelar_material  =  Button(self.barra_prop_material, text = "Cancelar",font=fonte_texto, command = cancelar)
        self.bt_cancelar_material.place(relx = .78, rely = .96,relwidth = .38 , anchor = CENTER)


    def aplicar_prop_elemento(self):
        """Seleciona barras e aplica material escolhido em uma Combobox."""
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
        self.barra_de_propriedade_material()

        tipo_var = StringVar(value = 'Genérico')

        combo = ttk.Combobox(self.barra_prop_material, textvariable = tipo_var, values = list(MATERIAIS.keys()), state = 'readonly', font=fonte_texto)
        combo.place(relx=.5, rely=.12, relwidth=.84, anchor='center')

        self.lb_E_elem = Label(self.barra_prop_material, text='Módulo de elasticidade E:',
              font=fonte_texto).place(relx=.5, rely=.2, anchor='center')
        
        valor_var = StringVar()

        vcmd = (self.root.register(apenas_numeros), '%P')

        entrada = Entry(self.barra_prop_material, textvariable=valor_var, font=fonte_texto, validate = "key", validatecommand = vcmd, justify='center')
        entrada.place(relx=.5, rely=.25, relwidth=.68, anchor='center')
        self.lb_unidade = Label(self.barra_prop_material, text='kPa', font=fonte_texto).place(
            relx=.9, rely=.25, anchor='center')
        
        def atualizar_material(_event=None):
            tipo = tipo_var.get()
            valor_var.set(f'{MATERIAIS[tipo]}') #if tipo != 'Genérico' else '')
            # entrada.configure(state='normal' if tipo == 'Genérico' else 'readonly')
        combo.bind('<<ComboboxSelected>>', atualizar_material)
        atualizar_material()

        def set_material():
            ids = list(self.editor.id_elemento or [])
            if not ids:
                messagebox.showerror('Erro', 'Nenhum elemento foi selecionado')
                return
            tipo = tipo_var.get()
            try:
                E = float(valor_var.get().replace(',', '.'))
                if E <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror('Material inválido',
                                     'Informe um módulo de elasticidade E positivo, em kPa.')
                return
            for identificador in ids:
                if tipo == 'Concreto':
                    self.modelo.prop_elem.concreto(n_elem = identificador, E = E)
                elif tipo == 'Aço':
                    self.modelo.prop_elem.aco(n_elem = identificador, E = E)
                elif tipo == 'Alumínio':
                    self.modelo.prop_elem.aluminio(n_elem = identificador, E = E)
                else:
                    self.modelo.prop_elem.generico(n_elem = identificador, E = E)
                    
            self.desativar_selecao_elemento()
            self.label_selecionados_material.configure(
                text = f'{len(ids)} elemento(s) com {tipo}')

        def cancelar():
            self.editor.confirmacao = not self.editor.confirmacao
            try:
                # self.fig.canvas.mpl_disconnect(self.id)
                self.desativar_selecao_elemento()
            except Exception:
                pass
            self.barra_prop_material.destroy()

        def confirmar():
            self.editor.confirmacao = not self.editor.confirmacao
            try:
                # self.fig.canvas.mpl_disconnect(self.id)
                self.desativar_selecao_elemento()
            except Exception:
                pass
            self.barra_prop_material.destroy()

        self.botoes_barra_propriedade_material(set_material, confirmar, cancelar)