from modules.analise_tensoes.secao import calculo_tensoes, desenhar_elemento, desenhar_mohr, secao
import tkinter as tk
from tkinter import ttk, messagebox,END
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.patches import Rectangle, Circle
from modules.calc_esforcos.calc_esforcos import *

class SecaoAnalise:
    def __init__(self):
        super().__init__()

    def get_elem_secao(self):
        self.elem_secao = self.fig.canvas.mpl_connect("pick_event", self.get_elemento)
        self.canvas.mpl_connect('button_press_event', self.cancelar_get_elemento)
    
    def cancelar_get_elemento(self, event):
        if event.button  ==  3:
            self.fig.canvas.mpl_disconnect(self.elem_secao)
    
    def get_elemento(self, event):
        elemento = event.artist
        
        # Pega apenas os objetos Line2D das barras (índices 8, 9 e 10)
        barras = list(self.editor.elemento_esforco.values())

        if elemento in barras:
            id_barra = barras.index(elemento) + 1
            if id_barra not in self.editor.id_elemento:
                self.editor.id_elemento.append(id_barra)
                elemento.set_color("blue")  # marca o elemento
                event.canvas.draw_idle()    # atualiza a cor na tela imediatamente

        
    def desativar_get_elemento(self):
        for id_elem in self.editor.id_elemento:
            self.editor.elemento_esforco[id_elem].set_color('red')
        self.editor.id_elemento.clear()
        self.canvas.draw_idle()
    
    def selecionar_ponto(self):
        if self.editor.elemento_ativado:
            self.desativar_desenho()
        
        if self.analise.resultado_atual(self.modelo) is None:
            messagebox.showinfo("Aviso", "Não há resultados de esforços internos disponíveis para análise.")
            return
        
        self.ponto_secao = self.fig.canvas.mpl_connect('button_press_event', self.get_elemento_proximo)
        self.get_elem_secao()

    def get_elemento_proximo(self, event):
        if event.button == 1 and self.editor.id_elemento != []:
            if event.xdata is None or event.ydata is None:
                return
            x,y = np.array([event.xdata, event.ydata])
            elemento_proximo = self.editor.id_elemento[0]
            x_local = 0.0
            distancia_minima = float('inf')

            if elemento_proximo in self.modelo.elem.elem.keys():
                coordx1, coordx2, coordy1, coordy2 = self.modelo.elem.coord_elem.get(elemento_proximo)
                if self.editor.snap_ativado:
                    x, y = self.snap_to_grid(event.xdata, event.ydata)
                else:
                    x, y = event.xdata, event.ydata

                pontoA = np.array([coordx1, coordy1])
                ponto_user = np.array([x, y])
                pontoB = np.array([coordx2, coordy2])

                # Calcular a distância do ponto do usuário à barra
                vetor=pontoB-pontoA
                comprimento = float(np.linalg.norm(vetor))
                if comprimento <= 0:
                    messagebox.showinfo('Aviso', f'Comprimento do elemento {elemento_proximo} inválido.')
                parametro = float(np.clip(np.dot(ponto_user-pontoA,vetor)/(comprimento**2),0,1))
                projetado = pontoA + parametro * vetor
                distancia = float(np.linalg.norm(ponto_user-projetado))
                if distancia < distancia_minima:
                    distancia_minima = distancia
                    x_local = parametro * comprimento
            if elemento_proximo is not None:
                self.popup_secao(elemento_proximo,x_local)

    def calcular_tensoes(self, id_barra, x, y, theta_graus=0):
        resultado = self.analise.resultado_atual(self.modelo)
        if resultado is None:
            raise ValueError("Execute a análise da estrutura atual primeiro.")
        return calculo_tensoes(self.modelo, resultado, id_barra, x, y, theta_graus)

    def mostrar_resultados(self, id_barra, x, y, theta):    
            try:
                r = self.calcular_tensoes(id_barra, x, y, theta)
            except ValueError as exc:
                messagebox.showerror('Erro', str(exc))
                return
            janela_resultado = tk.Toplevel(self.root)
            janela_resultado.title(f'Resultados | {id_barra} | x={x:.3f} m | y={y:.3f} m | N = {r["N"]:.2f} kN | V = {r["V"]:.2f} kN | M = {r["M"]:.2f} kNm')
            janela_resultado.title(f'Seleção da seção | {id_barra}')
            width = janela_resultado.winfo_screenwidth()
            janela_resultado.geometry(f"1280x760+{max(0, width//12)}+25")
            janela_resultado.resizable(False, False)
            janela_resultado.minsize(1120, 680)
            try:
                janela_resultado.state("zoomed")
            except:
                pass
            janela_resultado.transient(self.root)
            janela_resultado.grab_set()
            figura = Figure(figsize=(13, 6), dpi=100)
            axs = figura.subplots(1, 2)
            figura.subplots_adjust(bottom=0.18)

            sx, sy, txy = r['sx'], r['sy'], r['txy']

            # Desenho inicial
            desenhar_mohr(
                axs[0], sx, sy, txy, theta)

            sxp, syp, txyp = r['sxp'], r['syp'], r['txyp']

            desenhar_elemento(
                axs[1], sxp, syp, txyp, theta
            )

            grafico = FigureCanvasTkAgg(figura, master=janela_resultado)
            grafico.get_tk_widget().pack(fill='both', expand=True)
            info = (
                f"{id_barra} | x={x:.3f} m | y={y:.3f} m | θ={theta:.2f}°\n"
                f"N = {r['N']:.3f} kN | V = {r['V']:.3f} kN | M = {r['M']:.3f} kN·m\n"
                f"Tensões solicitantes: σx = {r['sx']:.3f} MPa | σy = {r['sy']:.3f} MPa | τxy = {r['txy']:.3f} MPa\n"
                f"Tensões principais: σ1 = {r['s1']:.3f} MPa | σ2 = {r['s2']:.3f} MPa\n"
                f"Ângulo do plano principal: θp1 = {r['theta_p1']:.3f}° | θp2 = {r['theta_p2']:.3f}°\n"
                f"Tensão de cisalhamento máximo: τmáx (plano) = {r['tau_max_plano']:.3f} MPa\n" f"Ângulo do plano da tensão de cisalhamento máxima: θs1 = {r['theta_s1']:.3f}° | θs2 = {r['theta_s2']:.3f}°\n"
                f"Tensão média: (Centro C do Círculo): {r['media']:.2f}\n"
                f"Tensões no plano inclinado: σx' = {r['sxp']:.3f} MPa | σy' = {r['syp']:.3f} MPa | τx'y' = {r['txyp']:.3f} MPa"
                )
            info_label = ttk.Label(janela_resultado, text=info, justify='center', font=('Consolas', 9, 'bold'))
            info_label.pack()
            self.desativar_get_elemento()

            ttk.Label(janela_resultado, text='Rotação do elemento de tensão θ [graus]:', background = '#ffffff').place(relx = .35, rely=.8, anchor='center')
            thetavar = tk.DoubleVar(janela_resultado, value=theta)
            # theta_texto = ttk.Label(janela_resultado, text=f'θ = {theta:.1f}°')
            # theta_texto.place(rely=.7, anchor='center')

            # ==========================================================
            # 9. ATUALIZACAO AUTOMATICA
            # ==========================================================
            def atualizar_grafico(valor_theta):
                # theta_texto.config(text=f'θ = {valor_theta:.1f}°')
                sx, sy, txy = secao.tensoes(self.modelo, r['N'], r['V'], r['M'], y, id_barra)
                desenhar_mohr(axs[0], sx, sy, txy, valor_theta)
                sxp, syp, txyp = secao.transformar_tensoes(sx, sy, txy, valor_theta)
                desenhar_elemento(axs[1], sxp, syp, txyp, valor_theta)
                r_ = self.calcular_tensoes(id_barra, x, y, valor_theta)
                info_ = (
                        f"{id_barra} | x={x} m | y={y} m | θ={theta}°\n"
                        f"N = {r_['N']:.3f} kN | V = {r_['V']:.3f} kN | M = {r_['M']:.3f} kN·m\n"
                        f"Tensões solicitantes: σx = {r_['sx']:.3f} MPa | σy = {r_['sy']:.3f} MPa | τxy = {r_['txy']:.3f} MPa\n"
                        f"Tensões principais: σ1 = {r_['s1']:.3f} MPa | σ2 = {r_['s2']:.3f} MPa\n"
                        f"Ângulo do plano principal: θp1 = {r_['theta_p1']:.3f}° | θp2 = {r_['theta_p2']:.3f}°\n"
                        f"Tensão de cisalhamento máximo: τmáx (plano) = {r_['tau_max_plano']:.3f} MPa\n" f"Ângulo do plano da tensão de cisalhamento máxima: θs1 = {r_['theta_s1']:.3f}° | θs2 = {r_['theta_s2']:.3f}°\n"
                        f"Tensão média: (Centro C do Círculo): {r_['media']}\n"
                        f"Tensões no plano inclinado: σx' = {r_['sxp']:.3f} MPa | σy' = {r_['syp']:.3f} MPa | τx'y' = {r_['txyp']:.3f} MPa"
                        )
                info_label.config(text = info_)
                figura.canvas.draw_idle()

            def ao_mudar_valor(event=None):
                try:
                    valor = round(thetavar.get(),2)
                    thetavar.set(valor)
                    # theta_texto.config(text=f'θ = {valor:.1f}°')
                    atualizar_grafico(valor)
                except tk.TclError:
                    # Ocorre quando o usuário apaga o texto do Entry ou digita algo inválido
                    # theta_texto.config(text='θ = 0.0°')
                    atualizar_grafico(0.0)

            # O Scale passa o valor atual como string para o command; ao_mudar_valor aceita via event=None
            style = ttk.Style()
            # Define um estilo personalizado para o Scale horizontal com fundo branco
            # style.configure("Branco.Horizontal.TScale", background="white")
            slider_theta = ttk.Scale(
                janela_resultado, 
                from_=0, 
                to=180, 
                variable=thetavar, 
                command=ao_mudar_valor,
            )
            slider_theta.place(relx=.5, rely = .75, relwidth=.95, anchor='center')

            grau = ttk.Entry(janela_resultado, textvariable=thetavar)
            grau.place(relx=.5, rely = .8, anchor='center')
            grau.bind('<KeyRelease>', ao_mudar_valor)


    def popup_secao(self, id_barra, x_secao):
        dimensoes = self.modelo.prop_secao.dict_secao[id_barra]
        secao_obj = self.modelo.prop_secao.secao_elem.get(id_barra)
        resultado = self.analise.resultado_atual(self.modelo) 
        forcas_internas = esforcos_internos(self.modelo, resultado,id_barra,x_secao)
        N, V, M = forcas_internas['N'][0], forcas_internas['V'][0], forcas_internas['M'][0]
        text_secao = ''
        artista_secao = None
        limites = {'x':[], 'y':[]}
        y_padrao = 0

        if dimensoes['tipo'] == 'retangular':
            b , h = dimensoes['b'], dimensoes['h']
            text_secao =f'b = {b:.2f} x h = {h:.2f}'
            artista_secao = Rectangle((-b / 2, -h / 2), b, h,
                            facecolor='#bfdbfe', edgecolor='#2563eb', linewidth=2)
            limites['x'] = [-b * 1.5, b * 1.5]
            limites['y'] = [-h * .8 , h * .8 ]
            y_padrao = h/2

        elif dimensoes['tipo'] == 'circular':
            d = dimensoes['d']
            text_secao =f'd = {d:.2f}'
            r = d / 2
            limites['x'] = [-d * 1.5, d * 1.5]
            limites['y'] = [-d * .8 , d * .8 ]
            artista_secao = Circle((0,0),r,
                            facecolor='#bfdbfe', edgecolor='#2563eb', linewidth=2)
            y_padrao = r

        elif dimensoes['tipo'] == 'generico':
            A , I = dimensoes['A'], dimensoes['I']

        else:
            messagebox.showinfo("Análise de seção", "Defina uma seção reconhecida antes da análise.")
            return
        janela = tk.Toplevel(self.root)
        janela.title(f'Seção transversal do elemento {id_barra}')
        width = janela.winfo_screenwidth()
        janela.geometry(f"1280x760+{max(0, width//12)}+25")
        janela.resizable(False, False)
        janela.minsize(1120, 680)
        try:
            janela.state("zoomed")
        except:
            pass
        janela.transient(self.root)
        janela.grab_set()
        L = self.modelo.elem.Lelem[id_barra]
        texto_dado_elem = ttk.Label(janela, text=f'Elemento {id_barra} | Comprimento L = {L:.2f} m | N = {N:.2f} kN | V = {V:.2f} kN | M = {M:.2f} kNm', font=('Arial', 12, 'bold'))
        texto_dado_elem.pack(pady=(14, 4))
        ttk.Label(janela, text = 'Escolha a posição x ao longo do eixo local da barra:').pack()
        xvar = tk.DoubleVar(janela, value = x_secao)
        xtexto = ttk.Label(janela)
        xtexto.pack()

        def ao_mudar_x(event=None):
            try:
                valor_x = round(xvar.get(),2)
                xvar.set(valor_x)
                xtexto.config(text = f'x = {valor_x} m')
                forcas_internas = esforcos_internos(self.modelo, resultado,id_barra, valor_x)
                N, V, M = forcas_internas['N'][0], forcas_internas['V'][0], forcas_internas['M'][0]
                texto_dado_elem.config(text=f'Elemento {id_barra} | Comprimento L = {self.modelo.elem.Lelem[id_barra]:.2f} m | N = {N:.2f} kN | V = {V:.2f} kN | M = {M:.2f} kNm')
            except tk.TclError:
                # xvar.set(0)
                xtexto.config(text = 'x = 0.00 m')
                forcas_internas = esforcos_internos(self.modelo, resultado,id_barra, 0)
                N, V, M = forcas_internas['N'][0], forcas_internas['V'][0], forcas_internas['M'][0]
                texto_dado_elem.config(text=f'Elemento {id_barra} | Comprimento L = {self.modelo.elem.Lelem[id_barra]:.2f} m | N = {N:.2f} kN | V = {V:.2f} kN | M = {M:.2f} kNm')

        ttk.Scale(janela, from_=0, to=self.modelo.elem.Lelem[id_barra], variable=xvar,
                command = ao_mudar_x, orient='horizontal').pack(fill='x', padx = 40, pady = 6)
        x_user = ttk.Entry(janela, textvariable=xvar)
        x_user.pack()
        x_user.bind('<KeyRelease>', ao_mudar_x)

        ttk.Label(janela, text=f'Seção transversal | dimensão de referência: {text_secao}').pack(pady=5)
        figura = Figure(figsize=(5.5, 3), dpi=90)
        ax = figura.add_subplot(111)
        ax.add_patch(artista_secao)
        ax.axhline(0, color='gray', ls='--', lw=1)
        ax.axvline(0, color='gray', ls='--', lw=1)
        ponto, = ax.plot([0], [0], 'o', color='#d97706', ms=9, picker = 4)
        ax.set_xlim(limites['x'][0], limites['x'][1])
        ax.set_ylim(limites['y'][0], limites['y'][1])
        ax.set_aspect('equal')
        ax.set_title('Seção transversal e ponto P (eixo y local)')
        ax.set_xlabel('x [m]')
        ax.set_ylabel('y [m]')
        fig_canvas = FigureCanvasTkAgg(figura, master=janela)
        fig_canvas.get_tk_widget().pack(fill='both', expand=True, padx=20)
        yvar = 0
        ytexto = ttk.Label(janela, text='y = 0.000 m')
        ytexto.pack()
        
        def mudar_y(event):
            if event.ydata is not None:
                y = event.ydata
                if y > y_padrao:
                    y = y_padrao
                elif y < -y_padrao:
                    y = - y_padrao
                ytexto.config(text=f'y = {y:.3f} m  (intervalo: {-y_padrao:.3f} a {y_padrao:.3f} m)')
                ponto.set_data([0], [y])
                fig_canvas.draw_idle()
        
        def press_button(event):
            if event.button == 1 and not self.editor.clique:
                self.editor.clique = not self.editor.clique
                self.motion = figura.canvas.mpl_connect('motion_notify_event', mudar_y)
            else:
                figura.canvas.mpl_disconnect(self.motion)
                self.editor.clique = not self.editor.clique

        press = figura.canvas.mpl_connect('button_press_event', press_button)

        ttk.Label(janela, text = 'Rotação do elemento de tensão θ [graus]:').pack()
        thetavar = tk.DoubleVar(janela, value=30)
        theta_texto = ttk.Label(janela, text='θ = 30.0°')
        theta_texto.pack()
        grau = ttk.Entry(janela, textvariable = thetavar)
        grau.pack(pady=1)
        def atualizar_theta(event=None):
            try:
                # Tenta ler o DoubleVar diretamente (já retorna float)
                valor = round(thetavar.get(),2)
                thetavar.set(valor)
                if float(valor) < 0 or float(valor) > 90:
                    messagebox.showinfo('Aviso','Informe o valor de 0 - 90°.')
                theta_texto.config(text=f'θ = {valor}°')
            except tk.TclError:
                # Entra aqui se o campo estiver vazio ("") ou com texto inválido
                theta_texto.config(text='θ = 0.0°')

        slide_grau = ttk.Scale(janela, from_=0, to=90, variable=thetavar,
                        command=atualizar_theta)
        slide_grau.pack(fill='x', padx=40)

        grau.bind('<KeyRelease>', atualizar_theta)


        def executar():
            # figura.canvas.mpl_disconnect(press)
            x, y, theta = xvar.get(), ponto.get_ydata()[0], thetavar.get()
            if x > L or x < 0:
                messagebox.showinfo('Aviso',f'x fora do intervalo 0 - {L:.2f}°')
                return
            elif abs(y) > y_padrao or abs(y) < 0:
                messagebox.showinfo('Aviso',f'y fora do intervalo 0 - {2*y_padrao:.2f}°')
                return
            elif theta > 90 or theta < 0:
                messagebox.showinfo('Aviso',f'Ângulo fora do intervalo 0 - 90°')
                return

            self.fig.canvas.mpl_disconnect(self.ponto_secao)
            self.mostrar_resultados(id_barra, x, y, theta)
        ttk.Button(janela, text='Calcular tensões e mostrar diagramas', command=executar).pack(pady=12)