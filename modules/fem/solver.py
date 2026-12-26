import numpy as np

class ResultadoAnalise:
    def __init__(self, deslocamentos, reacoes, esforcos):
        self.deslocamentos = np.asarray(deslocamentos, dtype=float)
        self.reacoes = np.asarray(reacoes, dtype=float)
        self.esforcos = esforcos


def rigidez_local(E, A, I, L):
    """Matriz de rigidez local, ordem [u1,v1,r1,u2,v2,r2]."""
    E, A, I, L = map(float, (E, A, I, L))
    if not all(np.isfinite(v) and v > 0 for v in (E, A, I, L)):
        raise ValueError("E, A, I e L devem ser valores finitos e positivos.")
    return np.array([
        [ E*A/L ,      0      ,      0     , -E*A/L,      0       ,     0      ],
        [   0   , 12*E*I/L**3 , 6*E*I/L**2 ,   0   , -12*E*I/L**3 , 6*E*I/L**2 ],
        [   0   , 6*E*I/L**2  ,  4*E*I/L   ,   0   , -6*E*I/L**2  , 2*E*I/L    ],
        [-E*A/L ,      0      ,     0      , E*A/L ,      0       ,     0      ],
        [   0   , -12*E*I/L**3, -6*E*I/L**2,   0   , 12*E*I/L**3  , -6*E*I/L**2],
        [   0   ,  6*E*I/L**2 , 2*E*I/L    ,   0   , -6*E*I/L**2  ,   4*E*I/L  ],
    ], dtype=float)


def analisar(modelo):
    """Monta e resolve K u = F; restricao=True indica GDL impedido."""
    nos, barras, cargas = modelo.no, modelo.elem, modelo.carga_distribuida
    n_nos = len(nos.CoordNo)
    if not barras.elem:
        raise ValueError("Insira ao menos uma barra para calcular.")
    if n_nos == 0:
        raise ValueError("A estrutura não possui nós.")
    ndof = 3*n_nos
    try:
        F = np.asarray(nos.forca_no, dtype=float).reshape(ndof).copy()
        restritos = np.asarray(nos.restricao, dtype=bool).reshape(ndof)
    except (ValueError, TypeError) as exc:
        raise ValueError("Vetores de cargas/restrições incompatíveis com os nós cadastrados.") from exc
    if not np.all(np.isfinite(F)):
        raise ValueError("Existem cargas nodais não finitas.")

    K = np.zeros((ndof, ndof), dtype=float)
    matrizes_locais = {}
    for barra, nos_barra in barras.elem.items():
        try:
            A = float(modelo.prop_secao.secao_elem[barra][0])
            I = float(modelo.prop_secao.secao_elem[barra][1])
            E = float(modelo.prop_elem.prop_elem[barra])
            L = float(barras.Lelem[barra])
            R = np.asarray(barras.Relem[barra], dtype=float)
            idx = np.asarray(barras.incidencias[barra], dtype=int)
        except (KeyError, TypeError, ValueError, IndexError) as exc:
            raise ValueError(f"Dados incompletos ou inválidos na barra {barra}.") from exc
        if idx.shape != (6,) or np.any(idx < 0) or np.any(idx >= ndof):
            raise ValueError(f"Incidência inválida na barra {barra}.")
        if R.shape != (6, 6) or not np.all(np.isfinite(R)):
            raise ValueError(f"Matriz de rotação inválida na barra {barra}.")
        k_local = rigidez_local(E, A, I, L)
        matrizes_locais[barra] = k_local
        K[np.ix_(idx, idx)] += R.T @ k_local @ R
        vetor_carga = cargas.vetor_forca_local_elemento.get(barra)
        if vetor_carga is not None:
            vetor_carga = np.asarray(vetor_carga, dtype=float).reshape(6)
            if not np.all(np.isfinite(vetor_carga)):
                raise ValueError(f"Carga distribuída inválida na barra {barra}.")
            F[idx] += R.T @ vetor_carga

    livres = ~restritos
    u = np.zeros(ndof, dtype=float)
    if np.any(livres):
        Kll = K[np.ix_(livres, livres)]
        Fl = F[livres]
        if not np.all(np.isfinite(Kll)):
            raise ValueError("A matriz global contém valores não finitos.")
        # Diagnóstico prévio evita chamar solve em modelos claramente instáveis.
        escala = max(float(np.linalg.norm(Kll, ord=np.inf)), 1.0)
        if np.linalg.matrix_rank(Kll, tol=escala*1e-12) < Kll.shape[0]:
            raise ValueError("Estrutura hipostática/instável: matriz de rigidez singular. Revise apoios, conectividade e barras.")
        try:
            u[livres] = np.linalg.solve(Kll, Fl)
        except np.linalg.LinAlgError as exc:
            raise ValueError("Não foi possível resolver o sistema: estrutura instável ou matriz singular.") from exc
    elif not np.any(restritos):
        raise ValueError("A estrutura não possui condições de contorno.")

    residuo = K @ u - F
    reacoes = np.where(restritos, residuo, 0.0)
    f_interno = {}
    for barra, k_local in matrizes_locais.items():
        idx = np.asarray(barras.incidencias[barra], dtype=int)
        R = np.asarray(barras.Relem[barra], dtype=float)
        q_local = k_local @ (R @ u[idx])
        carga = cargas.vetor_forca_local_elemento.get(barra)
        if carga is not None:
            q_local -= np.asarray(carga, dtype=float).reshape(6)

        f_interno[barra] = np.asarray(q_local, dtype = float).reshape(6, 1)

        resultado = [-f_interno[barra][0][0], f_interno[barra][1][0], -f_interno[barra][2][0], f_interno[barra][3][0], -f_interno[barra][4][0], f_interno[barra][5][0]]

        f_interno[barra] = np.asarray(resultado, dtype = float).reshape(6, 1)

    return ResultadoAnalise(u, reacoes, f_interno)