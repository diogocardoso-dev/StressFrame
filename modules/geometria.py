import numpy as np

class PropriedadeSecao:
    def __init__(self, secao_elem = None, dict_secao = None):
        self.secao_elem = {} if secao_elem is None else secao_elem
        self.dict_secao = {} if dict_secao is None else dict_secao

    def generico(self, Area, Inercia, n_elem):
        self.secao_elem[n_elem] = [ Area , Inercia]
        self.dict_secao[n_elem] = {'tipo':'generico', 'A' : Area, 'I' : Inercia}

    def retangular(self, base, altura, n_elem):
        Area = base*altura
        Inercia = ( base * altura**3 ) / 12
        self.secao_elem[n_elem] = [ Area , Inercia ]
        self.dict_secao[n_elem] = {'tipo' : 'retangular', 'b' : base, 'h' : altura}

    def circular(self, diametro_d, n_elem):
        Area = (np.pi * diametro_d**2 ) / 4
        Inercia = (np.pi * diametro_d**4 ) / 64
        self.secao_elem[n_elem] = [ Area , Inercia ]
        self.dict_secao[n_elem] = {'tipo' : 'circular', 'd': diametro_d}

    def circular_vazada(self, diamentro_D, diametro_d):
        pass

    def resetar_secao_elem(self):
        self.secao_elem.clear()
        self.dict_secao.clear()

prop_secao = PropriedadeSecao()