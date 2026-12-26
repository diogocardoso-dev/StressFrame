import numpy as np

fmt_nodes = {'color': 'red', 'linestyle': 'None', 'linewidth': 1.2, 'marker': 's', 'markersize': 6}

# initial model
fmt_model = {'color': 'blue', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': '.', 'markersize': 6}
fmt_model_truss = {'color': 'green', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': 'o', 'markersize': 6, 'markerfacecolor': 'white'}
fmt_model_nodes_only = {'color': 'blue', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': '.', 'markersize': 6}
fmt_model_loads = {'color': 'black', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': '', 'markersize': 1}
fmt_model_rigid_offset = {'color': 'black', 'linestyle': 'solid', 'linewidth': 3.2, 'marker': '.', 'markersize': 1}

fmt_model_joint2d = {'color': 'black', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': '', 'markersize': 1}
fmt_model_secforce = {'color': 'black', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': '', 'markersize': 1}

# deformed model
fmt_defo = {'color': 'blue', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': '', 'markersize': 1}
fmt_defo_faces = {'linewidths': 1, 'edgecolors': 'k', 'alpha': 0.5}
fmt_defo_zeroLenght = {'color': 'blue', 'linestyle': 'dashed', 'linewidth': 1.2, 'marker': '*', 'markersize': 6, 'markerfacecolor': 'white'}

# undeformed model
fmt_undefo = {'color': 'green', 'linestyle': (0, (1, 5)), 'linewidth': 1.2, 'marker': '', 'markersize': 1}
fmt_undefo_faces = {'linewidths': 1, 'linestyles': 'dotted', 'edgecolors': 'g', 'facecolors': 'w', 'alpha': 0.5}

# section forces
fmt_secforce1 = {'color': "#34aaf4", 'linestyle': 'solid', 'linewidth': .2, 'marker': '',
                 'markersize': .2, 'solid_capstyle': 'round', 'solid_joinstyle': 'round',
                 'dash_capstyle': 'butt', 'dash_joinstyle': 'round'}
fmt_secforce2 = {'color': "#34aaf4", 'linestyle': 'solid', 'linewidth': 1.0, 'marker': '',
                 'markersize': 1, 'solid_capstyle': 'round', 'solid_joinstyle': 'round',
                 'dash_capstyle': 'butt', 'dash_joinstyle': 'round'}

fmt_secforce_tension = {'color': "#34aaf4", 'linestyle': 'solid', 'linewidth': 2.0, 'marker': '', 'markersize': 1}
fmt_secforce_compression = {'color': "#ff0000", 'linestyle': 'solid', 'linewidth': 2.0, 'marker': '', 'markersize': 1}

fmt_gauss_points = {'color': 'firebrick', 'linestyle': 'None', 'linewidth': 2.0, 'marker': 'X', 'markersize': 5}

#----------------CORES-----------------------
cor_barra_prop = "#062951"
cor_barra_prop_hover = "#062951"
cor_barra_status = "#062951"
cor_botao = "#0C3B71"
cor_letra_menu = "#0123FF"
cor_activebackground = "#B4B4F7"
cor_activeforeground = '#D71D1D'
cor_bg = "#FFFFFF"
cor_fg = "#0D76DF"
cor_corner = "#F81D1D"
cor_fg_retangulo = "#D3D6D9"
cor_corner_retangulo = "#F81D1D"


#-----------------FONTES----------------------
fonte_texto = ("Arial", 10)
fonte_cabecalho = ("Arial", 10, "bold")

#------------FUNÇÕES DE COMANDO-----------------
#Apenas números
def apenas_numeros(P):
        if P == "":
            return True
        if P == "-":
            return True
        return P.replace('.', '', 1).replace('-', '', 1).isdigit()


def coord_local_estrutura(xi, yi,theta,f, x, k):
    x_ = xi + x * np.cos(np.radians(theta)) - k * f * np.sin(np.radians(theta))
    y_ = yi + x * np.sin(np.radians(theta)) + k * f * np.cos(np.radians(theta))

    return x_, y_

def rotacao( u, v, theta):
    x = u * np.cos(np.radians(theta)) - v * np.sin(np.radians(theta))
    y = u * np.sin(np.radians(theta)) + v * np.cos(np.radians(theta))
    return x, y

#-------Unidade de medida------

#Força
unid_forca = {1:'kN',2:'N'}

#Momento
unid_momento = {1:'kNm',2:'Nm',3:'kNcm',4:'Ncm',5:'kNmm',6:'Nmm'}

#Carga distribuída
unid_carga_dist = {1:'kN/m',2:'N/m',3:'kN/cm',4:'N/cm',5:'kN/mm',6:'N/mm'}

#comprimento
unid_comprimento = {1:'m',2:'cm',3:'mm'}

#Deslocamento
unid_deslocamento = {1:'m',2:'cm',3:'mm'}

#Rotação
unid_rotacao = {1:'rad',2:'grau'}

#Secao_comprimento
unid_sec_comprimento = {1:'mm',2:'cm',3:'m'}

#Secao_area
unid_secao_area = {1:'mm²',2:'cm²',3:'m²'}

#Secao_inercia
unid_secao_inercia = {1:'mm^4',2:'cm^4:',3:'m^4:'}

#Elasticoidade
'''
kPa = kN / m^2
Pa = N / m^2
GPa = kN / mm^2
MPa = N / mm^2
'''
UNIDADE_PASCAL = {
            1:'kPa',
            2:'Pa',
            3:'MPa',
            4:'GPa'
            }


#RESTRIÇÕES NOS APOIOS
RESTRICOES = {
            0: [0, 0, 0],
            1: [0, 1, 0],
            2: [1, 1, 0],
            3: [1, 1, 1],
            4 :[1, 0, 0]}

#TIPO DE MATERIAIS E MÓDULOS DE ELASTICIDADE
MATERIAIS = {
            'Concreto': 25e+6,  #kN/m²
            'Aço'     : 205e+6, #kN/m²
            'Alumínio': 70e+6,  #kN/m²
            'Genérico': 100e+6  #kN/m²
            }

