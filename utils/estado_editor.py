from tkinter import BooleanVar

class EstadoEditor:
    def __init__(self, root):
        self.root  =  root
        self.grid_ativado  =  BooleanVar(self.root, value=False)
        self.snap_ativado  =  BooleanVar(self.root, value=False)

        #Criação do elemento
        self.ponto_inicial  =  None
        self.posi  =  None
        self.posf  =  None
        self.linha_temporaria  =  None
        self.elementos  =  {} #Dicionário de artistas

        self.confirmacao = True
        self.carregamento = {}
        self.selecao_temp_elem  =  []
        self.texto_n_elem  =  {}
        self.texto_n_no  =  {}
        self.id_elemento  =  []
        self.dic_nos  =  {}
        
        self.nos = {}
        self.pos  =  None
        self.elemento_ativado  =  False
        self.tipo_apoio  =  None
        self.pontos_medios  =  {}
        self.press  =  {}
        self.tipo_elem  =  None
        self.localizador_mult_x  =  1
        self.localizador_mult_y  =  1
        self.coord_x  =  None
        self.coord_y  =  None
        self.limExIn  =  -2
        self.limExFi  =  40
        self.limEyIn  =  -2
        self.limEyFi  =  20
        self.janela_ajuste_grid  =  None
        self.barra_prop  =  None
        self.janela_prop_apoio  =  None
        self.adicionar_forca_no  =  None
        self.pontos_elem_resultado = {}
        self.ponto_elem = []
        self.ponto_cancelado = []
        self.posicoes_apoios = {}
        self.restricoes = None
        
        self.ponto = []
        self.control_pressed = False
        self.carga_aplicada_x = []
        self.carga_aplicada_y = []
        self.carga_aplicada_z = []
        self.carga_uniforme = {}
        self.artistas_carga_uniforme = {}
        self.artistas_carga_linear = {}
        self.artistas_carregamento = {}

        ###########CONFIGURACOES PONTOS DE APOIO E FORÇA##############
        self.marcador = None
        self.id_no = {}
        self.escala_apoio = 1.
        self.artistas = {}
        self.apoios = {}

        #Diagrama de esforços internos
        self.sfacN = .1
        self.sfacV = .1
        self.sfacM = .1
        self.nep = 100
        self.exibir_valores_reacoes = True
        self.artista_esforco = {}
        self.elemento_esforco = {}

        #Tensões
        self.clique = False