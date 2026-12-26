from modules.no import no_
import numpy as np

class Elemento:
    def __init__(self, Relem=None, RTrans=None, Lelem=None, elem=None, ligacao=None, n_elem = 0, coord_elem=None, arct=None, incidencias=None, tipo_carregamento=None, *, nos=None):
        self.nos = no_ if nos is None else nos
        self.Relem = {} if Relem is None else Relem
        self.RTrans = {} if RTrans is None else RTrans
        self.Lelem = {} if Lelem is None else Lelem
        self.elem = {} if elem is None else elem
        self.ligacao = {} if ligacao is None else ligacao
        self.n_elem = n_elem
        self.coord_elem = {} if coord_elem is None else coord_elem
        self.arct = {} if arct is None else arct
        self.incidencias = {} if incidencias is None else incidencias
        self.tipo_carregamento = {} if tipo_carregamento is None else tipo_carregamento

    def elemento(self, pos_i,pos_j):
        if pos_i == pos_j:
            raise ValueError("Uma barra deve conectar dois nós distintos.")
        if pos_i not in self.nos.pos or pos_j not in self.nos.pos:
            raise ValueError("Os nós informados para a barra não existem.")

        xi = self.nos.pos[pos_i][0]
        yi = self.nos.pos[pos_i][1]
        
        xf = self.nos.pos[pos_j][0]
        yf = self.nos.pos[pos_j][1]

        dx = xf - xi
        dy = yf - yi

        L_elem = float(np.hypot(dx, dy))
        if not np.isfinite(L_elem) or L_elem <= 0:
            raise ValueError("Não é possível criar uma barra de comprimento nulo.")
        cos_theta = dx / L_elem
        sen_theta = dy / L_elem
        theta = np.degrees(np.arctan2(dy, dx))
        self.n_elem += 1

        matriz_Rotacao = np.array([
            [ cos_theta  , sen_theta  ,   0   ,     0     ,     0      ,  0  ],
            [-sen_theta  , cos_theta  ,   0   ,     0     ,     0      ,  0  ],
            [     0      ,     0      ,   1   ,     0     ,     0      ,  0  ],
            [     0      ,     0      ,   0   , cos_theta , sen_theta  ,  0  ],
            [     0      ,     0      ,   0   ,-sen_theta , cos_theta  ,  0  ],
            [     0      ,     0      ,   0   ,     0     ,     0      ,  1  ]])
                    
        
        self.Relem[self.n_elem] = matriz_Rotacao
        self.RTrans[self.n_elem] = matriz_Rotacao.T
        self.Lelem[self.n_elem] = L_elem
        self.elem[self.n_elem] = [pos_i, pos_j]
        self.ligacao[self.n_elem] = ['3','3']
        self.coord_elem[self.n_elem] = [xi, xf, yi, yf]
        self.arct[self.n_elem] = theta
        self.incidencias[self.n_elem] = [3 * pos_i - 3, 3 * pos_i - 2, 3 * pos_i - 1, 3 * pos_j - 3, 3 * pos_j - 2, 3 * pos_j - 1 ]

    def resetar_elemento(self):
        self.Relem.clear()
        self.RTrans.clear()
        self.Lelem.clear()
        self.elem.clear()
        self.ligacao.clear()
        self.n_elem = 0
        self.coord_elem.clear()
        self.arct.clear()
        self.incidencias.clear()
        
elemento = Elemento()