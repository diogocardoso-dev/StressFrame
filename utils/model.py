from matplotlib.path import Path
from utils.settings import *
from matplotlib import pyplot as plt
from math import isclose
import numpy as np
from matplotlib.patches import Polygon, Circle


def plot_suportes(modelo, node_tags, ax):
    apoio = None

    ndim = 2

    # fix 2d support: square
    verts = [(-1., 0.),
             (1., 0.),
             (1., -2.),
             (-1., -2.),
             (-1., 0.)]

    codes = [Path.MOVETO,
             Path.LINETO,
             Path.LINETO,
             Path.LINETO,
             Path.CLOSEPOLY]

    path_fix = Path(verts, codes)

    # hinge/pin 2d support: ^
    verts = [(0., 0.),
             (-0.2, -0.25),
             (0.2, -0.25),
             (0., 0.)]

    codes = [Path.MOVETO,
             Path.LINETO,
             Path.LINETO,
             Path.CLOSEPOLY]

    path_pin = Path(verts, codes)

    # roller horiz 2d support: o_
    verts = [(0., 0.),
             (1., 0.),
             (1., -1.),
             (1., -2.),
             (0., -2.),
             (-1., -2.),
             (-1., -1.),
             (-1., 0.),
             (0., 0.),
             (-1.5, -2.),
             (1.5, -2.)]

    codes = [Path.MOVETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.MOVETO,
             Path.LINETO]

    path_roller_horiz = Path(verts, codes)

    # roller vert 2d support: o|
    verts = [(0., 0.),
             (0., 1.),
             (1., 1.),
             (2., 1.),
             (2., 0.),
             (2., -1.),
             (1., -1.),
             (0., -1.),
             (0., 0.),
             (2, -1.5),
             (2, 1.5)]

    codes = [Path.MOVETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.MOVETO,
             Path.LINETO]

    path_roller_vert = Path(verts, codes)

    m_color = 'r'
    m_fstyle = 'full'
    m_size = 16

    fixed_nodes = modelo.apoio.apoios.keys()

    for node_tag in fixed_nodes:
        nd_crd = modelo.no.pos[node_tag]

        fixed_dofs = modelo.no.get_restricao(node_tag)
      
        if ndim == 2:
            if (fixed_dofs == [1, 1, 1]):
                m_type = path_fix
            elif (fixed_dofs == [1, 1, 0] or fixed_dofs == [0, 1, 1]):
                m_type = path_pin
            elif (fixed_dofs == [1,0,0]):
                m_type = path_roller_vert
            elif (fixed_dofs == [0,1,0]):
                m_type = path_roller_horiz

            ax.plot(nd_crd[0], nd_crd[1], marker=m_type, markersize=m_size,
                    color=m_color, fillstyle=m_fstyle)

    return ax


def plot_apoio(modelo, node_tag, ax):
    apoio = None

    ndim = 2

    # fix 2d support: square
    verts = [(-1., 0.),
             (1., 0.),
             (1., -2.),
             (-1., -2.),
             (-1., 0.)]

    codes = [Path.MOVETO,
             Path.LINETO,
             Path.LINETO,
             Path.LINETO,
             Path.CLOSEPOLY]

    path_fix = Path(verts, codes)

    # hinge/pin 2d support: ^
    verts = [(0., 0.),
             (-0.2, -0.25),
             (0.2, -0.25),
             (0., 0.)]

    codes = [Path.MOVETO,
             Path.LINETO,
             Path.LINETO,
             Path.CLOSEPOLY]

    path_pin = Path(verts, codes)

    # roller horiz 2d support: o_
    verts = [(0., 0.),
             (1., 0.),
             (1., -1.),
             (1., -2.),
             (0., -2.),
             (-1., -2.),
             (-1., -1.),
             (-1., 0.),
             (0., 0.),
             (-1.5, -2.),
             (1.5, -2.)]

    codes = [Path.MOVETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.MOVETO,
             Path.LINETO]

    path_roller_horiz = Path(verts, codes)

    # roller vert 2d support: o|
    verts = [(0., 0.),
             (0., 1.),
             (1., 1.),
             (2., 1.),
             (2., 0.),
             (2., -1.),
             (1., -1.),
             (0., -1.),
             (0., 0.),
             (2, -1.5),
             (2, 1.5)]

    codes = [Path.MOVETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.CURVE3,
             Path.LINETO,
             Path.MOVETO,
             Path.LINETO]

    path_roller_vert = Path(verts, codes)

    m_color = 'r'
    m_fstyle = 'full'
    m_size = 16
    
 
    nd_crd = modelo.no.pos[node_tag]
    
    # print(node_tag)
    fixed_dofs = modelo.no.get_restricao(node_tag)

    # print(fixed_dofs)

    if ndim == 2:
        if (fixed_dofs == [1, 1, 1]):
                # print('engaste')
                m_type = path_fix
        elif (fixed_dofs == [1, 1, 0] or fixed_dofs == [0, 1, 1]):
                # print('pino')
                m_type = path_pin
        elif (fixed_dofs == [1,0,0]):
                # print('rolete v')
                m_type = path_roller_vert
        elif (fixed_dofs == [0,1,0]):
                # print('rolete h')
                m_type = path_roller_horiz

        # apoio = ax.plot(nd_crd[0], nd_crd[1], marker=m_type, markersize=m_size,
        #             color=m_color, fillstyle=m_fstyle)

    return nd_crd[0], nd_crd[1], m_type, m_size,m_color, m_fstyle

######################################################

def gerar_apoio(ax, ponto, genero=1, escala=1.0, angulo=0):
    """
    Gera apoio estrutural em um ponto.

    genero:
        1 = Primeiro gênero (móvel)
        2 = Segundo gênero (articulado)
        3 = Terceiro gênero (engastado)

    ponto: (x, y)
    escala: tamanho do símbolo
    angulo: orientação em graus
    """

    x, y = ponto

    # Rotação do sistema local
    theta = np.radians(angulo)

    def transformar(px, py):
        X = px * np.cos(theta) - py * np.sin(theta)
        Y = px * np.sin(theta) + py * np.cos(theta)

        return x + X * escala, y + Y * escala

    def linha(p1, p2, **kwargs):
        p1 = transformar(*p1)
        p2 = transformar(*p2)

        return ax.plot(
            [p1[0], p2[0]],
            [p1[1], p2[1]],
            **kwargs
        )

    # ------------------------------------------------
    # APOIO DE SEGUNDO GÊNERO
    # ------------------------------------------------

    if genero == 2:

        vertices = [
            transformar(-0.5, -0.5),
            transformar(0.5, -0.5),
            transformar(0, 0)
        ]

        triangulo = Polygon(
            vertices,
            closed=True,
            facecolor="white",
            edgecolor="black",
            linewidth=1.8
        )

        ax.add_patch(triangulo)

        # Base
        linha((-0.7, -0.5), (0.7, -0.5),
              color="black", linewidth=1.5)

        # Hachuras
        for i in np.linspace(-0.6, 0.6, 6):
            linha((i, -0.5), (i - 0.12, -0.65),
                  color="black", linewidth=0.8)

    # ------------------------------------------------
    # APOIO DE PRIMEIRO GÊNERO
    # ------------------------------------------------

    elif genero == 1:

        vertices = [
            transformar(-0.5, -0.5),
            transformar(0.5, -0.5),
            transformar(0, 0)
        ]

        triangulo = Polygon(
            vertices,
            closed=True,
            facecolor="white",
            edgecolor="black",
            linewidth=1.8
        )

        ax.add_patch(triangulo)

        # Rolos
        for px in [-0.3, 0, 0.3]:
            cx, cy = transformar(px, -0.7)

            circulo = Circle(
                (cx, cy),
                0.07 * escala,
                facecolor="white",
                edgecolor="black",
                linewidth=1.2
            )

            ax.add_patch(circulo)

        linha((-0.7, -0.85), (0.7, -0.85),
              color="black", linewidth=1.5)

        for i in np.linspace(-0.6, 0.6, 6):
            linha((i, -0.85), (i - 0.12, -1.0),
                  color="black", linewidth=0.8)

    # ------------------------------------------------
    # APOIO DE TERCEIRO GÊNERO
    # ------------------------------------------------

    elif genero == 3:

        # Parede vertical à esquerda
        linha((0, -0.6), (0, 0.6),
              color="black", linewidth=5)

        # Hachuras
        for py in np.linspace(-0.55, 0.55, 7):
            linha((0, py), (-0.4, py - 0.15),
                  color="black", linewidth=1)

    else:
        raise ValueError("Gênero deve ser 1, 2 ou 3.")

    return {"ax": ax,
        "ponto": ponto,
        "genero": genero,
        "angulo": angulo
    }

######################################################




def plot_reactions(modelo, sfac=False, fig_wi_he=False,
                   fig_lbrt=False, fmt_model_loads=fmt_model_loads,
                   truss_node_offset=0, local_axes=False, ax=False, ax_ = None,
                   show_values=True):
    """Display support reactions of 2d and 3d models.
    """
    ndim = 2
    # ops.reactions()

    if ndim == 2:
        ax = plot_reactions_2d(modelo, sfac, fig_wi_he,
                               fig_lbrt, fmt_model_loads,
                               truss_node_offset, ax, ax_, show_values)

    # elif ndim == 3:
    #     ax = plot_reactions_3d(sfac, fig_wi_he,
    #                            fig_lbrt, fmt_model_loads,
    #                            truss_node_offset,
    #                            local_axes, ax)

    else:
        print(f'\nWarning! ndim: {ndim} not supported yet.')

    return ax



def plot_reactions_2d(modelo, sfac, fig_wi_he,
                      fig_lbrt, fmt_model_loads,
                      truss_node_offset, ax, ax_ = None, show_values=True):

    if not ax:
        if fig_wi_he:
            fig_wi, fig_he = fig_wi_he
            fig, ax = plt.subplots(figsize=(fig_wi / 2.54, fig_he / 2.54))
        else:
            fig, ax = plt.subplots()

        if fig_lbrt:
            fleft, fbottom, fright, ftop = fig_lbrt
            fig.subplots_adjust(left=fleft, bottom=fbottom, right=fright, top=ftop)

    # ax = plot_model(node_labels=0, element_labels=0, fmt_model=fmt_model_loads,
    #                 node_supports=False,
    #                 truss_node_offset=truss_node_offset, ax=ax)
    else:
        ax = ax_

    if not sfac:
        ratio = 0.15
        min_x, max_x = ax.get_xlim()
        min_y, max_y = ax.get_ylim()
        xsfac = ratio * abs(max_x - min_x)
        ysfac = ratio * abs(max_y - min_y)
        sfac = max(xsfac, ysfac)

    fixed_nodes = modelo.apoio.apoios.keys()

    for node_tag in fixed_nodes:
        # print(node_tag)
        nd_crd = modelo.no.pos[node_tag]

        fixed_dofs = modelo.no.get_restricao(node_tag)

        for  ind, dof in enumerate(fixed_dofs):
            reaction = modelo.no.noReacoes(node_tag, ind)

            if not isclose(reaction, 0., abs_tol=1e-9):

                if ind in [0, 1]:
                    kolor = 'b'
                    reac_sign = np.sign(reaction)

                    if ind == 0:
                        dx = sfac * reac_sign
                        dy = 0.
                        ha_my = 'center'

                    elif ind == 1:
                        reac_sign = np.sign(reaction)
                        dx = 0.
                        dy = sfac * reac_sign
                        ha_my = 'left'

                    if reac_sign > 0:
                        x0, y0 = nd_crd[0] - dx, nd_crd[1] - dy
                        x0t, y0t = x0, y0
                    else:
                        x0, y0 = nd_crd[0], nd_crd[1]
                        x0t, y0t = x0 + dx, y0 + dy

                    ax.arrow(x0, y0,
                             dx, dy,
                             lw=3,
                             head_width=0.1 * sfac, head_length=0.2 * sfac,
                             fc=kolor, ec=kolor,
                             length_includes_head=True, shape='full',
                             joinstyle='round')
                    if show_values:
                        ax.text(x0t, y0t, f' {abs(reaction):.5g}', color=kolor, va='bottom', ha=ha_my)

                elif ind == 2:
                    kolor = 'r'
                    kier2 = np.sign(reaction)
                    reaction_str = f'{abs(reaction):.5g}'
                    if kier2 > 0:
                        marker_type = r'$\curvearrowleft$'
                        if show_values:
                            ax.text(nd_crd[0], nd_crd[1], f'\n  {reaction_str}', color=kolor, va='top', ha='right')

                    elif kier2 < 0:
                        marker_type = r'$\curvearrowright$'
                        if show_values:
                            ax.text(nd_crd[0], nd_crd[1], f'\n  {reaction_str}', color=kolor, va='top', ha='left')

                    ax.plot(nd_crd[0], nd_crd[1], marker=marker_type, markersize=20,
                            color=kolor)

    # ax.axis('equal')
    # ax.grid(False)

    return ax



def plot_load(modelo, nep=11, sfac=False, fig_wi_he=False,
              fig_lbrt=False, fmt_model_loads=fmt_model_loads,
              node_supports=True, truss_node_offset=0, 
              local_axes=False, ax=False, ax_ = None, n_elem = None):
    
    ndim = 2

    if ndim == 2:
        ax = plot_carregamento(modelo, nep, sfac, fig_wi_he,
                           fig_lbrt, fmt_model_loads,
                           node_supports, truss_node_offset, ax, ax_, n_elem)

    else:
        print(f'\nWarning! ndim: {ndim} not supported yet.')

    return ax



def plot_carregamento (modelo, nep, sfac, fig_wi_he, fig_lbrt, fmt_model_loads,
                  node_supports, truss_node_offset, ax, ax_, elem):
    
    if not ax:
        if fig_wi_he:
            fig_wi, fig_he = fig_wi_he
            fig, ax = plt.subplots(figsize=(fig_wi / 2.54, fig_he / 2.54))
        else:
            fig, ax = plt.subplots()

        if fig_lbrt:
            fleft, fbottom, fright, ftop = fig_lbrt
            fig.subplots_adjust(left=fleft, bottom=fbottom, right=fright, top=ftop)

    # ax = plot_model(node_labels=0, element_labels=0, fmt_model=fmt_model_loads,
    #                 node_supports=node_supports,
    #                 truss_node_offset=truss_node_offset, ax=ax)
    else:
        ax = ax_

    if not sfac:
        ratio = 0.05
        min_x, max_x = ax.get_xlim()
        min_y, max_y = ax.get_ylim()
        xsfac = ratio * abs(max_x - min_x)
        ysfac = ratio * abs(max_y - min_y)
        sfac = max(xsfac, ysfac)

    # node_tags = modelo.no.pos.keys()
    ele_tags = [elem]

    Wx = False
    qxi = False
    qxj = False
    lw = .5

    Ew = modelo.carga_distribuida.carregamento
    
    for ele_tag in ele_tags:
        
        ele_class_tag = 3

        if (ele_class_tag == EleClassTag.ElasticBeam2d):

            # by default no element load
            ele_load_data = []
            if ele_tag in Ew:
                ele_load_data = Ew[ele_tag]
                ele_load_data = [ele_load_data]

            nen = 2
            ele_node_tags = modelo.elem.elem[ele_tag]
            # print(ele_node_tags)
            ecrd_nodes = np.zeros((nen, 2))
            for i, ele_node_tag in enumerate(ele_node_tags):
                ecrd_nodes[i, :] = modelo.no.pos[ele_node_tag]
            
            ecrd_eles = np.copy(ecrd_nodes)

            ele_offsets = np.array([0., 0., 0., 0., 0., 0.])
            nz_offsets = np.nonzero(ele_offsets)[0]  # tuple of arrays

            if np.any(nz_offsets):
                # modify ecrd_eles
                ecrd_eles[:, 0] += ele_offsets[[0, 3]]
                ecrd_eles[:, 1] += ele_offsets[[1, 4]]
            else:
                pass

            Lxy = ecrd_eles[1, :] - ecrd_eles[0, :]
            L = np.sqrt(Lxy @ Lxy)
            # print(f'L: {L}')
            cosa, cosb = Lxy / L

            xl = np.linspace(0., L, nep)
            # xl2 = np.linspace(0., L, 5)
            dxs = np.array([0.1, 0.2, 0.3, 0.4])
            xl3 = np.append(0., np.cumsum(dxs)) * L

            one = np.ones(nep)
            
            parametros = {}

            for ele_load_data_i in ele_load_data:
                ele_load_type = ele_load_data_i[0]

                n_ele_load_data = len(ele_load_data_i)

                if ele_load_type == 'Uniforme':

                    if n_ele_load_data == 5:
                        Wy, Wx = ele_load_data_i[3], ele_load_data_i[1]
                        # print(f'Wy: {Wy}, Wx: {Wx}')
                        text_string_uniforme = f'0.00'
                        if Wy > 0:
                            text_string_uniforme = f'q = {Wy}kN/m'
                        elif Wy < 0:
                            text_string_uniforme = f'q = {Wy}kN/m'

                        #vetor para carregamento trapezoidal
                        # s = np.linspace(2, 1, 11) * np.sign(Wy)
                        s = sfac * one * np.sign(Wy)
                        # s = sfac * Wy / max(abs(Wy), 1e-6)
                    
                    s_0 = np.zeros((nep, 2))
                    # print(f's_0: {s_0}')
                    s_0[0, :] = [ecrd_eles[0, 0], ecrd_eles[0, 1]]
                    # print(f's_0: {s_0}')

                    s_0[1:, 0] = s_0[0, 0] + xl[1:] * cosa
                    s_0[1:, 1] = s_0[0, 1] + xl[1:] * cosb

                    s_p = np.copy(s_0)

                    s_p[:, 0] += s * cosb
                    s_p[:, 1] -= s * cosa

                    lines_vertical = {}
                    for i in np.arange(nep):
                        parametro_arrow = [s_p[i, 0], s_p[i, 1],
                                 s_0[i, 0] - s_p[i, 0], s_0[i, 1] - s_p[i, 1],
                                 # width = 0.005,
                                 lw, #lw
                                 0.1 * sfac, #head_width
                                 0.2 * sfac, #head_length
                                 # head_starts_at_zero=True,  # default False
                                 # overhang=0.5,
                                 'r', #fc 
                                 'r', #ec
                                 True, #length_includes_head 
                                 'full', #shape
                                 'round'] #joinstyle

                        lines_vertical[i] = parametro_arrow

                    parametro_plot = [[s_p[0, 0],
                                       s_p[-1, 0]],
                                       [s_p[0, 1], 
                                        s_p[-1, 1]], 'r', 1]
                    parametro_text =[ s_p[4, 0],
                                      s_p[4, 1],
                                      text_string_uniforme, 'bottom', 'center', 'r']
                    
                    
                    parametro_quiver = None
                    if Wx != 0:
                        
                        if Wx < 0:
                            parametro_quiver = [s_0[:-1, 0], s_0[:-1, 1],
                                      -1 * (s_0[1:, 0] - s_0[:-1, 0]),
                                      -1 * (s_0[1:, 1] - s_0[:-1, 1]),
                                      'xy', #scale_units 
                                      'xy', #angles
                                      0.8, #scale
                                      'm'] #color
                        else:
                            parametro_quiver = [s_0[:-1, 0], s_0[:-1, 1],
                                      s_0[1:, 0] - s_0[:-1, 0],
                                      s_0[1:, 1] - s_0[:-1, 1],
                                      'xy', #scale_units 
                                      'xy', #angles
                                      0.8, #scale
                                      'm'] #color
                        
                    parametros[0] = ele_load_type
                    parametros[1] = lines_vertical
                    parametros[2] = parametro_plot
                    parametros[3] = parametro_text
                    parametros[4] = parametro_quiver
                    

                elif ele_load_type == 'Linear':
                    aL = 0
                    bL = 1

                    if n_ele_load_data == 5:
                        # wta, waa, wtb, wab = ele_load_data_i[1:5]
                        qxi , qxj , qyi , qyj  = ele_load_data_i[1:5]
                        # print(f'wta: {wta}, waa: {waa}, wtb: {wtb}, wab: {wab}')
                        text_string_inicial = f'q1 = {qyi}kN/m'
                        text_string_final = f'q2 = {qyj}kN/m'
                        a, b = aL * L, bL * L
                        bma = b - a
                        s = np.zeros(nep)

                        indx = 0
                        for x in np.nditer(xl):
                            xma = x - a
                            wtx = qyi + (qyj - qyi) * xma / bma

                            if x < a:
                                pass
                            elif x >= a and x <= b:
                                s[indx] = wtx * .25
                            elif x > b:
                                pass

                            indx += 1

                    s_0 = np.zeros((nep, 2))
                    # print(f's_0: {s_0}')
                    s_0[0, :] = [ecrd_eles[0, 0], ecrd_eles[0, 1]]
                    # print(f's_0: {s_0}')

                    s_0[1:, 0] = s_0[0, 0] + xl[1:] * cosa
                    s_0[1:, 1] = s_0[0, 1] + xl[1:] * cosb

                    s_p = np.copy(s_0)

                    s_p[:, 0] += s * cosb
                    s_p[:, 1] -= s * cosa

                    lines_vertical = {}
                    for i in np.arange(nep):
                        parametro_arrow = [s_p[i, 0], s_p[i, 1],
                                 s_0[i, 0] - s_p[i, 0], s_0[i, 1] - s_p[i, 1],
                                 # width = 0.005,
                                 lw, #lw
                                 0.1 * sfac, #head_width
                                 0.2 * sfac, #head_length
                                 # head_starts_at_zero=True,  # default False
                                 # overhang=0.5,
                                 'r', #fc 
                                 'r', #ec
                                 True, #length_includes_head 
                                 'full', #shape
                                 'round'] #joinstyle

                        lines_vertical[i] = parametro_arrow

                    parametro_plot = [[s_p[0, 0],
                                       s_p[-1, 0]],
                                       [s_p[0, 1], 
                                        s_p[-1, 1]], 'r', 1]
                    parametro_text_01 =[ s_p[0, 0],
                                      s_p[0, 1],
                                      text_string_inicial, 'bottom', 'center', 'r']
                    parametro_text_02 =[ s_p[-1, 0],
                                      s_p[-1, 1],
                                      text_string_final, 'bottom', 'center', 'r']
                    
                    
                    parametro_arrow = {}
                    if qxi != 0 or qxj != 0:
                        sa = np.zeros((5, 2))
                        sa[0, :] = [ecrd_eles[0, 0], ecrd_eles[0, 1]]
                        sa[1:, 0] = sa[0, 0] + xl3[1:] * cosa
                        sa[1:, 1] = sa[0, 1] + xl3[1:] * cosb

                        for i, xl in enumerate(xl3[:-1]):
                            parametro_arrow[i] = [sa[i, 0], sa[i, 1],
                                     sa[i+1, 0]-sa[i, 0], sa[i+1, 1]-sa[i, 1],
                                     0.01*L, #width
                                     'm', 'm', #fc='r', ec='r',
                                     True, 'full'] #length_includes_head, shape
                    
                    parametros[0] = ele_load_type
                    parametros[1] = lines_vertical
                    parametros[2] = parametro_plot
                    parametros[3] = parametro_text_01
                    parametros[4] = parametro_text_02
                    parametros[5] = parametro_arrow

    return parametros

def bar_length(ecrd):
    Lxyz = ecrd[1, :] - ecrd[0, :]
    L = np.sqrt(Lxyz @ Lxyz)

    return L
def _plot_model_2d(modelo, node_labels, element_labels, offset_nd_label, axis_off,
                   fig_wi_he, fig_lbrt, nodes_only, fmt_model,
                   fmt_model_nodes_only, node_supports, gauss_points, fmt_gauss_points,
                   fmt_model_truss, truss_node_offset, ax, ax_=None):

    if not ax:
        if fig_wi_he:
            fig_wi, fig_he = fig_wi_he
            fig, ax = plt.subplots(figsize=(fig_wi / 2.54, fig_he / 2.54))
        else:
            fig, ax = plt.subplots()

        if fig_lbrt:
            fleft, fbottom, fright, ftop = fig_lbrt
            fig.subplots_adjust(left=fleft, bottom=fbottom, right=fright, top=ftop)
    else:
        ax = ax_

    max_x_crd, max_y_crd, max_crd = -np.inf, -np.inf, -np.inf

    node_tags = modelo.no.pos.keys()

    ele_tags = modelo.elem.elem.keys()

    # nodes only in the OpenSees domain
    if len(ele_tags) == 0 or nodes_only:
        for node_tag in node_tags:
            coordx = modelo.no.pos[node_tag][0]
            coordy = modelo.no.pos[node_tag][1]
            ax.plot(coordx,
                    coordy,
                    **fmt_model_nodes_only)
            if node_labels:
                ax.text(coordx,
                        coordy,
                        f'{node_tag}', va='bottom', ha='left', color='blue')

        ax.axis('equal')
        ax.grid(False)

        return ax

    for node_tag in node_tags:
        x_crd = modelo.no.pos[node_tag][0]
        y_crd = modelo.no.pos[node_tag][1]
        if x_crd > max_x_crd:
            max_x_crd = x_crd
        if y_crd > max_y_crd:
            max_y_crd = y_crd

    max_crd = np.amax([max_x_crd, max_y_crd])
    _offset = 0.005 * max_crd
    _offnl = 0.003 * max_crd

    # 0. first print node labels
    if node_labels:
        for j, node_tag in enumerate(node_tags):
            # xycrd = ops.nodeCoord(node_tag)
            if not offset_nd_label == 'above':
                offset_nd_label_x, offset_nd_label_y = _offnl, _offnl
                va = 'bottom'
                # va = 'center'
                ha = 'left'
            else:
                offset_nd_label_x, offset_nd_label_y = 0.0, _offnl
                va = 'bottom'
                ha = 'center'
            coordx = modelo.no.pos[node_tag][0]
            coordy = modelo.no.pos[node_tag][1]
            ax.text(coordx+offset_nd_label_x,
                    coordy+offset_nd_label_y,
                    f'{node_tag}', va=va, ha=ha, color='blue')

    for i, ele_tag in enumerate(ele_tags):
        ele_classtag = 3 #ops.getEleClassTags(ele_tag)[0]

        if (ele_classtag == EleClassTag.ElasticBeam2d):

            nen = 2
            ele_node_tags = modelo.elem.elem[ele_tag]
            ecrd_nodes = np.zeros((nen, 2))
            for i, ele_node_tag in enumerate(ele_node_tags):
                ecrd_nodes[i, :] = modelo.no.pos[ele_node_tag]

            ecrd_eles = np.copy(ecrd_nodes)

            ele_offsets = [0., 0., 0., 0., 0., 0.]#np.array(ops.eleResponse(ele_tag, 'offsets'))
            nz_offsets = np.nonzero(ele_offsets)[0]  # tuple of arrays
            if np.any(nz_offsets):
                # modify ecrd_eles
                ecrd_eles[:, 0] += ele_offsets[[0, 3]]
                ecrd_eles[:, 1] += ele_offsets[[1, 4]]
                ax.plot([ecrd_nodes[0, 0], ecrd_eles[0, 0]],
                        [ecrd_nodes[0, 1], ecrd_eles[0, 1]],
                        **fmt_model_rigid_offset)
                ax.plot([ecrd_nodes[1, 0], ecrd_eles[1, 0]],
                        [ecrd_nodes[1, 1], ecrd_eles[1, 1]],
                        **fmt_model_rigid_offset)

            else:
                pass

            ax.plot(ecrd_eles[:, 0], ecrd_eles[:, 1], **fmt_model)

            if gauss_points:
                Lgps = [] #ops.eleResponse(ele_tag, 'integrationPoints')
                for Lgpi in Lgps:
                    dxi = (ecrd_eles[1, 0] - ecrd_eles[0, 0]) * Lgpi / bar_length(ecrd_eles)
                    dyi = (ecrd_eles[1, 1] - ecrd_eles[0, 1]) * Lgpi / bar_length(ecrd_eles)
                    ax.plot(ecrd_eles[0, 0] + dxi, ecrd_eles[0, 1] + dyi, **fmt_gauss_points)

            # location of label
            xt = sum(ecrd_eles[:, 0]) / nen
            yt = sum(ecrd_eles[:, 1]) / nen

            if element_labels:
                if ecrd_eles[1, 0] - ecrd_eles[0, 0] == 0:
                    va = 'center'
                    ha = 'left'
                    offset_x, offset_y = _offset, 0.0
                elif ecrd_eles[1, 1] - ecrd_eles[0, 1] == 0:
                    va = 'bottom'
                    ha = 'center'
                    offset_x, offset_y = 0.0, _offset
                else:
                    va = 'bottom'
                    ha = 'left'
                    offset_x, offset_y = 0.03, 0.03

                ax.text(xt+offset_x, yt+offset_y, f'{ele_tag}', va=va, ha=ha,
                        color='red')
         

    if node_supports:
        plot_suportes(modelo, node_tags, ax)

    # ax.axis('equal')
    # ax.grid(False)

    return ax

def plot_model(modelo, node_labels=1, element_labels=1, offset_nd_label=False,
               axis_off=0, az_el=az_el, fig_wi_he=False,
               fig_lbrt=False, local_axes=True, nodes_only=False,
               fmt_model=fmt_model,
               fmt_model_nodes_only=fmt_model_nodes_only,
               node_supports=True, gauss_points=True,
               fmt_gauss_points=fmt_gauss_points,
               fmt_model_truss=fmt_model_truss,
               truss_node_offset=0.96, ax=False, ax_ = None):
    

    # az_el - azimut, elevation used for 3d plots only
    node_tags = modelo.no.pos
    ndim = 2 #ops.getNDM()[0]

    if ndim == 2:
        ax = _plot_model_2d(modelo, node_labels, element_labels,
                            offset_nd_label, axis_off, fig_wi_he,
                            fig_lbrt, nodes_only, fmt_model,
                            fmt_model_nodes_only, node_supports,
                            gauss_points, fmt_gauss_points,
                            fmt_model_truss, truss_node_offset, ax, ax_)
        if axis_off:
            ax.axis('off')

    else:
        print(f'\nWarning! ndim: {ndim} not supported yet.')

    # plt.show()  # call this from main py file for more control
    return ax