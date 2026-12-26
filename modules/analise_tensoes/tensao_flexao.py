
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from matplotlib.widgets import Slider


# ==========================================================
# 1. DADOS DE ENTRADA
# ==========================================================

b = 100          # Base (mm)
h = 200          # Altura (mm)

N = -0.015          # Forca normal (kN)
V = 0.074           # Forca cortante (kN)
M = 0.114           # Momento fletor (kN.m)

y = -25.0           # Ponto acima da linha neutra (mm)
theta_inicial = 30.0

# ==========================================================
# 2. PROPRIEDADES GEOMETRICAS
# ==========================================================

A = b * h
Ix = b * h**3 / 12

# ==========================================================
# 3. CALCULO DAS TENSOES
# ==========================================================

def calcular_tensoes():

    # Conversao de unidades
    N_N = N * 1000
    V_N = V * 1000
    M_Nmm = M * 1e6

    # Tensao normal
    sigma_N = N_N / A
    sigma_M = -(M_Nmm * y) / Ix

    sigma_x = sigma_N + sigma_M

    # Tensao de cisalhamento
    tau_xy = (3 * V_N / (2 * A)) * (
        1 - (2 * y / h)**2
    )

    sigma_y = 0.0

    return sigma_x, sigma_y, tau_xy


# ==========================================================
# 4. TRANSFORMACAO DE TENSOES
# ==========================================================

def transformar_tensoes(sx, sy, txy, theta):

    ang = np.radians(theta)

    c = np.cos(2 * ang)
    s = np.sin(2 * ang)

    sx_linha = (
        (sx + sy) / 2
        + (sx - sy) / 2 * c
        + txy * s
    )

    sy_linha = (
        (sx + sy) / 2
        - (sx - sy) / 2 * c
        - txy * s
    )

    tau_linha = (
        -(sx - sy) / 2 * s
        + txy * c
    )

    return sx_linha, sy_linha, tau_linha


# ==========================================================
# 5. CIRCULO DE MOHR
# ==========================================================

def desenhar_mohr(ax, sx, sy, txy, theta):

    centro = (sx + sy) / 2

    raio = np.sqrt(
        ((sx - sy) / 2)**2 + txy**2
    )

    # Tensoes principais
    s1 = centro + raio
    s2 = centro - raio

    # Tensao transformada
    sxp, syp, txyp = transformar_tensoes(
        sx, sy, txy, theta
    )

    # Circulo
    ax.clear()

    circulo = Circle(
        (centro, 0),
        raio,
        fill=False,
        color='dodgerblue',
        linewidth=1
    )

    ax.add_patch(circulo)

    # Centro
    ax.scatter(
        centro, 0,
        color='black',
        marker='+',
        s=70
    )

    # Tensoes principais
    ax.scatter(
        [s1, s2], [0, 0],
        color=['green', 'red'],
        s=45,
        zorder=5
    )

    # Estado inicial
    ax.scatter(
        [sx, sy],
        [-txy, txy],
        color=['blue', 'purple'],
        s=45,
        zorder=5
    )

    # Estado transformado
    ax.scatter(
        sxp, -txyp,
        color='darkorange',
        edgecolors='black',
        s=55,
        zorder=6
    )

    ax.scatter(
        syp, txyp,
        color='magenta',
        marker='s',
        s=40,
        zorder=6
    )

    # Linha radial
    ax.plot(
        [centro, sxp],
        [0, -txyp],
        '--',
        color='green',
        linewidth=1
    )

    # Informacoes
    info = (
        f"θ = {theta:.1f}°\n"
        f"σ1 = {s1:.4f}\n"
        f"σ2 = {s2:.4f}\n"
        f"σx' = {sxp:.4f}\n"
        f"τx'y' = {txyp:.4f}"
    )

    ax.text(
        0.03, 0.97,
        info,
        transform=ax.transAxes,
        va='top',
        fontsize=9
    )

    ax.axhline(0, color='black', linewidth=0.8)
    ax.axvline(0, color='gray', linewidth=0.6)

    ax.set_title("Círculo de Mohr")
    ax.set_xlabel("Tensão Normal σ (MPa)")
    ax.set_ylabel("Tensão Cisalhante -τ (MPa)")

    ax.grid(True, alpha=0.4)
    ax.set_aspect('equal', adjustable='datalim')
    ax.autoscale_view()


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
    largura = 1.6
    altura = 1.2

    centro = np.array([0.0, 0.0])

    vertices = [
        centro - largura/2*ex - altura/2*ey,
        centro + largura/2*ex - altura/2*ey,
        centro + largura/2*ex + altura/2*ey,
        centro - largura/2*ex + altura/2*ey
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
    escala = 0.35 / max(max(valores), 1e-9)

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
                    lw=1.5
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
                    lw=1.5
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
        arrowprops=dict(arrowstyle='->', color='gray')
    )

    ax.text(1.95, 0, "x", fontsize=10)

    ax.annotate(
        "",
        xy=(0, 1.9),
        xytext=(0, 0),
        arrowprops=dict(arrowstyle='->', color='gray')
    )

    ax.text(0, 1.95, "y", fontsize=10)

    # Eixos rotacionados
    ax.annotate(
        "",
        xy=ex * 2.2,
        xytext=centro,
        arrowprops=dict(arrowstyle='->', color='red')
    )

    ax.text(*(ex * 2.3), "x'", color='red')

    ax.annotate(
        "",
        xy=ey * 2.2,
        xytext=centro,
        arrowprops=dict(arrowstyle='->', color='blue')
    )

    ax.text(*(ey * 2.3), "y'", color='blue')

    ax.set_title(f"Elemento Rotacionado ({theta:.1f}°)")
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.4)


# ==========================================================
# 7. RESULTADOS NUMERICOS
# ==========================================================

def mostrar_resultados(theta):

    sx, sy, txy = calcular_tensoes()

    sxp, syp, txyp = transformar_tensoes(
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


# ==========================================================
# 8. INTERFACE GRAFICA MATPLOTLIB
# ==========================================================

sx, sy, txy = calcular_tensoes()

fig, (ax1, ax2) = plt.subplots(
    1, 2,
    figsize=(13, 6)
)

plt.subplots_adjust(bottom=0.20, wspace=0.35)

# Desenho inicial
desenhar_mohr(
    ax1, sx, sy, txy, theta_inicial
)

sxp, syp, txyp = transformar_tensoes(
    sx, sy, txy, theta_inicial
)

desenhar_elemento(
    ax2, sxp, syp, txyp, theta_inicial
)

# Slider de angulo
ax_slider = plt.axes([0.25, 0.07, 0.50, 0.035])

slider = Slider(
    ax_slider,
    'Angulo θ (graus)',
    -180,
    180,
    valinit=theta_inicial,
    valstep=1
)


# ==========================================================
# 9. ATUALIZACAO AUTOMATICA
# ==========================================================

def atualizar(val):

    theta = slider.val

    sx, sy, txy = calcular_tensoes()

    desenhar_mohr(
        ax1, sx, sy, txy, theta
    )

    sxp, syp, txyp = transformar_tensoes(
        sx, sy, txy, theta
    )

    desenhar_elemento(
        ax2, sxp, syp, txyp, theta
    )

    fig.canvas.draw_idle()

    mostrar_resultados(theta)


slider.on_changed(atualizar)

# Resultados iniciais
mostrar_resultados(theta_inicial)

plt.show()
