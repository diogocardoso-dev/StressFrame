from tkinter import messagebox
import webbrowser

from application.relatorio import gerar_pdf


class Print_Resultado:
    def geraResultado(self, nome_arquivo="Resultado.pdf", resultado=None):
        if resultado is None:
            messagebox.showinfo("Informação", "Execute a análise da estrutura atual primeiro.")
            return
        try:
            caminho = gerar_pdf(resultado, nome_arquivo)
        except OSError as erro:
            messagebox.showerror("Erro ao gerar PDF", str(erro))
            return
        webbrowser.open(caminho.resolve().as_uri())
