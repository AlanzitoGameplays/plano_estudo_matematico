# Tópico 1.2 — Argumentação, Demonstração e Refutação
## Registro de Produção e Validação · V5.0 · Revisão 1

**1 de janeiro de 2027 · Definitivo e congelado · Revisão 1.** Edição regular integrada da Macroestrutura 1. Os pareceres matemático, técnico e editorial são favoráveis para os arquivos identificados abaixo. A aprovação definitiva e o congelamento foram autorizados pelo responsável pelo Plano em 1 de janeiro de 2027, após parecer final favorável.

[PDF oficial](Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.pdf) · [HTML](Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.html) · [CSS](Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.css)

| Região | Páginas | Inícios das divisões |
|---|---|---|
| Capa institucional | 1 | Identificação do Plano, Macroestrutura, Tópico, edição e revisão |
| Texto Teórico | 2–20 | Partes I–IV em 2, 6, 10 e 14. Jogo das duas fichas em 16. Referências em 20 |
| Texto Prático — Exercícios | 21–29 | Movimentos I–V em 21, 23, 25, 26 e 28 |
| Gabarito comentado | 30–40 | Movimentos I–V em 30, 31, 33, 34 e 36. Referências e proveniência em 39–40 |

### Fontes e limites de intervenção

Repositório AlanzitoGameplays/plano_estudo_matematico. Branch local `feat/v5.0-topico-1.2-producao-editorial` criada a partir de `origin/main` em `966bd643b72cac7d398a0e3b0834b6e4448fd770`. A branch anterior de 1.1 antecedia a inclusão das fontes de 1.2. Os derivados locais de 1.1 coincidentes com a revisão de partida foram conferidos. Preservados os dois ZIPs locais e a cópia experimental de nome alternativo. A intervenção limita-se aos novos derivados e instrumentos desta pasta. Nenhum arquivo rastreado foi modificado. Sem commit, merge, push ou publicação.

Os identificadores de objetos Git abaixo permitem conferir as entradas na revisão de partida ou, para o Prompt-Mestre externo, no anexo do pedido.

| Entrada | Identificador |
|---|---|
| Texto Mestre Teórico, aprovado e congelado em 01/01/2027 | `f56c4f35feba7efd463014356dd6f84207400bbd` |
| Texto Mestre Prático, aprovado e congelado em 01/01/2027 | `071879a14d3dd3affc124eea24a49fc937afee93` |
| Arquitetura Matemática do Tópico 1.2, revisão 2 | `c6e0975958fad8d407c04fa16623865362f8571e` |
| 01 Diretrizes Editoriais V5.0 | `6ff6b8c92e91429d5eb9d91f9ee27bb99646bb2a` |
| 02 Sistema Técnico e Componentes V5.0 | `f44b3ad669a9bf5e628bafd92e22128e0f3598c6` |
| 03 Produção e Validação V5.0 | `04e7e25a8d0ac52d2b2760712f5bf5fcd39cd431` |
| Prompt-Mestre de produção editorial do Tópico 1.2 | `b64d0696334356b0d43fbe805a26839a43c94412` |
| B1 HTML com paginador | `e6c1c6bce8ee6e9f6a492505c42a8dabf06b6217` |
| B1 CSS | `3d480c392482123f715b723b77207ec08dc9cc9f` |
| BAT oficial V4 corrigido, 90 s | `6754ae0e19fb2e02f39df28ea472e2b1dbc99dc4` |

Os mestres e a arquitetura estão em `fontes/`. As normas estão em `regras/v5.0/`. O AGENTS da raiz orientou a operação. Consultados os trechos pertinentes do Plano V5.0, das Estruturas Canônicas V2.0 e das Diretrizes de Construção Teórica e Prática V4.0. A arquitetura orientou a leitura das dependências. O conteúdo de estudo segue os mestres, inclusive as referências. A identificação comum foi consolidada na capa. O histórico de aprovação das fontes permanece neste registro.

A edição regular de 1.1 forneceu o precedente de composição, navegação e validação. Os instrumentos adaptados foram `compor.py` (`6997081b10b7662eac424c6438c3d372a62865da`), `conferir.py` (`e50b975ff19027d6a6f0eae3139ddb9ca9bcb069`) e `navegar.py` (`afd5170027afbae430d1c2adf7f2a8bd9e8a8445`). A reconstrução usa diretamente B1, os mestres de 1.2 e as cópias adaptadas nesta pasta.

### Composição e percurso

- B1 fornece capa, paleta, geometria A4, cabeçalhos, rodapés, prosa, tabelas e paginação. Mantidos o script e a folha-base por instanciação. Margens superior, direita, inferior e esquerda de 12, 17, 7 e 20 mm. Corpo Georgia 10 pt com entrelinha 1,39. Títulos em Arial, Partes em 16,5 pt e Parte IV em 14,5 pt para acomodar o título inteiro. Matemática em Cambria Math.
- Três fluxos começam em folha nova. Partes e movimentos seguem o curso do texto. Os 17 marcadores do núcleo foram ampliados para 20 com a investigação dentro da Parte IV e os dois blocos de referências. A localização do jogo permite retomá-lo na questão 41. Os créditos podem ser consultados separadamente. A navegação por movimentos e remissões dispensa sumário físico e marcadores individuais.
- As extensões de estilo ficam em `.topico-1-2`. A abertura separa visualmente razões e conclusão em `.argument-stack`. Afirmações destacadas usam `.statement-example`. As duas soluções de 24 e as oito tentativas recebem o mesmo recuo neutro de `.attempt-block`. Os enunciados conservam a ordem de apresentação e o julgamento cabe ao leitor. As demonstrações seguem em prosa, com os alinhamentos e destaques dos mestres. A estrutura das tabelas cobre a função das representações, sem exigir esquema adicional de prova ou SVG.
- A edição preserva a lista A–E de 8 sem antecipar sua ordenação, os dois quadrados de 9 com respiro próprio, as três divisões de 14, as duas grades de 37 no gabarito e a fileira de 41 sem movimentos sugeridos. As atividades discursivas admitem suporte separado. O espaço livre após 42–43 resulta do encerramento do fluxo de tentativa.
- O conversor reconhece o vocabulário destas fontes. Cada expressão conserva a origem em `data-tex`. São locais o índice composto, a linha em x′, as frações, o resultado em moldura, os sinais de inferência e as classes das tabelas por posição. Um comando desconhecido gera erro. A reutilização em outros tópicos exige revisar os padrões e as dependências. Não houve promoção de componentes.

### Inventário observado

O contrato fixa quatro Partes, cinco movimentos em cada área prática, 43 pares e 86 remissões. A extração confirmou esses valores e os intervalos 1–8, 9–19, 20–27, 28–37 e 38–43, com 8, 11, 8, 10 e 6 itens em cada percurso. Os demais totais foram medidos nesta edição.

| Objeto | Teoria | Exercícios | Gabarito | Total |
|---|---:|---:|---:|---:|
| Expressões MathML com fonte LaTeX | 493 | 214 | 347 | 1.054 |
| Em linha na prosa ou em células | 469 | 213 | 344 | 1.026 |
| Em destaque, incluindo dois alinhamentos | 24 | 1 | 3 | 28 |
| Tabelas HTML | 13 | 5 | 5 | 23 |
| Células, incluindo cabeçalhos | 227 | 112 | 79 | 418 |
| Listas HTML | 1 | 3 | 3 | 7 |
| Itens de lista | 9 | 11 | 11 | 31 |

Conferidos ainda 23 índices, 50 sobrescritos incluindo o sinal de linha, duas frações verticais, quatro citações em bloco, 94 trechos em negrito e 25 em itálico no miolo. Nenhuma figura externa. Um endereço bibliográfico externo, conservado na proveniência da questão 40.

### Parecer matemático — favorável

Confronto da ordem, dos dados, dos subitens e das respostas com os dois mestres. Leitura das hipóteses e das conclusões, incluindo a distinção entre uma linha verdadeira e uma inferência válida, o papel de uma testemunha, a generalização de um objeto arbitrário, a cobertura dos casos e o descarte das hipóteses temporárias. A prova dos ímpares mantém testemunhas independentes. A contrapositiva, a recíproca e a negação permanecem distintas. Na Parte IV, o exemplo que derruba uma prova e o que derruba uma afirmação conservam seus alcances.

No jogo das duas fichas, a paridade exclui os casos ímpares. O emparelhamento das discordâncias resolve os pares, inclusive zero. A redução de no máximo duas por movimento estabelece o limite inferior atingido. O caso de uma única ficha e a mudança do alvo foram conferidos. Na prática, foram revistos os contramodelos de 2 e 5, a independência das lacunas de 9, a perda do sinal em 13, o empate em 14, os domínios das provas de 24 e as coordenadas dos dois contraexemplos de 37.

#### Investigações finais

| Questão | Argumento revisto | Controle finito complementar |
|---|---|---|
| 38 | A conservação de c + 2l e a disponibilidade das peças justificam os dois sentidos. A variação unitária do número de longas dá o mínimo. Sem divisão, L ≥ l também é necessário. | Busca em largura de todos os estados alcançáveis para 100 estoques iniciais nos dois regimes. |
| 39 | As somas ordenadas determinam 2a = u + v − w. A paridade e a positividade permitem recuperar três pesos ordenados. Os empates e a ausência de nomes limitam a identificação. | Comparação com triplas de pesos para todos os relatórios ordenados de 1 a 15. |
| 40 | Cada intervalo livre comporta no máximo uma casa num final. Resultam o mínimo k e o máximo dado pela parte inteira de 3k/2. As construções por trios e pares atingem os limites, que coincidem em k = 1. | Enumeração dos finais alcançáveis com 3 a 18 casas, de três em três. |
| 41 | Só a jogada que atravessa um corte muda a paridade do prefixo. A varredura atravessa uma vez cada corte ímpar e nenhum outro. A e B custam 4 e 5 na vizinhança, 2 e 1 no jogo livre. C é impossível. | Busca por máscaras de discordância nos dois jogos de 1 a 10 fichas. Recalculadas as três linhas de cortes e jogadas. |
| 42 | A redução termina numa palavra uniforme ou vazia determinada pela diferença. Inverter as reduções do alvo prova suficiência com inserções. Sem elas, AABB não alcança BA. | Todas as reduções de palavras de comprimento até 8, incluindo a vazia, e o contraexemplo sem inserções. |
| 43 | Com 2k + 1 gavetas, todas as consultas teriam de mudar duas vezes e as pontas coincidiriam. Os k trechos de comprimento k distinguem 2k gavetas. Uma gaveta dispensa consultas. Três consultas adaptativas permitem oito pela divisão em metades e pelo limite dos históricos. | Padrões distintos de 1 a 64 consultas fixas, tabela das seis gavetas e exaustão dos planos em 2k + 1 para k de 1 a 3. |

Os testes finitos servem à detecção de regressões. As conclusões gerais decorrem das demonstrações. Nenhuma alteração matemática foi feita nos mestres.

### Parecer técnico — favorável

A conferência estática cotejou a sequência textual normalizada, as origens LaTeX, os operadores, os delimitadores, os índices, as bases, os alinhamentos, as células, os títulos, as ênfases e os destinos. No Chrome em modo de impressão, a sequência serializada dos filhos das três seções coincidiu antes e depois da paginação. Repetição após a prontidão das fontes e mais 250 ms com medidas estáveis. Sem erros de carregamento, IDs duplicados, alertas de excesso, sobreposição de blocos, página vazia ou título abandonado.

O BAT oficial gerou em destino livre o PDF de 2.163.032 bytes em 01/01/2027 às 19h53 UTC. Windows 11 build 26300, Chrome 159.0.8154.113 instalado em Program Files, Skia/PDF m159, PDF 1.4. Todas as 40 páginas são A4. Fontes incorporadas Arial regular e negrito, Georgia regular, negrito e itálico, Cambria Math e Segoe UI Symbol. Cabeçalhos por região, identidade do rodapé e numeração conferidos nas 39 páginas de miolo.

O texto do miolo extraído do PDF coincidiu em ordem com o HTML em 94.177 caracteres após normalização NFKC, minúsculas e remoção de espaços, cabeçalhos e rodapés, contando os três números automáticos da questão 12. Essa comparação não verifica a posição dos símbolos. A estrutura MathML e a imagem das páginas receberam conferência separada.

**Navegação estrutural.** Coincidem os títulos, a hierarquia, a ordem e as páginas dos 20 marcadores. Os 86 destinos nomeados correspondem às 86 remissões entre questões e resoluções, nas páginas previstas.

**Navegação funcional.** No leitor integrado do Chrome em português do Brasil, sem janela, foram acionados os três marcadores principais e os 17 subordinados. Foram clicadas as 43 idas e os 43 retornos. A posição de chegada foi confrontada com as coordenadas dos destinos. Todas as verificações passaram na emissão final.

### Parecer editorial — favorável

Percurso das 40 páginas por miniaturas em ordem de estudo e leitura ampliada de todas as regiões. Revisão das transformações das páginas 7 e 11, da unicidade em 9, dos índices em 12, dos casos e contraexemplos em 13–16, das configurações e do mínimo em 16–19, das tentativas e das resoluções em 21–39. Conferidos a capa, as transições e os créditos. A página 32 termina perto do rodapé, com separação visível e sem corte.

As distribuições preliminares separavam a pergunta de 9 das lacunas, a comparação de 22 da primeira tarefa e a generalização de 43 do enunciado. Ajustados os vínculos entre irmãos com `data-keep-count`, preservando a quebra entre etapas independentes de provas longas. Em 41, a possibilidade e a construção terminam na página 37 e o argumento de otimalidade abre a 38.

Na primeira emissão, três potências tinham o delimitador final como base da árvore MathML. O agrupamento passou a abranger a expressão inteira. Acrescentado teste das bases, repetidos composição, emissão, validação e testes de navegação. A comparação das 40 páginas rasterizadas a 108 dpi mostrou diferenças apenas nas páginas 23 e 32, reinspecionadas em ampliação. Sem defeito impeditivo ou local real conhecido em aberto.

A auditoria restringe-se ao suporte digital. Não houve impressão física, teste de aprendizagem, certificação com leitor de tela ou verificação de disponibilidade do site bibliográfico.

### Reprodução e identificação

Em cópia de trabalho com a árvore de pastas do projeto e o destino PDF livre, executar na pasta de 1.2 com Windows e Chrome. Python 3.14.7, Beautiful Soup 4.15.0, Playwright 1.62.0 e PyMuPDF 1.28.2. A composição usa a biblioteca padrão. O teste funcional depende da interface do leitor interno em pt-BR. A renderização não exige acesso à referência bibliográfica.

```powershell
$env:PYTHONUTF8 = '1'
python -B producao/compor.py
python -B producao/conferir.py
& ../../../../ferramentas/GERAR_PDF_PADRAO_V4_CORRIGIDO_90S.bat (Get-Item ./Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.html).FullName
python -B producao/conferir.py pdf
python -B producao/navegar.py
```

| Derivado ou instrumento R1 | Identificador Git do conteúdo |
|---|---|
| HTML | `70020a926937ac693652dc8ab54a6d0196380729` |
| CSS | `7c83af9d97ac51603a41a88a2adc3ff27d1f7c38` |
| PDF | `c6d0c0aab1119f2fad8091bc029dfd81540727b0` |
| [producao/compor.py](producao/compor.py) | `36215642f9f1be79ef0dcaf587cfa9d192b37db2` |
| [producao/conferir.py](producao/conferir.py) | `a6eebd25c0dca14865a64032b9cd93c9f67e1eba` |
| [producao/navegar.py](producao/navegar.py) | `90d4cdd564a51b163bc3ea9131466c8c97ac9436` |

Uma reemissão pode alterar os metadados e o identificador do PDF. Os pareceres se referem especificamente à R1 acima.


### Aprovação definitiva e congelamento — 01/01/2027

O responsável pelo Plano autorizou expressamente o encerramento da produção, o congelamento da Revisão 1 e a publicação dos arquivos restantes no repositório, após a auditoria final favorável do pacote entregue. O aceite vincula-se aos identificadores dos seis derivados e instrumentos R1 registrados acima, sem nova emissão ou alteração de HTML, CSS, PDF e scripts. A inscrição de candidatura na capa registra o estado da emissão antes do aceite; o estatuto vigente é o declarado neste registro. Os três Textos Mestres e a arquitetura matemática permanecem preservados conforme suas revisões autorizadas.

A conferência independente corroborou a correspondência dos identificadores, o inventário, a igualdade textual ordenada HTML–PDF, os testes matemáticos finitos e a estrutura e leitura visual do PDF. A emissão oficial e os testes funcionais no leitor Chrome permanecem fundamentados nas evidências de produção registradas acima; não foram reexecutados na formalização. Não houve impressão física nem certificação de acessibilidade. Não se identificou defeito impeditivo ou local real que exigisse novo patch.

A produção editorial de 1.2 está encerrada. Alterações posteriores exigem defeito concreto ou intervenção deliberada, autorização própria, preservação desta revisão e nova validação dos derivados afetados. O prosseguimento curricular para 1.3 — Teoria dos Conjuntos — está liberado. A publicação é uma operação de preservação da revisão aceita, não uma nova validação.
