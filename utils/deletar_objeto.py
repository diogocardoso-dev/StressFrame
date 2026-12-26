class ObjCarga:
    def __init__(self, objetos=None):
        self.objetos = {} if objetos is None else objetos

    def set_objeto(self, n_elem, objeto):
        self.objetos[n_elem] = objeto

    def del_objeto(self, n_elem): 
        if n_elem not in self.objetos:
            return
        for passador in range(len(self.objetos[n_elem])):
            # print(passador)
            if passador == 11:
                for obj in self.objetos[n_elem][passador]:
                    obj.remove()
            else:
                self.objetos[n_elem][passador].remove()

        self.objetos.pop(n_elem)

    def __str__(self, n_elem):
        return f"ObjCargaUniforme: {self.objetos}\nTam: {len(self.objetos[n_elem])}"