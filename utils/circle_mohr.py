import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from modules.tensoes import tensoes_principais, transformar_tensoes


class CirculoDeMohr:

    # =====================================================
    # CONSTRUTOR
    # =====================================================

    def __init__(self, sigma_x, sigma_y, tau_xy):

        self.sigma_x = sigma_x
        self.sigma_y = sigma_y
        self.tau_xy = tau_xy

        self.sigma_m = (sigma_x + sigma_y) / 2
        self.sigma_1, self.sigma_2, self.tau_max, self.theta_p = tensoes_principais(
            sigma_x, sigma_y, tau_xy
        )
        self.R = self.tau_max


    # =====================================================
    # TRANSFORMAÇÃO DE TENSÕES
    # =====================================================

    def transformar_tensoes(self, angulo=None):
        """Retorna (sigma_x', sigma_y', tau_x'y', theta_rad)."""
        theta_graus = self.theta_p if angulo is None else float(angulo)
        sx, sy, tau = transformar_tensoes(
            self.sigma_x, self.sigma_y, self.tau_xy, theta_graus
        )
        return sx, sy, tau, np.radians(theta_graus)

    # =====================================================
    # DESENHAR SETAS DE TENSÃO
    # =====================================================

    def desenhar_seta(
            self,
            ax,
            origem,
            vetor,
            texto='',
            deslocamento=(0, 0)
    ):

        ax.arrow(
            origem[0],
            origem[1],
            vetor[0],
            vetor[1],
            head_width=0.08,
            length_includes_head=True,
            linewidth=2
        )

        ax.text(
            origem[0] + vetor[0] + deslocamento[0],
            origem[1] + vetor[1] + deslocamento[1],
            texto,
            fontsize=10
    )
  

    # =====================================================
    # DESENHAR ELEMENTO
    # =====================================================

    def desenhar_elemento(
            self,
            ax,
            angulo=0,
            titulo='Element', 
            sigma_x=0, 
            sigma_y=0, 
            tau_xy=0,
            rot = False
            ):

        # -------------------------------
        # Geometria do elemento
        # -------------------------------

        pontos = np.array([
            [-1, -1],
            [ 1, -1],
            [ 1,  1],
            [-1,  1]
        ])

        theta = np.radians(angulo)

        # Matriz de rotação
        matriz_rot = np.array([
            [np.cos(theta), -np.sin(theta)],
            [np.sin(theta),  np.cos(theta)]
        ])

        # Rotaciona elemento
        pontos_rot = pontos @ matriz_rot.T

        # Cria polígono
        elemento = Polygon(
            pontos_rot,
            closed=True,
            fill=True,
            linewidth=2
        )

        ax.add_patch(elemento)

        # =================================================
        # DIREÇÕES LOCAIS
        # =================================================

        ex = np.array([
            np.cos(theta),
            np.sin(theta)
        ])

        ey = np.array([
            -np.sin(theta),
            np.cos(theta)
        ])

        # =================================================
        # CENTROS DAS FACES
        # =================================================
        face_direita = [0, 0]
        face_esquerda = [0, 0]
        face_superior = [0, 0]
        face_inferior = [0, 0]

        
        if not rot:
            afastamento_vert = 1.1
            afastamento_hor = 1.8
        else:
            afastamento_vert = 1.2
            afastamento_hor = 1.1

        if sigma_x > 0:
            texto_dir = f'{sigma_x:.2f}'
            face_direita = ex * afastamento_hor
            face_esquerda = -ex * afastamento_hor
        else:
            texto_dir = f'{-sigma_x:.2f}'
            face_direita = -ex * afastamento_hor
            face_esquerda = ex * afastamento_hor

        if sigma_y > 0:
            texto_sup = f'{sigma_y:.2f}'
            face_superior = ey * afastamento_vert
            face_inferior = -ey * afastamento_vert
        else:
            texto_sup = f'{-sigma_y:.2f}'
            face_superior = -ey * afastamento_vert
            face_inferior = ey * afastamento_vert

        # =================================================
        # TENSÕES NORMAIS
        # =================================================

        self.desenhar_seta(
            ax,
            face_direita,
            0.7 * ex,
            # f'{-self.sigma_x:.2f}',
        )

        self.desenhar_seta(
            ax,
            face_esquerda,
            -0.7 * ex,
            texto_dir,
            deslocamento=(0, .1)
        )

        self.desenhar_seta(
            ax,
            face_superior,
            0.7 * ey,
            texto_sup,
            deslocamento=(-0.95,-.2)
        )

        self.desenhar_seta(
            ax,
            face_inferior,
            -0.7 * ey,
        )

        # =================================================
        # TENSÕES CISALHANTES
        # =================================================

        afastamento_hor_tau = 1.2
        afastamento_vert_tau = 1.1

        if tau_xy > 0:
            texto_tau = f'{tau_xy:.2f}'
            face_direita_tau = -ex * afastamento_hor_tau
            face_esquerda_tau = ex * afastamento_hor_tau
            face_superior_tau = ey * afastamento_vert_tau
            face_inferior_tau = -ey * afastamento_vert_tau
        else:
            texto_tau = f'{-tau_xy:.2f}'
            face_direita_tau = ex * afastamento_hor_tau
            face_esquerda_tau = -ex * afastamento_hor_tau
            face_superior_tau = -ey * afastamento_vert_tau
            face_inferior_tau = ey * afastamento_vert_tau

   

        self.desenhar_seta(
            ax,
            face_superior_tau - 0.4 * ex,
            0.8 * ex,
        )

        self.desenhar_seta(
            ax,
            face_inferior_tau + 0.4 * ex,
            -0.8 * ex,
        
        )

        self.desenhar_seta(
            ax,
            face_direita_tau - 0.4 * ey,
            -0.8 * ey,
            texto_tau,
            deslocamento=(0.2, 0.1)
        )

        self.desenhar_seta(
            ax,
            face_esquerda_tau + 0.4 * ey,
            0.8 * ey,
        )

        # =================================================
        # CONFIGURAÇÕES
        # =================================================

        ax.set_xlim(-3, 3)
        ax.set_ylim(-3, 3)

        ax.set_aspect('equal')
        ax.grid(False)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(titulo)

    # =====================================================
    # PLOTAGEM COMPLETA
    # =====================================================

    def plotar(self, angulo_interesse = None, sigma_x=None, sigma_y=None, tau_xy=None):

        # Tensões transformadas
        sigma_theta_x, sigma_theta_y, tau_theta, theta = \
            self.transformar_tensoes(
                angulo_interesse)

        if angulo_interesse is None:
            angulo_interesse = round(np.degrees(theta), 2)

        print(f'Ângulo de interesse: {angulo_interesse:.2f}°')
        # =================================================
        # FIGURA
        # =================================================

        fig = plt.figure(figsize=(16, 8))

        # =================================================
        # CÍRCULO DE MOHR
        # =================================================

        ax1 = fig.add_subplot(121)
        #Inverter eixo y
        ax1.invert_yaxis()
        # ax1.set_xticks([])
        # ax1.set_yticks([])

        theta = np.linspace(
            0,
            2 * np.pi,
            1000
        )

        x = self.sigma_m + self.R * np.cos(theta)
        y = self.R * np.sin(theta)

        # Desenha círculo
        ax1.plot(
            x,
            y,
            linewidth=1.5,
            label="MOHR'S CIRCLE"
        )

        # Centro
        ax1.plot(
            self.sigma_m,
            0,
            'ko',
            label='Center'
        )

        # Estado inicial
        ax1.plot(
            self.sigma_x,
            self.tau_xy,
            'ro',
            label='Initial State'
        )

        ax1.plot(
            self.sigma_y,
            -self.tau_xy,
            'bo'
        )

        # Tensões principais
        ax1.plot(
            self.sigma_1,
            0,
            'gs',
            markersize=8,
            label='σ1'
        )

        ax1.plot(
            self.sigma_2,
            0,
            'ms',
            markersize=8,
            label='σ2'
        )

        # Ponto transformado
        ax1.plot(
            sigma_theta_x,
            tau_theta,
            'c*',
            markersize=15,
            label=f'θ = {angulo_interesse}°'
        )

        # Linha auxiliar
        ax1.plot(
            [self.sigma_m, sigma_theta_x],
            [0, tau_theta],
            '--'
        )

        # Eixos
        ax1.axhline(
            0,
            color='black'
        )

        ax1.axvline(
            0,
            color='black'
        )

        ax1.grid(False)

        ax1.set_aspect('equal')

        ax1.set_title(
            'Mohr\'s Circle'
        )

        ax1.set_xlabel(
            'Normal Stress σ'
        )

        ax1.set_ylabel(
            'Shear Stress τ'
        )

        # ax1.legend()

        # =================================================
        # ELEMENTO ORIGINAL
        # =================================================

        ax2 = fig.add_subplot(222)

        self.desenhar_elemento(
            ax2,
            angulo=0,
            titulo='Original Element',
            sigma_x=self.sigma_x,
            sigma_y=self.sigma_y,
            tau_xy=self.tau_xy
        )

        # =================================================
        # ELEMENTO ROTACIONADO
        # =================================================

        ax3 = fig.add_subplot(224)

        self.desenhar_elemento(
            ax3,
            angulo=angulo_interesse,
            titulo=f'Rotated Element ({angulo_interesse}°)',
            sigma_x=sigma_theta_x,
            sigma_y=sigma_theta_y,
            tau_xy=tau_theta,
            rot=True
        )

        # =================================================
        # EXIBIÇÃO
        # =================================================

        # =================================================
        # RESULTADOS
        # =================================================
        
        print('\n========== RESULTADOS ==========')
        
        print(f'σm       = {self.sigma_m:.2f}')
        print(f'R        = {self.R:.2f}')

        print(f'σ1       = {self.sigma_1:.2f}')
        print(f'σ2       = {self.sigma_2:.2f}')

        print(f'τmax     = {self.tau_max:.2f}')

        print(f'θp       = {self.theta_p:.2f}°')

        print('\n====== TENSÕES TRANSFORMADAS ======')

        print(f'Ângulo   = {angulo_interesse}°')

        print(f'σ_xθ       = {sigma_theta_x:.2f}')
        print(f'σ_yθ       = {sigma_theta_y:.2f}')
        print(f'τθ       = {tau_theta:.2f}')

        # plt.tight_layout()
        plt.show()

        


# =========================================================
# PROGRAMA DE DEMONSTRAÇÃO (somente execução direta)
# =========================================================
if __name__ == "__main__":

    print('======= MOHR\'S CIRCLE =======')

    sigma_x = 0.22 #float(input('Digite σx: '))
    sigma_y = 0 #float(input('Digite σy: '))
    tau_xy = 0.35 #float(input('Digite τxy: '))

    # angulo = float(
    #     input(
    #         'Digite o ângulo de interesse (graus): '
    #     )
    # )

    angulo = 30

    # Cria objeto
    mohr = CirculoDeMohr(
        sigma_x,
        sigma_y,
        tau_xy
    )

    # Executa análise
    mohr.plotar(angulo, sigma_x=sigma_x, sigma_y=sigma_y, tau_xy=tau_xy)