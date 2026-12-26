import pandas as pd
import numpy as np
from database.database import Database as db

class No:

    def __init__(self, CoordNo=None, restricao=None,  pos=None, forca_no=None, vetor_forca_global_est=None,
                 carga_total=None, n_no = 0, reacoes_apoio=None, deslocamento=None):
        
        self.CoordNo = [] if CoordNo is None else CoordNo
        self.restricao = [] if restricao is None else restricao
        self.pos = {} if pos is None else pos
        self. forca_no = [] if forca_no is None else forca_no
        self.vetor_forca_global_est = [] if vetor_forca_global_est is None else vetor_forca_global_est
        self.carga_total = [] if carga_total is None else carga_total
        self.n_no = n_no
        self.reacoes_apoio = [] if reacoes_apoio is None else reacoes_apoio
        self.deslocamento = [] if deslocamento is None else deslocamento

    def no(self,x,y):
        if not np.isfinite(float(x)) or not np.isfinite(float(y)):
            raise ValueError("As coordenadas do nó devem ser finitas.")
        x, y = float(x), float(y)
        self.n_no += 1
        self.CoordNo.append([x,y])
        self.pos[self.n_no] = [x,y]
        # db().criar_tabela_no()
        # db().inserir_no(self.n_no, x, y)
        
        for restricoes in range(3):
            self.restricao.append(0)
            
        for f_global_est in range(3):
            self.vetor_forca_global_est.append([0])
            
        for f_aplicada_no in range(3):
            self.forca_no.append([0])
        
        for forca_total in range(3):
            self.carga_total.append([0])
        
        for reacao in range(3):
            self.reacoes_apoio.append([0])
        
        for desloca in range(3):
            self.deslocamento.append([0])
        
    def get_reacoes_no(self, n_no):
        reacao = [ 0 , 0 , 0 ]
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]

        for i, r in enumerate(pos):
            reacao_ = self.reacoes_apoio[r][0]
            reacao[i] = round(reacao_,3)

        resultado = pd.DataFrame({'Fx (kN)': reacao[0],
                                   'Fy (kN)': reacao[1],
                                   'Mz (kNm)': reacao[2] }, index=[f'Nó {n_no}:'] )

        return resultado
    
    def gerarTXT(self, n_no, casas_decimais = 3):
        #Gerar .txt de reações
        reacao = [ 0.0 , 0.0 , 0.0 ]
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]

        for i, r in enumerate(pos):
            reacao_ = self.reacoes_apoio[r][0]
            reacao[i] = round(reacao_, casas_decimais)

        with open('reacoes.txt', 'a', newline='\n') as arquivo:
            resultado = f'{n_no}, {reacao[0]}, {reacao[1]},{reacao[2]}\n'
            arquivo.write(f'{resultado}')
        
        #Gerar .txt de deslocamentos
        desloca = [0.0, 0.0, 0.0]
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]

        for i, d in enumerate(pos):
            deslocamento_ = self.deslocamento[d][0]
            desloca[i] = deslocamento_

        with open('desloc.txt', 'a', newline='\n') as arquivo:
            resultado = f'{n_no}, {desloca[0] * 1000:.6f}, {desloca[1] * 1000:.6f},{desloca[2] * 1000:.6f}\n'
            arquivo.write(f'{resultado}')
       
    def noReacoes(self, n_no, dof):
        reacao = [ 0 , 0 , 0 ]
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]

        for i, r in enumerate(pos):
            reacao_ = self.reacoes_apoio[r][0]
            reacao[i] = reacao_

        return reacao[dof]

    def get_reacoes_y(self):
        reacoes_y = []
        for n_no in range(1, self.n_no + 1):
            pos = [3 * n_no - 2]

            reacao_ = self.reacoes_apoio[pos][0]
            reacoes_y.append(reacao_)

        return reacoes_y
    
    def get_deslocamento_no(self, n_no):
        desloca = [0,0,0]
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]

        for i, d in enumerate(pos):
            deslocamento_ = self.deslocamento[d][0]
            desloca[i] = deslocamento_

        resultado = pd.DataFrame({'Dx (mm)': desloca[0] * 1000,
                                  'Dy (mm)': desloca[1] * 1000,
                                  'Dz (rad)': desloca[2] }, index=[f'Nó {n_no}:'] )

        return resultado

    def get_coord_no(self, num_no):
        return self.CoordNo[num_no]

    def get_restricao(self, n_no):
        restricao_no = [0,0,0]
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]
        for i, f in enumerate(pos):
            restricao_no_ = self.restricao[f]
            restricao_no[i] = restricao_no_
        return restricao_no

    def get_posicao_no(self, num_no):
        return self.pos[num_no]

    def get_forca_no(self, n_no):
        forcas_no = [0,0,0]
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]
        for i, f in enumerate(pos):
            forca_no_ = self.forca_no[f][0]
            forcas_no[i] = forca_no_

        return forcas_no

    def get_carga_total(self):
        return self.carga_total
    
    def remove_restricao(self, n_no):
        pos = [ 3 * n_no - 3, 3 * n_no - 2 , 3 * n_no - 1 ]
        for i, f in enumerate(pos):
            self.restricao[f] = 0
    
    def reseta_no(self):
        self.CoordNo.clear()
        self.restricao.clear()
        self.pos.clear()
        self. forca_no.clear()
        self.vetor_forca_global_est.clear()
        self.carga_total.clear()
        self.n_no = 0
        self.reacoes_apoio.clear()
        self.deslocamento.clear()
    
no_ = No()