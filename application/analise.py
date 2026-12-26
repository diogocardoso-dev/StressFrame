from modules.fem.solver import analisar

class SessaoAnalise:
    def __init__(self):
        self._resultado = None
        self._inputs = None

    def resultado_atual(self, modelo):
        if self._inputs == modelo.inputs():
            return self._resultado
        return None

    def calcular(self, modelo):
        resultado = analisar(modelo)
        self._inputs = modelo.inputs()
        self._resultado = resultado
        return resultado
