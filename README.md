# StressFrame - Software acadêmico, criado por Diogo Marinho Cardoso - Graduando de Engenharia Civil - EST/UEA

Programa desktop em Python/Tkinter para análise linear-elástica de pórticos planos 2D pelo Método dos Elementos Finitos, com visualização de diagramas de esforços e do Círculo de Mohr e análise de tensões.

## Requisitos

- Python 3.11 a 3.13;
- Tkinter;
- dependências de `requirements.txt`.

```powershell
python -m pip install -r requirements.txt
```

O pacote `opencv-contrib-python` está listado para disponibilizar o módulo ArUco quando os recursos de visão computacional forem utilizados para estrutura de Grelha.

## Executar a aplicação

Na pasta que contém `main.py`:

```powershell
python main.py
```

Desenhe a estrutura, defina apoios, materiais, seções e carregamentos e execute a análise. Os relatórios são gerados sob demanda.

## Organização do código

- `model/estrutura.py`: agregador do modelo estrutural e dados de entrada;
- `modules/`: domínio e matemática (elementos, apoios, cargas, MEF, seções, tensões, Círculo de Mohr e diagramas numéricos);
- `application/`: coordenação da análise e geração de relatórios;
- `interface.py` e `utils/`: interface Tkinter, eventos, estado do editor e renderização;
- `utils/plotagem_modelo.py`: desenho do modelo estrutural, não uma segunda representação de domínio;

## Convenções e limitações

O solver implementa pórticos planos 2D com três graus de liberdade por nó, comportamento linear-elástico e formulação de viga Euler-Bernoulli. O vetor local dos elementos segue `[u_i, v_i, rz_i, u_j, v_j, rz_j]`. As restrições são aplicadas por eliminação dos graus de liberdade impedidos. Estruturas com matriz de rigidez reduzida singular são rejeitadas com `ValueError` descritivo.

As grandezas devem ser fornecidas em um sistema de unidades consistente `metro, kN, kNm, kPa`. O solver ainda não realiza análise dinâmica, não linearidade geométrica/material ou validação normativa de dimensionamento. Mas serão implementadas em futuras atualizações.