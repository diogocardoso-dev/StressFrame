from modules.apoio import Apoio
from modules.carga_aplicada import CargaAplicada
from modules.carga_distribuida import CargaDist
from modules.elemento import Elemento
from modules.geometria import PropriedadeSecao
from modules.no import No
from modules.propriedade_elemento import PropriedadeElemento
import hashlib


class ModeloEstrutural:
    def __init__(self):
        self.no = No()
        self.elem = Elemento(nos=self.no)
        self.apoio = Apoio(nos=self.no)
        self.carga_aplicada = CargaAplicada(nos=self.no)
        self.carga_distribuida = CargaDist(nos=self.no, elementos=self.elem)
        self.prop_elem = PropriedadeElemento()
        self.prop_secao = PropriedadeSecao()

    # def inputs(self):
    #     """Captura os dados de entrada, inclusive alterações dos editores ligados."""
    #     return repr((
    #         self.no.pos, 
    #         self.no.restricao, 
    #         self.no.forca_no,
    #         self.elem.elem, 
    #         self.carga_distribuida.carregamento,
    #         self.prop_elem.prop_elem,
    #         self.prop_secao.secao_elem,
    #         self.prop_secao.dict_secao,
    #     ))

    
    def inputs(self):

        dados = repr((
            self.no.pos,
            self.no.restricao,
            self.no.forca_no,
            self.elem.elem,
            self.carga_distribuida.carregamento,
            self.prop_elem.prop_elem,
            self.prop_secao.secao_elem,
            self.prop_secao.dict_secao,
        ))

        return hashlib.sha256(
            dados.encode("utf-8")
        ).hexdigest()