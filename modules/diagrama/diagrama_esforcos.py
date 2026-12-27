import tkinter as tk
from tkinter import ttk
import numpy as np
from tkinter import messagebox
from matplotlib.patches import Polygon
from utils.settings import *
from modules.calc_esforcos.calc_esforcos import *
from utils.gerenciador_apoios import GerenciadorApoios as aplicar_apoio


class DiagramaEsforcos:
    def __init__(self, editor, canvas):
        self.editor = editor
        self.canvas = canvas
        self.fatores_padrao = {"N": .05, "V": .05, "M": .05}
        self._ultimo_contexto = None  # (modelo, resultado, tipo_diagrama, ax)
        self._ultimo_opcoes = {"preencher": True, "alpha_fill": 0.25, "anotar": True, "precisao": 2}
        self.tipo = {}


    def esforcos_internos(
        self,
        modelo,
        resultado,
        tipo_diagrama=None,
        ax=None,
        fatores_k=None,
        fator_k=1.0,
        preencher=True,
        alpha_fill=0.25,
        anotar=True,
        precisao=2,
    ):
        if ax is None or tipo_diagrama not in ("N", "V", "M"):
            return

        self._ultimo_contexto = (modelo, resultado, tipo_diagrama, ax)
        self.tipo.update({'tipo_var':tipo_diagrama})
        self._ultimo_opcoes = {
            "preencher": preencher,
            "alpha_fill": alpha_fill,
            "anotar": anotar,
            "precisao": precisao,
        }

        escalas = {**self.fatores_padrao, **(fatores_k or {})}
        k = escalas.get(tipo_diagrama, fator_k)

        cores = {
            "N": ("#1f77b4", "#1f77b4"),
            "V": ("#2ca02c", "#2ca02c"),
            "M": ("#d62728", "#d62728"),
        }
        cor_linha, cor_fill = cores[tipo_diagrama]

        elementos = modelo.elem.elem
        nos = modelo.no.pos
        cargas = modelo.carga_distribuida.carregamento
        esforcos = resultado.esforcos
        L_elem = modelo.elem.Lelem
        arct_elem = modelo.elem.arct

        # for id_no, _ in nos.items():
        #     aplicar_apoio().aplicar_restricao()

        for id_elem, (pos_i, pos_j) in elementos.items():
            if id_elem not in esforcos:
                continue

            self._remover_artistas_sem_draw(id_elem)

            xi, yi = nos[pos_i]
            xf, yf = nos[pos_j]

            L = L_elem[id_elem]
            L_x = np.linspace(0, L, num=100)
            theta = arct_elem[id_elem]

            carga = cargas.get(id_elem)
            p1, p2 = carga[1:3] if carga else (0.0, 0.0)
            q1, q2 = carga[3:5] if carga else (0.0, 0.0)
            n1, f1, m1 = esforcos[id_elem][:3]

            if tipo_diagrama == "N":
                funcao = esforco_normal(p1, p2, L, n1, L_x)
            elif tipo_diagrama == "V":
                funcao = esforco_cortante(q1, q2, L, f1, L_x)
            else:
                funcao = -momento_fletor(q1, q2, L, f1, m1, L_x)

            valores_reais = -funcao if tipo_diagrama == "M" else funcao

            x_, y_ = coord_local_estrutura(xi, yi, theta, funcao, L_x, k)
            x, y = coord_local_estrutura(xi, yi, theta, np.zeros_like(L_x), L_x, k)

            artistas_elem = list(
                self.grafico_esforcos(
                    ax,
                    x_,
                    y_,
                    x,
                    y,
                    xi,
                    yi,
                    xf,
                    yf,
                    cor_linha=cor_linha,
                    cor_fill=cor_fill,
                    preencher=preencher,
                    alpha_fill=alpha_fill,
                )
            )

            if anotar:
                anotacoes = self._criar_anotacoes_elemento(
                    ax=ax,
                    valores=valores_reais,
                    x_curva=x_,
                    y_curva=y_,
                    x_eixo=x,
                    y_eixo=y,
                    cor=cor_linha,
                    precisao=precisao,
                )
                artistas_elem.extend(anotacoes)

            self.editor.artista_esforco[id_elem] = artistas_elem
            self.editor.elemento_esforco[id_elem] = artistas_elem[0]

        if self.canvas is not None:
            self.canvas.draw_idle()

    def atualizar_com_fatores(self, fatores_k, tipo_diagrama=None):
        self.fatores_padrao.update(fatores_k)
        if not self._ultimo_contexto:
            return
        modelo, resultado, tipo_anterior, ax = self._ultimo_contexto
        tipo_alvo = tipo_diagrama or tipo_anterior
        self.esforcos_internos(
            modelo=modelo,
            resultado=resultado,
            tipo_diagrama=tipo_alvo,
            ax=ax,
            fatores_k=self.fatores_padrao,
            **self._ultimo_opcoes,
        )

    def _criar_anotacoes_elemento(
        self,
        ax,
        valores,
        x_curva,
        y_curva,
        x_eixo,
        y_eixo,
        cor,
        precisao=2,
    ):
        n = len(valores)
        if n == 0:
            return []

        idx_i, idx_j = 0, n - 1
        idx_max = int(np.argmax(valores))
        idx_min = int(np.argmin(valores))

        candidatos = []
        if np.isclose(valores[idx_max], valores[idx_min], atol=1e-6):
            candidatos.append(idx_i)
            if not np.isclose(valores[idx_j], valores[idx_i], atol=1e-6):
                candidatos.append(idx_j)
        else:
            candidatos.append(idx_i)
            candidatos.append(idx_j)
            margem = max(2, n // 12)
            if margem < idx_max < (n - 1 - margem):
                candidatos.append(idx_max)
            if margem < idx_min < (n - 1 - margem) and idx_min != idx_max:
                candidatos.append(idx_min)

        vistos = set()
        pontos = []
        for idx in candidatos:
            if idx not in vistos:
                vistos.add(idx)
                pontos.append(idx)

        bbox_estilo = dict(
            boxstyle="round,pad=0.2",
            facecolor="white",
            edgecolor=cor,
            linewidth=0.6,
            alpha=0.88,
        )

        anotacoes = []
        for idx in pontos:
            px, py = x_curva[idx], y_curva[idx]
            ex, ey = x_eixo[idx], y_eixo[idx]
            dx, dy = px - ex, py - ey
            norma = np.hypot(dx, dy)

            if norma > 1e-6:
                ux, uy = dx / norma, dy / norma
            else:
                seg_dx = x_eixo[-1] - x_eixo[0]
                seg_dy = y_eixo[-1] - y_eixo[0]
                seg_len = np.hypot(seg_dx, seg_dy) or 1.0
                ux, uy = -seg_dy / seg_len, seg_dx / seg_len

            ann = ax.annotate(
                f"{valores[idx]:.{precisao}f}",
                xy=(px, py),
                xytext=(ux * 10.0, uy * 10.0),
                textcoords="offset points",
                ha="center",
                va="center",
                fontsize=7.5,
                color=cor,
                bbox=bbox_estilo,
                # arrowprops=dict(arrowstyle="", color=cor, lw=0.5, shrinkA=0, shrinkB=1),
                zorder=5,
            )
            anotacoes.append(ann)

        return anotacoes

    def grafico_esforcos(
        self,
        ax,
        x_,
        y_,
        x,
        y,
        xi,
        yi,
        xf,
        yf,
        cor_linha="red",
        cor_fill="red",
        preencher=True,
        alpha_fill=0.25,
    ):
        elemento = ax.plot(
            [xi, xf], [yi, yf], "o-", color="#000000",
            linewidth=1.5, markersize=3.5, markerfacecolor="#000000", picker=4
        )[0]
        linha, = ax.plot(x_, y_, "-", linewidth=.5, color=cor_linha)
        linha_vertical_i, = ax.plot([x_[0], x[0]], [y_[0], y[0]], "-", linewidth=0.5, color=cor_linha)
        linha_vertical_j, = ax.plot([x_[-1], x[-1]], [y_[-1], y[-1]], "-", linewidth=0.5, color=cor_linha)

        artistas = [elemento, linha, linha_vertical_i, linha_vertical_j]

        if preencher:
            verts_x = np.concatenate([x_, x[::-1]])
            verts_y = np.concatenate([y_, y[::-1]])
            patch = Polygon(
                np.column_stack([verts_x, verts_y]),
                closed=True,
                facecolor=cor_fill,
                edgecolor="none",
                alpha=alpha_fill,
            )
            ax.add_patch(patch)
            artistas.append(patch)

        return artistas

    def _remover_artistas_sem_draw(self, id_elem):
        if self.editor is None:
            return
        artistas = self.editor.artista_esforco.pop(id_elem, [])
        self.editor.elemento_esforco.pop(id_elem, None)
        for artista in artistas:
            if getattr(artista, "axes", None) is not None:
                artista.remove()

    def remover_artista_esforco(self, id_elem):
        self._remover_artistas_sem_draw(id_elem)
        if self.canvas is not None:
            self.canvas.draw_idle()

    def remover_esforco(self, esforco, id_elem=None):
        if id_elem is None:
            selecionados = getattr(self.editor, "id_elemento", [])
            if not selecionados:
                messagebox.showwarning("Atenção", "Selecione um elemento no gráfico.")
                return
            id_elem = selecionados[0] if isinstance(selecionados, (list, tuple)) else selecionados

        if id_elem not in esforco:
            messagebox.showinfo("Informação", "Este elemento não possui esforço interno.")
            return

        self.remover_artista_esforco(id_elem)


class PainelEscalaEsforcos(ttk.LabelFrame):
    """Controle de escala (N, V, M) acoplado ao container do FigureCanvasTkAgg."""

    def __init__(
        self,
        parent,
        diagrama: DiagramaEsforcos,
        canvas,
        debounce_ms: int = 40,
        escala_min: float = 0.00001,
        escala_max: float = 2,
    ):
        super().__init__(parent, text="Escala dos Diagramas", padding=3)
        self.diagrama = diagrama
        self.canvas = canvas
        self.debounce_ms = debounce_ms
        self._after_id = None

        self.tipo_var = tk.StringVar(value = diagrama.tipo.get('tipo_var', 'M'))
        self.preencher_var = tk.BooleanVar(value=True)
        self.anotar_var = tk.BooleanVar(value=True)

        self.vars_escala = {
            tipo: tk.DoubleVar(value=diagrama.fatores_padrao.get(tipo, .05))
            for tipo in ("N", "V", "M")
        }
        self._labels_valor = {}

        self._construir_ui(escala_min, escala_max)

    def _construir_ui(self, escala_min, escala_max):
        # Seletor de esforço ativo
        linha_tipo = ttk.Frame(self)
        linha_tipo.pack(fill="x", pady=(0, 6))
        ttk.Label(linha_tipo, text="Diagrama:").pack(side="left")

        for tipo in ("N", "V", "M"):
            ttk.Radiobutton(
                linha_tipo,
                text=tipo,
                value=tipo,
                variable=self.tipo_var,
                command=self._agendar_atualizacao,
            ).pack(side="left", padx=(6, 0))

        # Sliders individuais N, V e M
        for tipo in ("N", "V", "M"):
            linha = ttk.Frame(self)
            linha.pack(fill="x", pady=2)

            ttk.Label(linha, text=f"{tipo}:", width=5).pack(side="left")

            scale = ttk.Scale(
                linha,
                from_=escala_min,
                to=escala_max,
                variable=self.vars_escala[tipo],
                orient="horizontal",
                command=lambda _val, t=tipo: self._on_slider(t),
            )
            scale.pack(side="left", fill="x", expand=True, padx=4)

            lbl = ttk.Label(linha, text=f"{self.vars_escala[tipo].get():.2f}", width=5, anchor="e")
            lbl.pack(side="right")
            self._labels_valor[tipo] = lbl

        # Opções e reset
        linha_opts = ttk.Frame(self)
        linha_opts.pack(fill="x", pady=(6, 0))

        ttk.Checkbutton(
            linha_opts,
            text="Preencher",
            variable=self.preencher_var,
            command=self._agendar_atualizacao,
        ).pack(side="left")

        ttk.Checkbutton(
            linha_opts,
            text="Rótulos",
            variable=self.anotar_var,
            command=self._agendar_atualizacao,
        ).pack(side="left", padx=(8, 0))

        ttk.Button(linha_opts, text="Reset", command=self.resetar_escalas).pack(side="right")

    def _on_slider(self, tipo):
        valor = self.vars_escala[tipo].get()
        self._labels_valor[tipo].config(text=f"{valor:.2f}")
        self._agendar_atualizacao()

    def resetar_escalas(self):
        for tipo, var in self.vars_escala.items():
            var.set(.1)
            self._labels_valor[tipo].config(text="0.10")
        self._agendar_atualizacao()

    def _agendar_atualizacao(self):
        if self._after_id is not None:
            self.after_cancel(self._after_id)
        self._after_id = self.after(self.debounce_ms, self._executar_atualizacao)

    def _executar_atualizacao(self):
        self._after_id = None
        fatores = {tipo: float(var.get()) for tipo, var in self.vars_escala.items()}
        self.diagrama._ultimo_opcoes["preencher"] = self.preencher_var.get()
        self.diagrama._ultimo_opcoes["anotar"] = self.anotar_var.get()
        self.diagrama.atualizar_com_fatores(fatores, tipo_diagrama=self.tipo_var.get())