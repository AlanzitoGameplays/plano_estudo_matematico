# 01 · Diretrizes Editoriais V5.0

**Plano de Estudo Matemático · Documento normativo · Definitivo e congelado**

**Registro de aprovação e congelamento.** Em 26 de dezembro de 2026, após parecer favorável sobre a consolidação conjunta dos três documentos editoriais, o responsável pelo Plano autorizou a aprovação e a publicação desta revisão como norma definitiva da V5.0. O aceite é documental e não homologa automaticamente implementações, componentes, ferramentas ou materiais experimentais. Revisões posteriores exigem autorização e preservação da revisão aprovada.

**Escopo.** Apostilas de formação matemática fundamental, da organização do material aprovado à leitura da edição composta. Este documento responde pela fidelidade, pela unidade e pela qualidade editorial. O [Documento 02](02_Sistema_Tecnico_e_Componentes_V5.0.md) especifica os meios técnicos. O [Documento 03](03_Producao_e_Validacao_V5.0.md) disciplina a execução e a mudança de estado. A aplicação destas diretrizes não revoga normas do acervo nem altera edições anteriores.

## 1. O que a edição deve tornar possível

**A forma deve servir ao conteúdo.** O leitor precisa conseguir acompanhar a origem de uma pergunta, distinguir o que se admite do que se conclui, reconstruir um argumento e tentar uma solução própria. A apresentação deve deixar visíveis essas relações na medida em que o texto as estabelece. Em uma investigação, parte da relação pode ser precisamente o que resta descobrir.

A unidade de leitura pode atravessar vários parágrafos, uma figura e uma prova. Uma mudança de recurso gráfico só se justifica se melhorar uma operação identificável, como confrontar casos, localizar uma hipótese ou acompanhar uma transformação. Se a leitura exige saltar continuamente entre caixas para recompor uma frase ou argumento, a composição falhou.

O currículo decide a sequência de conhecimentos. A autoria matemática decide a progressão de rigor, os exemplos, as perguntas, as demonstrações e a suficiência das justificativas. A edição conserva esse percurso. A trilha aprovada de 11 Macroestruturas e 67 Tópicos não determina quantos volumes, páginas ou divisões físicas haverá.

## 2. Autoridade e limites da intervenção

A precedência opera por competência. O núcleo aprovado e congelado em 26 de dezembro de 2026 estabelece os limites da intervenção.

| Autoridade | Decisão que a edição deve respeitar |
|---|---|
| [Plano de Estudo Matemático V5.0](../../referencias/v5.0/fontes/Plano_de_Estudo_Matematico_V5.0.md) | Documento-mãe. Governa finalidade formativa, currículo, fronteiras, responsabilidades e aprovação. Prevalece em caso de incompatibilidade. |
| [Estruturas Canônicas V2.0](Estruturas_Canonicas_Plano_Matematico_V2.0.md) | Orientam a arquitetura matemática, as dependências e a articulação entre entrada, desenvolvimento e saída. |
| [Diretrizes Teóricas V4.0](Diretrizes_Construcao_Texto_Teorico_Matematico_V4.0.md) | Regem construção de significados, exemplos, progressão do rigor, justificativas e auditoria da teoria. |
| [Diretrizes Práticas V4.0](Diretrizes_Construcao_Texto_Pratico_Matematico_V4.0.md) | Regem engenharia das atividades, mobilização de recursos, ajuda, resoluções e auditoria da prática. |

A arquitetura local concretiza essas decisões na unidade. Os Textos Mestres autorizados fixam o conteúdo e o percurso a materializar. Dentro desse limite aplicam-se os princípios do 01, os contratos técnicos pertinentes do 02 e os controles do 03. O Contrato de Produção Editorial seleciona alternativas permitidas e registra o alcance da autorização. A implementação executa essas escolhas. Um precedente informa escolhas abertas sem autorizar alterações. Se o meio impõe mudança de estratégia, hipótese, argumento ou exigência da tarefa, suspender a decisão afetada e resolver a incompatibilidade na camada responsável.

O Texto Mestre aprovado governa sua matéria. Em ensaio expressamente autorizado, uma revisão experimental identificada como tal pode ocupar esse lugar **apenas para o teste**, preservado seu estatuto. Teoria e prática respondem por seus respectivos textos. Se uma contradiz a outra, não há prioridade automática entre ambas. O registro técnico informa intenção e proveniência, sem integrar a apostila por padrão.

| Decisão | Limite editorial |
|---|---|
| Mudar de representação | É admissível compor uma fração a partir de LaTeX, alinhar etapas já escritas ou converter uma tabela em células semânticas. Conservar valores, ordem, pontuação, alcance e associações. |
| Tornar uma relação visível | É admissível materializar uma representação especificada pela autoria quando a correspondência é inequívoca e a tarefa não pede ao leitor que a construa. Uma figura nova que introduz condições ou inferências requer revisão de conteúdo. |
| Mudar o enunciado | Alterar domínio, quantificador, hipótese, exemplo, nível de ajuda, posição de uma resposta, argumento ou resultado é intervenção autoral. Exige decisão na fonte. |
| Resolver incerteza | Identificar passagem, leituras plausíveis e consequência. Bloquear a decisão afetada até esclarecimento. Corrigir na origem autorizada e propagar a revisão a todos os derivados atingidos. |

Trocar a ordem de “para cada tarefa existe uma ferramenta” para “existe uma ferramenta para todas as tarefas” muda a dependência entre as escolhas. O mesmo dano pode resultar de um diagrama que liga todas as tarefas a uma única ferramenta. A fidelidade abrange também o que a imagem sugere. Nem mesmo um erro evidente autoriza emenda conceitual silenciosa no HTML.

Preservar autoria, referências, créditos, indicação de adaptação e distinção entre citação e formulação própria. Uma referência de trabalho não se converte automaticamente em leitura obrigatória para o estudante.

## 3. Arquitetura da obra

| Escala | Função e consequência |
|---|---|
| Macroestrutura | Articula uma família de conhecimentos. Situa o Tópico na coleção e orienta a identificação da obra. |
| Tópico | Unidade curricular principal e unidade editorial preferencial de consulta. Deve conservar identidade reconhecível através de eventuais volumes. |
| Bloco | Subdivisão curricular eventual, com recorte matemático próprio previsto na fonte. Extensão gráfica isolada não justifica criá-lo. |
| Parte | Movimento interno reconhecível, com ou sem Bloco. Pode organizar uma investigação ou mudança de perspectiva. Teoria e prática podem usar divisões diferentes. |
| Seção | Recorte de leitura e localização dentro do percurso. Seu título pode orientar a página sem ocupar o índice do PDF. |

A **unidade curricular** responde pelo conhecimento articulado. A **unidade de produção** delimita o trabalho que pode ser redigido, resolvido, implementado e conferido de uma vez. A **unidade editorial** é o conjunto que o estudante recebe e consulta como obra coerente. Produzir a prática em outra etapa não cria outro Tópico. Uma página física tampouco cria uma seção.

Preferir uma edição integrada quando a consulta entre explicação, tentativa e resolução for frequente e a navegação permanecer clara. Admitir volumes separados quando o uso independente, a impressão ou a extensão dificultar efetivamente a consulta. Dividir em uma transição matemática completa, preservar identificação comum, indicar onde o percurso continua e garantir que cada remissão localize o volume e o item corretos. Não repetir capítulos para compensar uma divisão ruim.

## 4. Voz visual da coleção

Preservar como ponto de partida a hierarquia de azuis, os fundos claros, a prosa serifada, os títulos sem serifa e a distinção tipográfica da matemática. O contraste precisa sobreviver à impressão e à leitura sem cor. Diferenciar casos também por rótulos, traços ou formas. Reservar o maior peso visual às divisões que orientam a leitura.

O espaçamento deve aproximar elementos dependentes e separar mudanças reais de assunto. Manter estáveis a largura útil, a linha de base e o ritmo dos parágrafos. Distinguir fala, exemplo e conclusão pelo mínimo de sinais suficiente. Uma sequência de destaques equivalentes elimina a hierarquia que pretendia criar.

A densidade é adequada quando se pode retornar à linha seguinte, distinguir índices e ler uma tabela sem ampliar desproporcionalmente a página. Mudanças de corpo, entrelinha, paleta ou largura devem responder a uma dificuldade observável e ser comparadas em páginas equivalentes de prosa, matemática e prática. O ganho em uma página não justifica perda sistemática em outras. Os valores de partida pertencem ao CSS identificado no 02.

## 5. Composição do raciocínio matemático

**Função matemática → Representação → Fidelidade → Implementação.** Antes de escolher um componente, identificar quem deve realizar a operação.

1. **Construída pela autoria.** Conservar os dados e também as relações, convenções, omissões deliberadas e ordem de apresentação. Conferir a equivalência de qualquer transposição.
2. **Especificada pelo mestre.** A edição materializa a representação a partir de dados e convenções suficientes. Se duas leituras alteram o resultado ou as inferências possíveis, pedir decisão autoral.
3. **Reservada ao estudante.** Se escolher ou construir a representação faz parte da questão, deixar essa decisão aberta. Até uma grade vazia pode entregar a estratégia. Aplicar o mesmo limite à descrição acessível, aos títulos e às remissões.

- **Na frase.** Manter nela os símbolos que funcionam como palavras ou termos curtos. Respeitar pontuação, agrupamentos e vínculos entre variável e condição. Uma expressão destacada ainda pode completar a frase anterior.
- **Em linha própria.** Isolar uma relação que pede leitura detida, comparação ou espaço vertical. Conservar próxima a preparação e, quando existente, a interpretação. Destaque tipográfico não atribui estatuto de teorema.
- **Estrutura.** Compor frações, radicais, índices, sistemas e casos de modo a preservar escopo, simultaneidade e correspondência entre expressões e condições. Uma quebra que altera o alcance aparente de um sinal é defeito de conteúdo representado.
- **Demonstração.** Tornar reconhecíveis hipótese, objetivo, passos e conclusão conforme a argumentação original. Em cadeias, alinhar relações comparáveis. Não substituir implicação por igualdade, esconder justificativas ou fundir as duas direções de uma equivalência.
- **Tabela.** Usar quando a leitura depende de cruzar linhas e colunas. Explicitar domínios, cabeçalhos, unidades e convenção para vazio, falso ou desconhecido. Uma lacuna a preencher deve continuar distinguível de um dado ausente.
- **Gráfico, diagrama e construção.** Identificar variáveis, escala, extremos, incidências e restrições relevantes. Distinguir configuração ilustrativa de construção exata. Não sugerir igualdade de segmentos, perpendicularidade ou inclusão de extremos sem fundamento. Uma amostra gráfica não demonstra uma afirmação universal.

O texto deve indicar o que se consulta na representação sem duplicar todos os dados. Quando o significado depende de um desenho, a descrição acessível deve oferecer informação equivalente, respeitando o trabalho que cabe ao leitor.

## 6. Duas experiências de leitura

**Texto Teórico.** Preservar o desenvolvimento discursivo, inclusive perguntas em aberto, tentativas e retornos a exemplos anteriores. Aproximar a figura do ponto em que se torna necessária. Uma definição pode surgir no interior da explicação. O quadro formal é opcional quando a própria prosa já permite localizá-la.

**Texto Prático.** Manter a ordem e a graduação autorizadas. Dar identidade inequívoca a questões, subitens e materiais comuns. Reservar área de resposta quando a atividade exigir registro na folha. Permitir tentativa independente e acesso deliberado à resolução. Preservar a correspondência de números, dados e convenções no gabarito, mesmo quando a solução utiliza outra representação.

Uma coluna realçada, uma legenda, o nome de um marcador ou uma descrição alternativa podem revelar a estratégia. Na questão 34 do ensaio, a matriz de marcas e pontos é dado do problema. Colorir a coluna decisiva acrescentaria uma pista. Já na resolução, um destaque pode explicar uma escolha efetivamente justificada no mestre. Este critério vale para qualquer suporte.

**Precedente do Tópico 1.1.** O registro do ensaio descreve quatro Partes em fluxo contínuo, com a investigação da soma retomada até a caracterização final. As justificativas por exaustão de 25 e 39 permaneceram em prosa. As tabelas integraram a leitura onde era preciso cruzar dados, com espaço para a tentativa em 3 e marcas uniformes em 34. Exercícios e resoluções ficaram em regiões distintas, ligadas pela numeração. O critério transferível é reunir o que precisa ser lido em conjunto e permitir pausas nas demais etapas. A distribuição dessas páginas não define um modelo nem demonstra ganho de aprendizagem.

## 7. Reutilização e alcance das decisões

| Alcance | Critério |
|---|---|
| Infraestrutura canônica universal | Sustenta a identidade e a operação comum, como a geometria da edição e a separação entre fonte e páginas. A versão adotada deve ser identificável. |
| Componente canônico opcional | Resolve uma função recorrente e verificada. Utilizar apenas quando a função ocorrer. |
| Solução específica | Resolve um problema particular, como uma reta com convenções próprias. Permanece vinculada à unidade até revisão deliberada. |
| Microajuste local | Corrige um encontro concreto de elementos sem redefinir o componente ou alterar o conteúdo. Perde a razão de existir quando desaparece a causa. |

Herdar a solução suficiente. Adaptar dentro do contrato conhecido. Criar quando houver função descoberta sem atendimento adequado. Para promover uma solução, exigir necessidade recorrente em contextos distintos, interface estável, evidência em páginas reais, ausência de regressões relevantes e decisão explícita. Rever ou restringir quando o padrão produzir confusão ou exigir exceções recorrentes. A maturidade de uma função e a disponibilidade de seu código são decisões distintas.

## 8. Página, navegação e conformidade

A quebra preferível coincide com uma pausa reconstruível pelo leitor. Conservar título com começo substantivo, figura com legenda, condição com expressão e pergunta com os dados mínimos para interpretá-la. Provas e exercícios extensos podem atravessar páginas entre etapas completas. Uma grande área livre é legítima se protege uma relação indispensável. Se decorre de agrupar uma seção inteira sem necessidade, rever o agrupamento. Reduzir viúvas e órfãs sem comprimir globalmente a obra.

Capa, cabeçalho, rodapé, paginação, títulos e marcadores devem identificar a mesma edição. Reservar a árvore de navegação aos destinos procurados diretamente. Diferenciar títulos recorrentes de exercícios e gabarito pelo contexto. Não promover toda subdivisão visual a marcador. Manter remissões utilizáveis também no papel.

**Uma edição é editorialmente conforme quando** o leitor consegue acompanhar o argumento sem perdas, reconhecer a hierarquia, interpretar cada representação, tentar a prática sem pistas indevidas e localizar a solução correspondente. Cortes, ambiguidades introduzidas, glifos perdidos, conteúdo omitido ou navegação essencial quebrada impedem a conformidade. Preferências estéticas sem efeito demonstrável não impedem o encerramento. O estado formal depende das evidências e da decisão previstas no 03.
