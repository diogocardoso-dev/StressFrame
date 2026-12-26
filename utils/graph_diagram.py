import numpy as np
import matplotlib.pyplot as plt
from math import isclose
from utils.settings import *
from utils.plotagem_modelo import plot_model, plot_suportes
from modules.diagrama.diagrama_esforcos import calcular_esforcos as calcularEsforcos
from modules.calc_esforcos.calc_esforcos import *

def diagramaEsforcosPortico(modelo, resultado, sf_type, sfac=1., nep=100,
                             fmt_secforce1=fmt_secforce1,
                             fmt_secforce2=fmt_secforce2,
                             fig_wi_he=False, fig_lbrt=False,
                             ref_vert_lines=True,
                             end_max_values=True,
                             node_supports=True, ax=False,
                             alt_model_plot=1,
                             number_format='.5g',
                             ax_=None):
    

    if not ax:
        if fig_wi_he:
            fig_wi, fig_he = fig_wi_he
            fig, ax = plt.subplots(figsize=(fig_wi/2.54, fig_he/2.54))
        else:
            fig, ax = plt.subplots()

        if fig_lbrt:
            fleft, fbottom, fright, ftop = fig_lbrt
            fig.subplots_adjust(left=fleft, bottom=fbottom, right=fright, top=ftop)
    else:
        ax = ax_

    if alt_model_plot == 1:
        ax = plot_model(modelo, node_labels=0, element_labels=0,
                              fmt_model=fmt_model_secforce,
                              node_supports=False,
                              fmt_model_truss=fmt_model_secforce,
                              truss_node_offset=0, ax=ax, ax_=ax_)
    

    fmt_secforce1_orig = fmt_secforce1
    maxVal, minVal = -np.inf, np.inf
    ele_tags = modelo.elem.elem.keys() #retorna a lista de etiquetas dos elementos do modelo

    Ew = modelo.carga_distribuida.carregamento #dicionario com as cargas distribuídas nos elementos

    for ele_tag in ele_tags:

        ele_class_tag = 3 #retorna a classe do elemento

        if (ele_class_tag == EleClassTag.ElasticBeam2d):

            ele_node_tags = modelo.elem.elem[ele_tag] #retorna a lista de etiquetas dos nós do elemento
            
            ecrd = np.zeros((2, 2))
            for i, ele_node_tag in enumerate(ele_node_tags):
                ecrd[i, :] = modelo.no.pos[ele_node_tag]

            Lxy = ecrd[1, :] - ecrd[0, :]
            L = np.sqrt(Lxy @ Lxy)
            cosa, cosb = Lxy / L


            eload_data = [['Uniforme', 0., 0., 0., 0.]]
            if ele_tag in Ew:
                eload_data = [Ew[ele_tag]]

            pl = resultado.esforcos[ele_tag] #retorna as forças internas do elemento
            pl = pl.reshape(6)
            
            # rigid offsets for 2d
            ele_offsets = [0,0,0,0,0,0]
            nz_offsets = np.nonzero(ele_offsets)[0]  # tuple of arrays
            if np.any(nz_offsets):
                print('rigid offsets for 2d')
               
                ecrd[:, 0] += ele_offsets[[0, 3]]
                ecrd[:, 1] += ele_offsets[[1, 4]]
              
                Lxy = ecrd[1, :] - ecrd[0, :]
                L = np.sqrt(Lxy @ Lxy)
                cosa, cosb = Lxy / L
            else:
                pass

            matriz_esforcos, xl, nep = calcularEsforcos(ecrd, pl, nep, eload_data)

            if sf_type == 'N' or sf_type == 'axial':
                ss = matriz_esforcos[:, 0]
            elif sf_type == 'V' or sf_type == 'cortante':
                ss = matriz_esforcos[:, 1]
            elif sf_type == 'M' or sf_type == 'momento':
                ss = matriz_esforcos[:, 2]

            # minVal = min(minVal, np.min(ss))
            # maxVal = max(maxVal, np.max(ss))
            minVal, minVal_ind = np.amin(ss), np.argmin(ss)
            maxVal, maxVal_ind = np.amax(ss), np.argmax(ss)
            s = ss * sfac
            s_0 = np.zeros((nep, 2))
            s_0[0, :] = [ecrd[0, 0], ecrd[0, 1]]
            s_0[1:, 0] = s_0[0, 0] + xl[1:] * cosa
            s_0[1:, 1] = s_0[0, 1] + xl[1:] * cosb
            s_p = np.copy(s_0)

            # positive M are opposite to N and V
            if sf_type == 'M' or sf_type == 'momento':
                s *= -1.
            s_p[:, 0] -= s * cosb
            s_p[:, 1] += s * cosa
            ax.axis('equal')
            # section force curve
            ax.plot(s_p[:,  0], s_p[:, 1], **fmt_secforce1)
            fmt_secforce1 = fmt_secforce1_orig
            # reference perpendicular lines
            if ref_vert_lines:
                for i in np.arange(0,nep,5):
                    ax.plot([s_0[i, 0], s_p[i, 0]], [s_0[i, 1], s_p[i, 1]],
                            **fmt_secforce2)
            else:
                ax.plot([s_0[0, 0], s_p[0, 0]], [s_0[0, 1], s_p[0, 1]],
                        **fmt_secforce2)
                ax.plot([s_0[-1, 0], s_p[-1, 0]], [s_0[-1, 1], s_p[-1, 1]],
                            **fmt_secforce2)
            
            if end_max_values:
                ha, va = 'left', 'bottom'
                ss_beg, ss_end = ss[0], ss[-1]
                if not isclose(ss_beg, 0., abs_tol=1e-9):
                    ax.text(s_p[0, 0], s_p[0, 1],
                            f'{ss_beg:{number_format}}', va=va, ha=ha)
                if not isclose(ss_end, 0., abs_tol=1e-9):
                    ax.text(s_p[-1, 0], s_p[-1, 1],
                            f'{ss_end:{number_format}}', va=va, ha=ha)
                if minVal_ind != 0 and minVal_ind != nep - 1:
                    ax.text(s_p[minVal_ind, 0], s_p[minVal_ind, 1],
                            f'{ss[minVal_ind]:{number_format}}', va=va, ha=ha)
                if maxVal_ind != 0 and maxVal_ind != nep - 1:
                    ax.text(s_p[maxVal_ind, 0], s_p[maxVal_ind, 1],
                            f'{ss[maxVal_ind]:{number_format}}', va=va, ha=ha)              

    if node_supports:
         node_tags = modelo.no.pos.keys() #retorna a lista de etiquetas dos nós do modelo
         ax = plot_suportes(modelo, node_tags, ax)

    # ax.grid(False)

    return minVal, maxVal, ax