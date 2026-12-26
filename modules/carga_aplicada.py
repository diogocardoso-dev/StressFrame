from modules.no import no_

class CargaAplicada:
    def __init__(self, *, nos=None):
        self.nos = no_ if nos is None else nos

    def forca_aplicada_no(self, no_id, Px , Py, Mz):
        import numpy as np
        if no_id not in self.nos.pos:
            raise ValueError(f"Nó {no_id} não existe.")
        if not np.all(np.isfinite(np.asarray([Px, Py, Mz], dtype=float))):
            raise ValueError("As componentes da carga nodal devem ser finitas.")

        self.nos.forca_no[3 * (no_id - 1) + 0][0] += Px
        self.nos.forca_no[3 * (no_id - 1) + 1][0] += Py
        self.nos.forca_no[3 * (no_id - 1) + 2][0] += Mz
    

carga_aplicada = CargaAplicada()