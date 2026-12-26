from tkinter import messagebox

class BackNext:
    def __init__(self):
        self.coord_temp = []

    def reset_elementos(self, id_elem):
        #-------------------Elemento-------------------#
        #Deletando a matriz de rotação do último elemento inserido
        self.modelo.elem.Relem.pop(id_elem)
        #Deletando a matriz de transposta do último elemento inserido
        self.modelo.elem.RTrans.pop(id_elem)
        #Deletando o comprimento do último elemento inserido
        self.modelo.elem.Lelem.pop(id_elem)
        #Deletando a ligação do último elemento inserido
        self.modelo.elem.ligacao.pop(id_elem)
        # Deletando os elementos do último elemento inserido
        self.modelo.elem.elem.pop(id_elem)
        #Deletando o angulo do último elemento inserido
        self.modelo.elem.arct.pop(id_elem)
        #Deletando a incidência do último elemento inserido
        self.modelo.elem.incidencias.pop(id_elem)
        #Deletando a coordenada do último elemento inserido
        self.modelo.elem.coord_elem.pop(id_elem)
        self.modelo.elem.n_elem -= 1
        self.modelo.carga_distribuida._del_carregamento(id_elem)
        self.modelo.prop_elem.prop_elem.pop(id_elem, None)
        self.modelo.prop_secao.secao_elem.pop(id_elem, None)
        self.modelo.prop_secao.dict_secao.pop(id_elem, None)
        
        self.editor.elementos[id_elem].remove()
        self.editor.elementos.pop(id_elem)

    def reset_nos(self, posj):
        #--------------------Nó-------------------#
        no_coord = self.modelo.no.pos[posj]
        #Deletando os nós do último elemento inserido
        for n_no in range(1):
            self.modelo.no.CoordNo.pop(-1)
        #Deletando as restrições do último elemento inserido
        intervalo = 3
        for indice in range(intervalo):
            self.modelo.no.restricao.pop(-1)
        #Deletando as posições dos nós do último elemento inserido
        #self.modelo.no.pos.pop(posi)
        self.modelo.no.pos.pop(posj)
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


    def check_apoio_elem(self, id_elem):
        # Verificar se o elemento possui apoios associados
        for no in self.modelo.elem.elem[id_elem]:
            if no in self.modelo.apoio.apoios.keys():
                return True, no
            
        return False, None

    def check_lig_elem(self, id_elem):
        # Verificar se o elemento possui ligações associadas
        for no in self.modelo.elem.elem[id_elem]:
            if no in self.ligacao.ligacoes.keys():
                return True, no
            
        return False, None
    
    def voltar_elemento(self): #Corrigir erro na exclusão do nó
            id_elem = len(self.modelo.elem.elem)
            if id_elem:

                # print(f'Deletando elemento {id_elem}')
                posi, posj = self.modelo.elem.elem[id_elem]

            #Deletar o elemento desenhado por último e os pontos deles
            if self.modelo.elem.elem != {}:
                if (self.modelo.no.n_no - 1 == self.modelo.elem.n_elem and self.modelo.elem.n_elem > 1):
                    try:

                        #--------------------Nó-------------------#
                        self.reset_nos(posj)

                        self.modelo.no.n_no -= 1

                        #Elemento
                        self.reset_elementos(id_elem)

                        # Deletando o texto do último elemento inserido
                        try:
                            try:
                                self.editor.texto_n_elem[id_elem].remove()
                                self.editor.texto_n_elem.pop(id_elem)
                            except:
                                pass
                            
                            try:
                                self.editor.texto_n_no[posj].remove()
                                self.editor.texto_n_no.pop(posj)
                            except:
                                pass

                            try:
                                self.menu_n_no.entryconfig('Desabilitar', label  =  'Habilitar')
                            except:
                                pass
                            
                            try:
                                self.menu_n_elem.entryconfig('Desabilitar', label  =  'Habilitar')
                            except:
                                pass

                        except:
                            pass
                    
                    except ValueError as e:
                        messagebox.showerror('Erro ao deletar o último elemento:', e, icon='info')
                
                elif self.modelo.no.n_no == self.modelo.elem.n_elem:
                    try:
                        #Elemento
                        self.reset_elementos(id_elem)

                        # Deletando o texto do último elemento inserido
                        try:
                            self.menu_n_no.entryconfig('Desabilitar', label  =  'Habilitar')
                        except:
                            pass
                            
                        try:
                            self.menu_n_elem.entryconfig('Desabilitar', label  =  'Habilitar')
                        except:
                            pass
                    
                    except ValueError as e:
                        messagebox.showerror('Erro ao deletar o último elemento:', e)

            
                else:
                        
                    try:

                        #--------------------Nó-------------------#

                        #Deletando os nós do último elemento inserido
                        for n_no in range(2):
                            self.modelo.no.CoordNo.pop(-1)
                        
                        #Deletando as restrições do último elemento inserido
                        intervalo = 6
                        for indice in range(intervalo):
                            self.modelo.no.restricao.pop(-1)

                        #Deletando as posições dos nós do último elemento inserido
                        self.modelo.no.pos.pop(posi)
                        self.modelo.no.pos.pop(posj)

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

                        self.modelo.no.n_no -= 2

                        #-------------------Elemento-------------------#
                        self.reset_elementos(id_elem)


                        # Deletando o texto do último elemento inserido
                        try:
                            # print('Deletando o texto do último elemento inserido')
                            try:
                                self.editor.texto_n_elem[id_elem].remove()
                                self.editor.texto_n_elem.pop(id_elem)
                            except:
                                pass

                            try:
                                self.editor.texto_n_no[posi].remove()
                                self.editor.texto_n_no.pop(posi)

                                self.editor.texto_n_no[posj].remove()
                                self.editor.texto_n_no.pop(posj)
                            except:
                                pass

                            try:
                                self.menu_n_no.entryconfig('Desabilitar', label = 'Habilitar')
                            except:
                                pass
                            
                            try:
                                self.menu_n_elem.entryconfig('Desabilitar', label = 'Habilitar')
                            except:
                                pass

                        except ValueError as e:
                            messagebox.showerror('Erro ao deletar o último elemento:', e)
                    
                    except ValueError as e:
                        messagebox.showerror('Erro ao deletar o último elemento:', e)

                self.canvas.draw()

                #self.update_no(self.modelo.no)
                #self.update_elem(self.modelo.elem)
                
            else:
                messagebox.showinfo('INFORMAÇÃO', 'Nenhum elemento desenhado')
                return
            