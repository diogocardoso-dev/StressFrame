# Implementação incremental — StructureFrame

## Mantido
A estrutura principal (`model/`, `modules/`, `utils/`, `application/`, `interface.py` e `main.py`) foi preservada. Os novos recursos foram adicionados como módulos auxiliares, evitando uma reescrita geral.

## Novos componentes
- `modules/recursos_avancados.py`: catálogo paramétrico (retangular, circular maciça/vazada, I, U/C e cantoneira), recuperação de N/V/M em uma coordenada local x, tensões, transformações de Mohr, histórico genérico e persistência JSON.
- `utils/recursos_ui.py`: janelas de catálogo de seções e fatores de escala, comandos de salvar/abrir e alternância do estado de exibição das reações.
- `modules/analise_tensoes/secao.py`: utiliza recuperação de esforços em x e aceita seções reconhecidas pelo catálogo, preservando compatibilidade com seções retangulares legadas.
- `utils/secao.py`: seleção de x por projeção do clique no eixo local da barra e controle angular do círculo de Mohr na janela de resultados.
- `application/relatorio.py`: inclui a sequência metodológica do solver MEF que existe atualmente.
- `utils/menubar.py` e `interface.py`: integração dos novos comandos sem alterar a organização geral.

## Uso
- Menu **Prop. Elemento > Prop. da Seção > Biblioteca paramétrica...** abre a biblioteca e calcula A, I e W para as dimensões fornecidas.
- Menu **Escala > Definir fatores...** permite editar fatores N, V e M independentemente.
- Menu **File > Salvar estrutura (JSON)** salva o modelo; **Abrir estrutura (JSON)** reconstrói nós, barras, restrições, carregamentos distribuídos e propriedades básicas.
- Na análise de tensões, o clique sobre a barra é projetado no eixo local; o popup permite selecionar x e y. Na janela de resultados, o controle angular atualiza o ponto transformado no círculo de Mohr.

## Hipóteses e limitações que precisam permanecer explícitas
1. O solver existente é linear estático, pórtico plano Euler–Bernoulli, com três GDL por nó. O relatório descreve esse algoritmo, não uma formulação diferente.
2. As fórmulas de cisalhamento para perfis I/U, tubo e cantoneira são aproximações de pós-processamento; antes de uso de dimensionamento devem ser verificadas contra teoria de seções e referências de validação. Para seções abertas, o eixo neutro e o centroide devem ser tratados corretamente.
3. O catálogo é um calculador paramétrico de propriedades; ainda não substitui integralmente o fluxo legado de atribuição de seção por barra. A janela de biblioteca calcula propriedades, mas não aplica automaticamente o perfil à barra selecionada.
4. O arquivo JSON reconstrói a geometria, apoios, restrições, cargas distribuídas e propriedades básicas. A restauração visual de todos os artistas de cargas, setas e símbolos deve ser validada no ambiente gráfico.
5. O histórico `UndoRedo` fornece snapshots lógicos genéricos, mas a integração de todas as ações do editor (propriedades, apoios, cargas e geometria) exige registrar checkpoints em cada comando. O atalho legado Ctrl+Z ainda não foi substituído integralmente.
6. A alternância de valores das reações registra o estado da preferência; a atualização dos rótulos de reações no plot legado depende de conectar essa preferência ao renderer usado na versão do editor.
7. Os símbolos de apoio legados já distinguem restrições translacionais e rotacionais. Recomenda-se validação visual no Tk/Matplotlib para ajustar tamanho e orientação em diferentes escalas.

## Validação executada
- Compilação sintática de todos os arquivos Python do projeto.
- Teste de construção de propriedades para seis geometrias.
- Teste de salvar e reabrir um modelo simples com dois nós, uma barra, restrições, seção e material.

## Integrações adicionais desta revisão

- O catálogo paramétrico passou a exibir um esboço da família de seção e, quando há barras selecionadas no editor (`editor.id_elemento`), grava área e inércia no modelo para as barras selecionadas.
- O histórico Undo/Redo foi conectado aos atalhos Ctrl+Z e Ctrl+Y e a operações de aplicação de propriedades/cargas/apoios. O histórico preserva o estado lógico do modelo por cópia profunda; a rotina de redesenho após restauração redesenha a geometria básica. A reconstrução visual de todos os artistas de cargas, rótulos e símbolos ainda depende dos métodos de atualização do editor legado.
- A exibição de valores das reações agora é um parâmetro de `plot_reactions(..., show_values=True)`, permitindo ocultar os textos sem ocultar as setas/indicadores. A opção do menu controla a preferência do editor; a chamada de plotagem precisa receber essa preferência quando a camada de reações for exibida.
- A alteração dos fatores N, V e M redesenha o último diagrama selecionado imediatamente.

## Limitações que devem ser verificadas antes de uso acadêmico

- O solver legado consome principalmente A e I. O catálogo grava os parâmetros adicionais da seção, mas a recuperação de tensões de perfis I, U/C e L requer validação geométrica e de cisalhamento por seção; não se deve tratar a aproximação atual como cálculo normativo de dimensionamento.
- O histórico é snapshot de dados, não um registro transacional de cada clique. Edições realizadas em diálogos que não passam pelos pontos de checkpoint podem não entrar no histórico. Após Undo/Redo, os dados de modelo são restaurados, mas a reconstrução integral de todos os elementos gráficos do editor legado ainda precisa ser validada manualmente.
- Os símbolos de apoio continuam baseados na rotina gráfica existente do projeto; o apoio fixo/engaste, pino e roletes já são diferenciados por restrições. A aparência pode variar conforme escala dos eixos e backend Matplotlib.
- Não foi possível executar testes interativos da GUI neste ambiente sem uma sessão gráfica. Foram executados compilação dos módulos e testes unitários disponíveis.

## Atualização visual da interface

A interface principal foi reorganizada sem substituir a classe `FrameStructure` nem remover os mixins existentes:

- barra superior com identificação do aplicativo e estado do editor;
- painel lateral agrupado por Modelo, Propriedades, Análise, Visualização e Arquivo/Edição;
- área de desenho reposicionada para reservar espaço aos controles;
- barra inferior de coordenadas e estado do grid/snap;
- manutenção da barra de menus nativa e dos atalhos B, S, G, Ctrl+Z e Ctrl+Y;
- janela inicial ampliada para acomodar a nova disposição.

Os botões reutilizam os métodos existentes dos módulos `utils`, preservando o fluxo de trabalho legado. A interface continua baseada em Tkinter/Matplotlib.
