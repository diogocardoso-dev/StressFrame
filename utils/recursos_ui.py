"""Diálogos opcionais para os recursos avançados do StructureFrame."""
from tkinter import Toplevel, Label, Entry, Button, StringVar, OptionMenu, Checkbutton, BooleanVar, filedialog, messagebox, Canvas, Frame
from modules.recursos_avancados import SectionCatalog, save_model_json, load_model_json, UndoRedo
import copy
from utils.back_next import BackNext

class RecursosUI(BackNext):
    def _history(self):
        if not hasattr(self, "_undo_redo"):
            self._undo_redo = UndoRedo(limit=80)
        return self._undo_redo

    def registrar_estado(self):
        """Registra snapshot do modelo antes de uma edição reversível."""
        self._history().checkpoint(copy.deepcopy(self.modelo))

    def desfazer_estado(self):
        anterior=self._history().undo(self.modelo)
        if anterior is None:
            return
        self.modelo=anterior
        self.analise._resultado=None
        self.analise._inputs=None
        

    def refazer_estado(self):
        posterior=self._history().redo(self.modelo)
        print(posterior)
        if posterior is None:
            return
        self.modelo=posterior
        self.analise._resultado=None
        self.analise._inputs=None
        self._redesenhar_modelo_basico()

    def _redesenhar_modelo_basico(self):
        self.ax.clear()
        for _,(ni,nj) in self.modelo.elem.elem.items():
            xi,yi=self.modelo.no.pos[ni]; xj,yj=self.modelo.no.pos[nj]
            self.ax.plot([xi, xj], [yi, yj], 'ro-', linewidth = 1.5, markersize = 3.5, markerfacecolor = '#0000FF', picker = 4)[0]
        self.ax.set_aspect("equal", adjustable="datalim")
        self.canvas.draw_idle()


    def popup_escala_diagramas(self):
        win=Toplevel(self.root); win.title("Escala dos diagramas"); win.geometry("350x350")
        win.maxsize(350,350)
        vars={}
        for i,(nome,attr) in enumerate((("Normal","sfacN"),("Cortante","sfacV"),("Momento","sfacM"))):
            Label(win,text=nome).place(x=20,y=25+i*48)
            v=StringVar(value=str(getattr(self.editor,attr,.1))); vars[attr]=v
            Entry(win,textvariable=v).place(x=125,y=25+i*48,width=145)
        def aplicar():
            try:
                for attr,v in vars.items():
                    n=float(v.get().replace(",","." ))
                    if n<=0: raise ValueError("Os fatores devem ser positivos.")
                    setattr(self.editor,attr,n)
                win.destroy()
                # Atualiza imediatamente o diagrama atualmente selecionado.
                atual=getattr(self.editor, "diagrama_atual", None)
                if atual:
                    self.diagramas(atual)
            except Exception as e: messagebox.showerror("Escala inválida",str(e),parent=win)
        Button(win,text="Aplicar",command=aplicar).place(x=115,y=175)

    def alternar_valores_reacoes(self):
        """Ativa/desativa anotações numéricas nas reações, se o plot estiver aberto."""
        self.editor.exibir_valores_reacoes=not getattr(self.editor,"exibir_valores_reacoes",True)
        
        messagebox.showinfo("Reações", "Exibição dos valores: "+("ativada" if self.editor.exibir_valores_reacoes else "desativada"))

    def salvar_estrutura_json(self):
        caminho=filedialog.asksaveasfilename(parent=self.root,defaultextension=".json",
                    filetypes=[("Projeto StructureFrame","*.json")])
        if caminho:
            try: save_model_json(self.modelo,caminho)
            except Exception as e: messagebox.showerror("Erro ao salvar",str(e))
            else: messagebox.showinfo("Projeto salvo",caminho)

    def abrir_estrutura_json(self):
        """Abre um arquivo e valida seu formato. A restauração integral depende dos setters legados."""
        caminho=filedialog.askopenfilename(parent=self.root,filetypes=[("Projeto StructureFrame","*.json")])
        if not caminho: return
        import json
        try:
            with open(caminho,encoding="utf-8") as f: data=json.load(f)
            required={"nodes","elements","restrictions","nodal_loads"}
            if not required.issubset(data): raise ValueError("Arquivo não contém os campos mínimos.")
            novo_modelo=load_model_json(caminho)
            self.modelo=novo_modelo
            self.analise._resultado=None
            self.analise._inputs=None
            # Limpa e redesenha geometria básica; artistas de cargas/apoios são reconstruídos
            # pelos métodos de plotagem do editor quando o usuário atualizar a vista.
            self.ax.clear()
            for _,(ni,nj) in novo_modelo.elem.elem.items():
                xi,yi=novo_modelo.no.pos[ni]; xj,yj=novo_modelo.no.pos[nj]
                self.ax.plot([xi,xj],[yi,yj],color="#174A7E",linewidth=2)
            self.ax.set_aspect("equal", adjustable="datalim")
            self.canvas.draw_idle()
            self._projeto_aberto=data
        except Exception as e: messagebox.showerror("Erro ao abrir",str(e),parent=self.root)


    def voltar_estrutura(self):
        self.ax.clear()

        #Definindo os nós
        # nos = self.modelo.no.CoordNo

        #Criação dos elementos

        elementos = self.modelo.elem.coord_elem
        elementos.update()
        for _,(xi,xj,yi,yj) in elementos.items():
            linha = self.ax.plot([xi,xj],[yi,yj])[0]
            self.editor.elementos.update
        #Aplicão de apoios  na interface)
        # ap.pino(1)
        # ap.rolete_hoz(2)
        # # ap.prim_gen(3)

        # #Cargas aplicadas (Já criado na interface)
        # qa.forca_aplicada_no(2,5,-10,0)

        # #Cargas distribuidas 
        # cd.carga_dist(1,'-beamLinear',-5, 0, -25, -15)

        # #Propriedades dos elementos (Já criado na interface)
        # for i in range(1,el.n_elem + 1):
        #     pel.generico(i,E)
            
        # #Propriedades das seções transversais (Já criado na interface)
        # for i in range(1,el.n_elem + 1):
        #     ps.generico(A,I,i)

        self.canvas.draw()