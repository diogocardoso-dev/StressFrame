import numpy as np
from tkinter import messagebox

def esforcos_internos(modelo, resultado, barra, x):
    if barra not in modelo.elem.Lelem or barra not in resultado.esforcos:
        raise KeyError(f"Barra {barra} não encontrada nos resultados.")
    L = float(modelo.elem.Lelem[barra])
    x = float(x)
    if not np.isfinite(x) or not 0.0 <= x <= L:
        messagebox.showerror('Erro', f"x deve pertencer ao intervalo [0, {L:g}].")
    tags_elem_cargas = list(modelo.carga_distribuida.carregamento.keys())
    cargas = modelo.carga_distribuida.carregamento[barra] if barra in tags_elem_cargas else ['Uniforme', 0.0, 0.0, 0.0, 0.0]
    q1 = q2 = p1 = p2 = 0.0
    if cargas is not None:
        if len(cargas) < 5:
            raise ValueError(f"Dados de carga distribuída incompletos na barra {barra}.")
        q1, q2 = cargas[3:] if barra in tags_elem_cargas else (0.0 , 0.0)
        p1, p2 = cargas[1:3] if barra in tags_elem_cargas else (0.0 , 0.0)
    start = resultado.esforcos[barra]
    if len(start) != 6:
        raise ValueError(f"Vetor de esforços inválido na barra {barra}.")
    Na, Va, Ma = resultado.esforcos[barra][:3]
    Nx = esforco_normal(p1, p2,L,Na,x)
    Vx = esforco_cortante(q1, q2,L,Va,x)
    Mx = momento_fletor(q1, q2, L, Va, Ma, x)
    
    return {'N' : Nx,'V' : Vx, 'M' : Mx}

def esforco_normal( p1, p2,L,n1, x):
    return -((p2 - p1)/(2 * L)) * x ** 2 + p1 * x + n1
 
def esforco_cortante(q1, q2, L, f1, x):
    return ((q2 - q1) / (2 * L)) * x ** 2 + q1 * x + f1

def momento_fletor(q1, q2,L, f1, m1, x):
    return ((q2 - q1) / (6 * L)) * x ** 3 + (q1 / 2) * x ** 2 + f1 * x + m1