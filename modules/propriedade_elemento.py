class PropriedadeElemento:
    def __init__(self, prop_elem=None):
        self.prop_elem = {} if prop_elem is None else prop_elem
    
    def concreto(self, n_elem, E=25e+6):
        # E = 25e+6 kPa
        self.prop_elem[n_elem] = E
        
    def aco(self, n_elem, E=205e+6):
        # E = 205e+6 kPa
        self.prop_elem[n_elem] = E

    def aluminio(self, n_elem, E=70e+6):
        # E = 70e+6 kPa
        self.prop_elem[n_elem] = E

    def generico(self,n_elem, E):
        self.prop_elem[n_elem] = E
    
    def resetar_prop_elem(self):
        self.prop_elem = {}


propriedade_elemento = PropriedadeElemento()