# Tópico 1.1 · Registro de produção e validação experimental V5.0

26 de dezembro de 2026 · **Candidato Editorial Experimental** · Emissão oficial em Windows e Google Chrome

A edição reúne 29 folhas A4. A teoria ocupa as páginas 2–14, os exercícios 15–21 e o gabarito 22–29. As referências encerram seus respectivos textos nas páginas 14 e 29. A emissão é reproduzível a partir dos derivados locais. **A validação está bloqueada pelo fechamento excedente na página 12.** Não houve aprovação de conteúdo, congelamento ou promoção de componente.

## Decisão necessária na origem

Em “Como fracassa uma escolha dependente”, Parte IV, linha 433 do mestre teórico, a primeira linha do alinhamento é

```tex
&\exists x\,\forall y\,\neg\bigl((x+y=10)\land(x\ne y)\bigr)\Bigr]\\
```

O parêntese já fecha o argumento da negação. O colchete final não tem abertura. A composição conserva o sinal visível e a origem integral em `data-tex`. A proposta é retirar somente `\Bigr]` dessa linha no mestre, mediante autorização. Isso elimina a falsa indicação de agrupamento e preserva o prefixo existencial seguido do universal. Na linha 501 o colchete tem abertura e deve permanecer. Após decisão, recompor, emitir e conferir a nova revisão, incluindo o alcance da negação e a caracterização na página 14.

## Proveniência e reconstrução

Construção nova na branch local `feat/v5.0-topico-1.1-apostila-experimental`, a partir de `ae8457c9bab8d6425f28ea1fb9b4206e670b6ca6`. A pasta V5.0 já existia fora do índice na branch anterior `feat/topico-1-3-bloco-iii-html-css`. Os originais permaneceram intactos. O sufixo local “ (1)” do teórico não altera a revisão prevista. Identificadores abaixo obtidos com `git hash-object`, inclusive para arquivos sem commit.

| Entrada ou derivado | Objeto Git |
|---|---|
| Texto Teórico | 1926299ee939519f0bbfb7fe5bf31073fff050f4 |
| Texto Prático | 769cdf0c97c7b0aa64e3c5918e2ac9f0d061c3bf |
| Registro Técnico, apenas para consulta | e29526d22291a5ff0b388172e62fb44939f48991 |
| 01 Diretrizes Editoriais V5.0 | 4f2a6db43dbbcdfb3894ee85e7740fa7ce6b83ac |
| 02 Sistema Técnico e Componentes V5.0 | 62589b0488f79128f7712ced3ebf802eb61a967b |
| 03 Produção e Validação V5.0 | f4639dbd06b515a15bee66678ecbbf7462dc2c2d |
| Prompt-Mestre anexado | 654ad1fce4720b25f51ab989c6bfe12906bebaa2 |
| Base V1.0 HTML | e6c1c6bce8ee6e9f6a492505c42a8dabf06b6217 |
| Base V1.0 CSS | 3d480c392482123f715b723b77207ec08dc9cc9f |
| GERAR_PDF_PADRAO_V4_CORRIGIDO_90S.bat | 6754ae0e19fb2e02f39df28ea472e2b1dbc99dc4 |
| compor.py | 73164dfd292433a72599fae1592dec886610e760 |
| conferir.py | ab074f784f84fc026a88f7f6e68dd4599c76de57 |
| HTML | d80525a71498e3e4606bb91ebdde17c65dd15072 |
| CSS | 5b036bdb31fa9b00b9f178fe207167719ea4654f |
| PDF · 1.881.164 bytes | 03e412acdd4b1170d1a1e2136db11619deb3d9f4 |

Nome comum dos três derivados de leitura e produção em disco — `Topico_1.1_Linguagem_e_Logica_Matematica_V5.0_Experimental`. Windows 11, build 26200, Chrome 159.0.8154.59 em Program Files, confirmado pela saída do BAT e versão local. PDF 1.4 emitido por Skia m159 às 00h55 de Brasília. Python 3.14, Beautiful Soup 4.15.0, Playwright 1.62.0 e PyMuPDF 1.28.2. Para repetir em cópia de trabalho com os mesmos caminhos e fontes, preservar antes qualquer emissão anterior e executar nesta pasta em PowerShell

```powershell
$env:PYTHONUTF8 = '1'
python -B compor.py
python -B conferir.py
& ../../../ferramentas/GERAR_PDF_PADRAO_V4_CORRIGIDO_90S.bat (Get-Item ./Topico_1.1_Linguagem_e_Logica_Matematica_V5.0_Experimental.html).FullName
python -B conferir.py pdf
```

A composição depende apenas da biblioteca padrão, dos dois mestres e de B1. O HTML inclui o script de B1 e usa o CSS local. Não há carregamento remoto. Os links bibliográficos permanecem consultáveis. As datas de emissão podem mudar o hash do PDF. A repetição pressupõe as famílias instaladas.

## Arquitetura e decisões de composição

A capa consolida os títulos, a Macroestrutura e o estatuto dos dois candidatos. O cotejo de conteúdo começa na Parte I e em Exercícios. B1 fornece capa, folha, grade, paleta, aberturas, títulos, primitivas matemáticas, tabela e paginação. As três seções físicas correspondem às três regiões de leitura. Os cabeçalhos indicam a região. Os títulos internos identificam as Partes e os movimentos, inclusive quando mudam a meio da folha.

Os precedentes de argumentos do 1.1/V e de contagem do 1.2/IV ajudaram a distinguir demonstração discursiva e cálculo em destaque. A exaustão de 25 e 39 permanece em prosa. O único elenco de premissas numeradas em 25 usa lista ordenada. Os três blocos do 1.3 orientaram o uso de MathML e da origem no invólucro. A Base oferece apenas a tabela genérica. As funções truth-table, worksheet-table, comparison-table, translation-table e analysis-table receberam tratamento local, junto de matrix-table para as grades de marcas. A folha de trabalho de 3 reserva altura para escrita. As grades mantêm fundo uniforme. As classes argument-stack e proof-schema não integram B1 e não foram necessárias. Nenhum gráfico foi acrescentado.

Conversão local 1.1 revisão 1 em compor.py, restrita à sintaxe destes arquivos. A divisão em parágrafos preserva a notação delimitada antes de tratar ênfases. As tabelas simples destes mestres não usam barra vertical dentro de fórmulas. O vocabulário matemático fechado cobre operadores, espaços, texto, expoente 2, índice N, delimitadores e alinhamentos em mtable. Atributos conservam inclusive as quebras internas entre os delimitadores. Comandos desconhecidos interrompem a geração. Não há interpretação algébrica nem correção automática de pareamento. Novas macros, tabelas compostas ou mudança na sequência das grades exigem revisão.

## Comparação no Chrome

Mesma geometria, entrelinha 1,39 e mesmo paginador. Alturas em pixels CSS arredondadas após carregamento. O tamanho da tabela e o das fórmulas em destaque têm regras próprias.

| Amostra ou medida | A · 9,55 pt | B · 10 pt |
|---|---:|---:|
| Primeiro parágrafo do jogo | 35 | 37 |
| Primeiro parágrafo da Parte II | 55 | 58 |
| Primeira tabela-verdade | 137 | 137 |
| Primeiro parágrafo da questão 41 | 55 | 58 |
| Segundo parágrafo da resolução 44 | 55 | 58 |
| Início da Parte IV | 8 | 9 |
| Início de exercícios e gabarito | 14 e 21 | 15 e 22 |
| Total contínuo em folhas | 28 | 29 |

A primeira comparação deu 29 folhas em ambas. Depois de ajustar os títulos para o outline e repetir o ensaio, A passou a 28. Em A a última página de exercícios deixa cerca de 209 mm livres, contra 82 em B. B amplia letras e matemática corrente, dá mais separação às linhas e distribui melhor os exercícios finais ao custo de uma folha no conjunto. Adotada provisoriamente B. Nenhum excesso geométrico detectado nas variantes. A inspeção visual detalhada concentrou-se na emissão B. Não houve teste com estudantes ou impressão em papel.

A consulta de fontes do Chrome nas duas variantes encontrou Georgia no texto, Arial nos títulos, Cambria Math em identificadores e operadores e Segoe UI Symbol nas marcas. O PDF incorpora essas famílias e as variantes com ênfase. Com B e quatro aberturas físicas, os inícios ficam em 2, 4, 7 e 11, com 31 folhas totais e cerca de 237, 148 e 107 mm livres no fim das primeiras três Partes. A abertura isolada facilita localizar a divisão, mas deixa apenas dois parágrafos na página 3. O fluxo escolhido inicia as Partes em 2, 3, 5 e 9, permitindo acompanhar o jogo até a caracterização da página 14.

## Pareceres e cobertura

**Matemática — pendente.** Leitura dos dois textos, comparação da direção das condicionais, domínios, índices, negações, exemplos e correspondência das soluções. Conferência computacional das tabelas de conectivos e De Morgan, da condicional e das grades de 10, 12 e 17. Em 25, dos 16 subconjuntos, só os trios {1,2,3}, {1,3,4} e o conjunto completo garantem a conclusão. Em 34, a matriz de 3 × 4 da página 20 mantém as três falhas de D. A página 27 conserva V, F, F, F. A enumeração deu 0, 0 e 9 reparos com zero, uma e duas marcas. Em 39, as possibilidades são 0 e 1. Depois de VF e FV, a terceira peça ainda pode alterar o total. A prova do pior caso foi preservada. A necessidade do alvo pelas extremidades e a suficiência pelo complemento continuam distintas. A exceção da página 12 vem da fonte. A conferência não constitui prova formal de cada solução.

**Técnica — controles executados com êxito na revisão emitida.** O verificador compara a sequência de texto normalizada, descontando marcação, espaços e rótulos editoriais, e confronta separadamente os 892 valores de data-tex com a origem. São 24 destaques teóricos e 10 práticos, 7 tabelas teóricas e 10 práticas. Confronto do HTML serializado de cada unidade antes e depois da distribuição, sem perda, duplicação ou fragmentação de tabela. Conferidos IDs, pares 1–44, ausência de comandos crus, recursos, estabilidade após fontes, dimensões de elementos, numeração, avisos e folhas vazias. Nenhum aviso de overflow, corte ou colisão observado. A medição de caixas não detecta toda possível colisão entre glifos.

No PDF novo, conferidos A4, presença de texto e rodapés, incorporação de fontes, comparação por página do vocabulário de quatro ou mais letras, matriz de 34, nomes, níveis e páginas dos 19 marcadores e todos os 88 links internos com destinos nomeados e páginas de chegada. Teste estrutural via PyMuPDF, sem cliques manuais em leitor gráfico. A comparação lexical não garante ordem ou multiplicidade no PDF. A ordem integral foi cotejada no DOM.

**Editorial — favorável ao ensaio.** Percurso visual das 29 folhas em miniaturas, com ampliações nas páginas 3, 11, 12, 14, 18, 20, 27 e 29. Depois da reemissão, comparação raster de todas as folhas e reinspeção das mudanças em 2, 3, 5, 9, 10 e 11. A lupa não cobriu cada glifo. A prática abre com as convenções de domínio, extremos e disjunção. As questões 35, 41 e 44 continuam sem estratégia desenhada. Títulos de ida e volta mantêm número e papel. A resolução 42 atravessa 28–29 no intervalo entre o critério de existência e sua justificativa. O gabarito começa em folha própria.

## Ocorrências e recomendações para a V5.0

1. **Manter o Documento 01.** A autonomia da tentativa resolveu decisões concretas em 34, 35, 41 e 44. A liberdade de deixar a demonstração em prosa evitou fragmentar a exaustão. A prioridade do mestre determinou a interrupção da validação na página 12.
2. **Ajustar localmente a composição.** A primeira distribuição separou os dados das perguntas em 20, 28 e 34. O agrupamento explícito dos irmãos reuniu cada conjunto, além de aproximar a fórmula de unicidade da explicação em 42. A contagem de B1 não encadeia pedidos internos. No primeiro PDF os marcadores das Partes I e IV juntaram palavras nas quebras. Títulos de Parte em uma linha a 16,5 pt resolveram os dois casos. A correção exigiu nova comparação e emissão.
3. **Revisar os Documentos 02 e 03.** Incluir como caso de regressão a igualdade literal de marcadores longos com seus títulos. Distinguir na cobertura o exame em miniatura, a ampliação e o teste de destino por leitor estrutural. O contrato único bastou para decisões locais e evitou repetir aprovações. A reconferência do perfil tipográfico após cada mudança de título foi o principal retrabalho.
4. **Experimentar separadamente.** Testar diagnóstico de largura, sinal de prontidão e separação entre contexto e quebra, hoje acoplados em B1. Avaliar reutilização dos testes de pares, tabelas, origens e links antes de generalizar a conversão. Os verificadores locais dependem da ordem e da sintaxe destas fontes. Base V2.0 e conversor geral continuam propostas.
5. **Adiar por falta de evidência.** A adoção geral de 10 pt, a promoção das extensões e qualquer juízo sobre aprendizagem exigem outros tópicos e observação de leitura. Para este piloto, a prioridade é resolver o colchete na origem e testar se o leitor consegue passar da interpretação de 34 à construção em 35 e à escolha livre em 44.
