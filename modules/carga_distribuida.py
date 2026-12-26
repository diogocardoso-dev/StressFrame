from modules.elemento import elemento
from modules.no import no_
import numpy as np

class CargaDist:
    def __init__(self, vetor_forca_local_elemento=None, vetor_forca_global_elemento=None, carregamento=None, *, nos=None, elementos=None):

        self.nos = no_ if nos is None else nos
        self.elementos = elemento if elementos is None else elementos
        self.vetor_forca_local_elemento = {} if vetor_forca_local_elemento is None else vetor_forca_local_elemento
        self.vetor_forca_global_elemento = {} if vetor_forca_global_elemento is None else vetor_forca_global_elemento
        self.carregamento ={} if carregamento is None else carregamento

    def carga_dist(self, n_elem , tipo = 'Uniforme',qxi = 0.0 , qxj = 0.0 ,qyi = 0.0 , qyj = 0.0):
        if n_elem not in self.elementos.Lelem:
            raise ValueError(f"Barra {n_elem} não encontrada para aplicação da carga.")
        L = float(self.elementos.Lelem[n_elem])
        valores = np.asarray([qxi, qxj, qyi, qyj], dtype=float)
        if not np.isfinite(L) or L <= 0 or not np.all(np.isfinite(valores)):
            raise ValueError("Comprimento e intensidades de carga devem ser finitos; comprimento deve ser positivo.")

        vforca = np.zeros((6,1))

        vforca[0,0] = ( ( 1 / 3 ) * L *  qxi ) + ( ( 1 / 6 ) * L * qxj )

        vforca[1,0] = ( ( 7 / 20 ) * L * qyi )  + ( ( 3 / 20 ) * L * qyj )
        
        vforca[2,0] = ( ( 1 / 20 ) * L**2 * qyi)  + ( ( 1 / 30 ) * L**2 * qyj )
        
        vforca[3,0] = ( ( 1 / 6 ) * L * qxi ) + ( ( 1 / 3 ) * L * qxj )
        
        vforca[4,0] = ( ( 3 / 20 ) * L * qyi ) + ( ( 7 / 20 ) * L * qyj )
        
        vforca[5,0] = ( ( -1 / 30 ) * L**2 * qyi ) - ( ( 1 / 20 ) * L**2 * qyj )
        
        #Vetor de forças local dos elementos
        self.vetor_forca_local_elemento[n_elem] = vforca

        #Carregamento do elemento
        self.carregamento[n_elem] = [ tipo, qxi , qxj , qyi , qyj ]

        #Vetor de força global dos elementos
        self.vetor_forca_global_elemento[n_elem] = self.elementos.RTrans[n_elem].dot(self.vetor_forca_local_elemento[n_elem])

    def exibir_vetor_forca_local_elemento(self, n_elem):
        from pandas import DataFrame as df

        if n_elem not in self.vetor_forca_local_elemento.keys():
            print(df(np.zeros((6,1))))
        else:
            print(df(self.vetor_forca_local_elemento[n_elem]))
        
    def exibir_vetor_forca_global_elemento(self, n_elem):
        from pandas import DataFrame as df
        
        if n_elem not in self.vetor_forca_global_elemento.keys():
            print(df(np.zeros((6,1))))
        else:
            print(df(self.vetor_forca_global_elemento[n_elem]))

    def exibir_carregamento(self, n_elem):
        from pandas import DataFrame as df
        
        if n_elem not in self.carregamento.keys():
            print(df(np.zeros((4,1))))
        else:
            print(df(self.carregamento[n_elem]))

    def resetar_cargas_dist(self):
        self.vetor_forca_local_elemento.clear()
        self.vetor_forca_global_elemento.clear()
        self.carregamento.clear()
    
    def _del_carregamento(self, n_elem):
        self.carregamento.pop(n_elem, None)
        self.vetor_forca_local_elemento.pop(n_elem, None)
        self.vetor_forca_global_elemento.pop(n_elem, None)


carregamento_dist = CargaDist()