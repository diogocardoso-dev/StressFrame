"""Exportação de resultados da análise estrutural."""
from pathlib import Path
import numpy as np
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def _vetor_resultado(valor, nome):
    arr = np.asarray(valor, dtype=float).reshape(-1)
    if arr.size % 3:
        raise ValueError(f"O vetor {nome} deve conter três graus de liberdade por nó.")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"O vetor {nome} contém valores não finitos.")
    return arr.reshape(-1, 3)

def linhas_resultado(resultado):
    reacoes = _vetor_resultado(resultado.reacoes, "reações")
    deslocamentos = _vetor_resultado(resultado.deslocamentos, "deslocamentos")
    if len(reacoes) != len(deslocamentos):
        raise ValueError("A quantidade de reações e deslocamentos deve ser igual.")
    linhas_r, linhas_d = [], []
    for no, ((fx, fy, mz), (dx, dy, rz)) in enumerate(zip(reacoes, deslocamentos), start=1):
        linhas_r.append([str(no), f"{fx:.3f}", f"{fy:.3f}", f"{mz:.3f}"])
        linhas_d.append([str(no), f"{dx*1000:.6f}", f"{dy*1000:.6f}", f"{rz:.6f}"])
    return linhas_r, linhas_d

def gerar_txt(resultado, pasta="."):
    destino = Path(pasta)
    destino.mkdir(parents=True, exist_ok=True)
    for nome, linhas in zip(("reacoes.txt", "desloc.txt"), linhas_resultado(resultado)):
        (destino / nome).write_text("".join(", ".join(linha) + "\n" for linha in linhas), encoding="utf-8")

def gerar_pdf(resultado, nome):
    if nome is None or not str(nome).strip():
        raise ValueError("Informe um nome válido para o relatório PDF.")
    caminho = Path(nome).expanduser()
    if caminho.exists() and caminho.is_dir():
        raise ValueError("O caminho informado para o PDF é um diretório.")
    if caminho.suffix.lower() != ".pdf":
        caminho = caminho.with_name(caminho.name + ".pdf")
    if caminho.parent != Path("."):
        caminho.parent.mkdir(parents=True, exist_ok=True)
    reacoes, deslocamentos = linhas_resultado(resultado)
    estilo = TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black)])
    tabelas = [Table([["Nós", "Fx", "Fy", "Mz"], *reacoes], repeatRows=1, style=estilo),
        Table([["Nós", "Dx (mm)", "Dy (mm)", "Rz (rad)"], *deslocamentos], repeatRows=1, style=estilo)]
    estilos = getSampleStyleSheet()
    conteudo = [Paragraph("RELATÓRIO DE ANÁLISE ESTRUTURAL PELO MEF", estilos["Title"]), Spacer(1, 10)]
    for titulo, tabela in zip(("Reações", "Deslocamentos"), tabelas):
        conteudo.extend([Spacer(1, 12), Paragraph(titulo, estilos["Heading2"]), tabela])
    SimpleDocTemplate(str(caminho), pagesize=A4).build(conteudo)
    return caminho
