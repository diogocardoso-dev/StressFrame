from modules.recursos_avancados import calcular_secao_tensao, SecaoPropriedade
from modules.calc_esforcos.calc_esforcos import *
import numpy as np
from matplotlib.patches import Polygon, Circle, Arc

class Secao:

    def propriedades(self):

        p = {}

        if p['tipo'] == "retangular":
            b, h = p["b"], p["h"]
            A = b * h
            I = b * h**3 / 12
            return A, I

        if p['tipo'] == "circular":
            D = p["d"]
            R = D / 2
            A = np.pi * R**2
            I = np.pi * R**4 / 4
            return A, I

        if p['tipo'] == "tubular":
            Re, Ri = p["Re"], p["Ri"]

            if not 0 <= Ri < Re:
                raise ValueError("Raios inválidos.")

            A = np.pi * (Re**2 - Ri**2)
            I = np.pi * (Re**4 - Ri**4) / 4
            return A, I
        
        if p['tipo'] == "generico":
            A , I = p["A"], p["I"]

            if A <= 0  or I <= 0:
                raise ValueError("Valores inválidos.")

            return A, I

        raise ValueError("Tipo de seção desconhecido.")

    def tensoes(self, modelo, N, V, M, y, barra):

        A, I = modelo.prop_secao.secao_elem[barra]
        p = modelo.prop_secao.dict_secao[barra]
        A *= 10**6   #mm²
        I *= 10**12  #mm^4
        N *= 10**3   #N
        V *= 10**3   #N
        M *= 10**6   #Nmm
        y *= 10**3
        sigma_x = ( N / A) - (M * y) / I  #TODO: VERIFICAR A UNIDADE NO SI
        sigma_y = 0.0                   #TODO: CONSIDERAR A VIGA DE TIMOSHENKO

        if p["tipo"] == "retangular":
            h = p["h"] * 1000

            if abs(y) > h / 2:
                raise ValueError("Ponto fora da seção.")

            tau_xy = ((3 * V) / (2 * A)) * (1 - (4 * y**2) / h**2)                              

        elif p['tipo'] == "circular":

            D = p["d"] * 1000
            R = D / 2

            if abs(y) > R:
                raise ValueError("Ponto fora da seção.")

            tau_xy = (
                4 * V / (3 * A)
                * (1 - y**2 / R**2)
            )

        elif p['tipo'] == "tubular":

            Re, Ri = p["Re"], p["Ri"]

            if abs(y) > Re:
                raise ValueError("Ponto fora da seção.")

            Q = (2 / 3) * (
                max(Re**2 - y**2, 0)**1.5
                - max(Ri**2 - y**2, 0)**1.5
            )

            b = 2 * (
                np.sqrt(max(Re**2 - y**2, 0))
                - np.sqrt(max(Ri**2 - y**2, 0))
            )

            # Limite da expressão na borda externa
            tau_xy = V * Q / (I * b) if b > 1e-12 else 0.0

        return sigma_x, sigma_y, tau_xy
    
    def transformar_tensoes(self, sx, sy, txy, theta):

        ang = np.radians(theta)

        c = np.cos(2 * ang)
        s = np.sin(2 * ang)

        sx_linha = (
            (sx + sy) / 2
            + ((sx - sy) / 2) * c
            + txy * s
        )

        sy_linha = (
            (sx + sy) / 2
            - ((sx - sy) / 2) * c
            - txy * s
        )

        tau_linha = (
            ((sx - sy) / 2) * s
            - txy * c
        )

        return sx_linha, sy_linha, tau_linha


    def mohr(self, sigma_x, sigma_y, tau_xy):

        centro = (sigma_x + sigma_y) / 2

        raio = np.hypot(
            (sigma_x - sigma_y) / 2,
            tau_xy
        )

        sigma_1 = centro + raio
        sigma_2 = centro - raio

        # 1. Ângulos principais (graus)
        theta_p1 = 0.5 * np.degrees(np.arctan2(2 * tau_xy, sigma_x - sigma_y))  # Plano de sigma_1
        theta_p2 = theta_p1 + 90.0 if theta_p1 <= 0 else theta_p1 - 90.0       # Plano de sigma_2

        # 2. Ângulos de cisalhamento máximo (graus)
        theta_s1 = theta_p1 - 45.0  # Plano de +tau_max (sentido horário a partir de sigma_1)
        theta_s2 = theta_p1 + 45.0  # Plano de -tau_max (ortogonal a theta_s1)

        return sigma_1, sigma_2, raio, theta_p1, theta_p2, theta_s1, theta_s2, centro

    def mostrar_resultados(self, sx, sy, txy, theta):

        sxp, syp, txyp = self.transformar_tensoes(
            sx, sy, txy, theta
        )

        centro = (sx + sy) / 2

        raio = np.sqrt(
            ((sx - sy) / 2)**2 + txy**2
        )

        print("\n========== ESTADO DE TENSOES ==========")

        print(f"σx  = {sx:.6f} MPa")
        print(f"σy  = {sy:.6f} MPa")
        print(f"τxy = {txy:.6f} MPa")

        print("\n========== TRANSFORMACAO ==========")

        print(f"Angulo = {theta:.2f} graus")
        print(f"σx' = {sxp:.6f} MPa")
        print(f"σy' = {syp:.6f} MPa")
        print(f"τx'y' = {txyp:.6f} MPa")

        print("\n========== CIRCULO DE MOHR ==========")

        print(f"Centro = {centro:.6f} MPa")
        print(f"Raio = {raio:.6f} MPa")
        print(f"σ1 = {centro + raio:.6f} MPa")
        print(f"σ2 = {centro - raio:.6f} MPa")
        print(f"τmax = {raio:.6f} MPa")

secao = Secao()

def calculo_tensoes(modelo, resultado, barra, x, y, theta_graus=0):
    comprimento = float(modelo.elem.Lelem[barra])
    if not 0 <= float(x) <= comprimento:
        raise ValueError(f"x deve estar entre 0 e {comprimento}.")
    forcas_internas = esforcos_internos(modelo,resultado,barra,x)

    N, V, M = forcas_internas['N'][0], forcas_internas['V'][0], forcas_internas['M'][0]

    sx, sy, txy = secao.tensoes(modelo,N, V, M, y, barra)
    s1, s2, tmax , theta_p1, theta_p2, theta_s1, theta_s2, centro = secao.mohr(sx,sy,txy)
    sxp, syp, txyp = secao.transformar_tensoes(
            sx, sy, txy, theta_graus)

    # secao.mostrar_resultados(sx, sy, txy, theta_p)

    return {"N"       : N,
            "V"       : V,
            "M"       : M,
            "sx"      : sx, 
            "sy"      : sy,
            "txy"     : txy,
            "s1"      : s1,
            "s2"      : s2,
            "tau_max" : tmax,
            "theta_p1": theta_p1,
            "theta_p2": theta_p2,
            "theta_s1": theta_s1,
            "theta_s2": theta_s2,
            "sxp"     : sxp,
            "syp"     : syp,
            "txyp"    : txyp,
            "media"   : centro,
            "raio"    : tmax,
            "tau_max_plano":tmax}


def desenhar_mohr(ax, sx, sy, txy, theta):

    centro = (sx + sy) / 2

    raio = np.sqrt(
        ((sx - sy) / 2)**2 + txy**2
    )
    theta_p = 0.5 * np.degrees(np.arctan2(2 * txy, sx - sy))

    # Tensoes principais
    s1 = centro + raio
    s2 = centro - raio

    # Tensao transformada
    sxp, syp, txyp = secao.transformar_tensoes(
        sx, sy, txy, theta
    )

    # Circulo
    ax.clear()

    tam_ponto = 15
    tam_ponto_p = 20
    lw = .6

    circulo = Circle(
        (centro, 0),
        raio,
        fill=False,
        color='black',
        linewidth = lw
    )

    ax.add_patch(circulo)

    # Centro
    ax.scatter(
        centro, 0,
        color='black',
        marker='o',
        s=tam_ponto
    )

    # Tensoes principais
    ax.scatter(
        [s1, s2], [0, 0],
        color=['red', 'red'],
        s=tam_ponto_p,
        zorder=5
    )

    ax.text(
            s1,0,
            'σ1',
            va = 'bottom',
            ha='left',
            fontsize=9
        )
    
    ax.text(
            s2,0,
            'σ2',
            va = 'bottom',
            ha='right',
            fontsize=9
        )

    # Estado inicial
    ax.scatter(
        [sx, sy],
        [-txy, txy],
        color=['blue', 'blue'],
        s=tam_ponto_p,
        zorder=5
    )

    ax.plot(
            [sx, sy],
            [-txy, txy],
            '-',
            color="#878787",
            linewidth=lw
        )
    
    ax.text(
            sx, -txy,
            'A',
            va = 'bottom',
            ha='right',
            fontsize=9
            )
    
    ax.text(
            sy, txy,
            'B',
            va = 'bottom',
            ha='left',
            fontsize=9
            )

    # Estado transformado
    ax.scatter(
        sxp, txyp,
        color='green',
        edgecolors='black',
        s=tam_ponto,
        zorder=6
    )

    ax.scatter(
        [sx, sy],
        [0, 0],
        color = 'blue',
        marker='o',
        s=tam_ponto,
        zorder=6
    )
    #Texto sxp
    ax.text(
            sxp, 0,
            'σθ',
            va = 'top',
            ha='center',
            fontsize=9
            )
    #Texto txyp
    ax.text(
            sxp, txyp/2,
            'τθ',
            va = 'center',
            ha='left',
            fontsize=9
            )

    # Linha radial
    ax.plot(
        [centro, sxp],
        [0, txyp],
        '-',
        color='#878787',
        linewidth=lw
    )

    #Linha A - σx
    ax.plot(
            [sx, sx],
            [0, -txy],
            '-',
            color='#878787',
            linewidth=.5
        )
    
    #Linha B - σy
    ax.plot(
            [sy, sy],
            [0, txy],
            '-',
            color='#878787',
            linewidth=lw
        )
    
    #Linha τ máximo
    ax.plot(
            [centro, centro],
            [0, raio],
            '-',
            color='#878787',
            linewidth=lw
            )
    
    ax.text(
            centro, raio/2,
            'τmáx',
            va = 'center',
            ha='right',
            fontsize=9
            )
    
    #Linha x - (sxp, txyp)
    ax.plot(
            [sxp, sxp],
            [0, txyp],
            '-',
            color="#0D0D0D",
            linewidth=lw
            )

    #Pólo
    ax.scatter(
            sy, -txy,
            color = 'black',
            marker='o',
            s=tam_ponto,
            zorder=6
        )
    #Linha do pólo até as tensões transformadas
    ax.plot(
        [sy,sxp],
        [-txy,txyp],
        '--',
        color = "#41CE1A",
        lw = lw
        )
    #Linha do pólo até o s1
    ax.plot(
        [sy,s1],
        [-txy,0],
        '--',
        color = "#ff0000",
        lw = lw
        )
    
    ax.plot(    
        [sy,sx],
        [-txy,-txy],
        color = '#878787',
        lw = lw
        )

    #Arcos theta p
    arco_theta_p = Arc(
                    (sy, -txy),
                    width=raio//2, 
                    height=raio/2, 
                    angle=0,
                    theta1=0,
                    theta2=theta_p,
                    lw=lw, 
                    color="#878787")

    ax.add_patch(arco_theta_p)
    
    #Arcos theta
    arco_theta = Arc(
                    (sy, -txy),
                    width=raio//2, 
                    height=raio//2, 
                    angle=0,
                    theta1=0,
                    theta2=theta,
                    lw=lw, 
                    color="#878787")

    ax.add_patch(arco_theta)
    
    #Arcos theta
    arco_2theta = Arc(
                    (centro, 0),
                    width=raio//2, 
                    height=raio//2, 
                    angle=0,
                    theta1=-2*theta_p,
                    theta2=2*theta,
                    lw=lw, 
                    color="#878787")

    ax.add_patch(arco_2theta)
    
    #Arcos 2theta p
    arco_2thetap = Arc(
                    (centro, 0),
                    width=raio//2, 
                    height=raio//2, 
                    angle=0,
                    theta1=-2*theta_p,
                    theta2=0,
                    lw=lw, 
                    color="#878787")

    ax.add_patch(arco_2thetap)

    # ax.set_title("Círculo de Mohr")
    # ax.set_xlabel("Tensão Normal σ (MPa)")
    # ax.set_ylabel("Tensão Cisalhante τ (MPa)")

    #Eixo
    # Garante que os eixos cubram todo o círculo com folga (tanto positivo quanto negativo)
    x_min = min(0, centro - raio) - 1
    x_max = max(0, centro + raio, sx) + 1
    y_lim = raio + 1

    ax.axhline(0, color='#000000', linewidth=.9)
    ax.axvline(0, color='#000000', linewidth=.9)
    
    ax.text(x_max, 0, " σ", fontsize=10, ha="left", va="center")

    ax.text(0, y_lim, " τ", fontsize=10, ha="left", va="center")
    
    ax.set_aspect("equal", adjustable = 'datalim')
    ax.autoscale_view()
    #Desabilitar números nos eixos
    ax.xaxis.set_ticklabels([])
    ax.yaxis.set_ticklabels([])
    

# ==========================================================
# 6. ELEMENTO INFINITESIMAL ROTACIONADO
# ==========================================================

def desenhar_elemento(ax, sx, sy, txy, theta):

    ax.clear()

    ang = np.radians(theta)

    # Vetores dos eixos locais
    ex = np.array([np.cos(ang), np.sin(ang)])
    ey = np.array([-np.sin(ang), np.cos(ang)])

    # Dimensoes geometricas do elemento
    largura = 2
    altura = 2

    centro = np.array([0.0, 0.0])

    vertices = [
        centro - (largura / 2) * ex - (altura / 2) * ey,
        centro + (largura / 2) * ex - (altura / 2) * ey,
        centro + (largura / 2) * ex + (altura / 2) * ey,
        centro - (largura / 2) * ex + (altura / 2) * ey
    ]

    # Desenho do elemento
    poligono = Polygon(
        vertices,
        closed=True,
        fill=False,
        edgecolor='black',
        linewidth=1.5
    )

    ax.add_patch(poligono)

    # Escala visual das setas
    valores = [abs(sx), abs(sy), abs(txy)]
    escala =  1 / max(max(valores), 1e-9)

    # Componentes de tensao nas faces
    faces = [
        (ex, sx * ex, txy * ey, "σx'", "τx'y'"),
        (-ex, -sx * ex, -txy * ey, "σx'", "τx'y'"),
        (ey, sy * ey, txy * ex, "σy'", "τx'y'"),
        (-ey, -sy * ey, -txy * ex, "σy'", "τx'y'")
    ]

    for normal, tn, tt, label_n, label_t in faces:

        if np.linalg.norm(tn) > 1e-10:
            inicio = centro + normal * (
                largura/2 if abs(normal @ ex) > 0.5
                else altura/2
            )

            ax.annotate(
                "",
                xy=inicio + tn * escala,
                xytext=inicio,
                arrowprops=dict(
                    arrowstyle='->',
                    color='black',
                    lw=2
                )
            )

            fim = inicio + tn * escala

            ax.text(
                *(fim + 0.08 * normal),
                label_n,
                fontsize=9
            )

        if np.linalg.norm(tt) > 1e-10:
            inicio = centro + normal * (
                largura/2 if abs(normal @ ex) > 0.5
                else altura/2
            )

            ax.annotate(
                "",
                xy=inicio + tt * escala,
                xytext=inicio,
                arrowprops=dict(
                    arrowstyle='->',
                    color='darkgreen',
                    lw=2
                )
            )

            fim = inicio + tt * escala

            ax.text(
                *(fim + 0.08 * normal),
                label_t,
                fontsize=9,
                color='darkgreen'
            )

    # Eixos globais
    ax.annotate(
        "",
        xy=(1.9, 0),
        xytext=(0, 0),
        arrowprops=dict(arrowstyle='->', color='#000000', lw=.5)
    )

    ax.text(1.95, 0, "x", fontsize=10)

    ax.annotate(
        "",
        xy=(0, 1.9),
        xytext=(0, 0),
        arrowprops=dict(arrowstyle='->', color='#000000',lw=.5)
    )

    ax.text(0, 1.95, "y", fontsize=10)

    # Eixos rotacionados
    ax.annotate(
        "",
        xy=ex * 2.2,
        xytext=centro,
        arrowprops=dict(arrowstyle='->', color='red', lw=.5)
    )

    ax.text(*(ex * 2.3), "x'", color='red')

    ax.annotate(
        "",
        xy=ey * 2.2,
        xytext=centro,
        arrowprops=dict(arrowstyle='->', color='blue', lw=.5)
    )

    ax.text(*(ey * 2.3), "y'", color='blue')

    ax.set_title(f"Elemento Rotacionado ({theta:.2f}°)")
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_aspect('equal')
    #Desabilitar números nos eixos
    ax.xaxis.set_ticklabels([])
    ax.yaxis.set_ticklabels([])