# Arquitetura Matemática Definitiva — Tópico 1.1: Linguagem e Lógica Matemática

**Projeto:** Plano de Estudo Matemático V5.0 — Programa de Formação Matemática Fundamental  
**Macroestrutura 1:** Linguagem, Lógica e Raciocínio Matemático  
**Natureza:** arquitetura matemática integrada e documento de transferência entre os projetos de autoria teórica e prática  
**Estatuto da arquitetura:** aprovada em 26 de dezembro de 2026  
**Referência teórica:** Texto Mestre Teórico definitivo e congelado, aprovado em 27 de dezembro de 2026  
**Consolidação para transferência:** 27 de dezembro de 2026

---

## 1. Finalidade e estatuto deste arquivo

Este documento consolida a arquitetura matemática já aprovada do Tópico 1.1 e a confronta com os conhecimentos efetivamente construídos no Texto Mestre Teórico definitivo. Destina-se a orientar o projeto responsável pela elaboração dos Textos Práticos, preservando a continuidade curricular, a unidade intelectual do Tópico e a correspondência entre teoria e prática.

Não constitui uma nova norma geral, um novo Prompt-Mestre nem um Texto Prático. As decisões arquitetônicas aprovadas são vinculantes; o refinamento das famílias de atividades, a escolha das fontes, a engenharia dos enunciados, a quantidade definitiva de questões e as resoluções pertencem à autoria prática, dentro do contrato estabelecido. As indicações de aproveitamento do experimento e de cobertura adicional são orientações de produção, não aprovação antecipada de atividades.

A precedência opera por competência. O Plano define a identidade e o currículo; as Estruturas Canônicas definem os contratos e critérios arquitetônicos; as Diretrizes Teóricas e Práticas regem as respectivas autorias. O Texto Mestre Teórico aprovado estabelece o conhecimento efetivamente disponibilizado ao estudante. Os documentos editoriais regem sua materialização. Este arquivo reúne as decisões locais sem substituir essas autoridades.

## 2. Referências de trabalho e revisão de sincronização

Repositório de produção: [AlanzitoGameplays/plano_estudo_matematico](https://github.com/AlanzitoGameplays/plano_estudo_matematico).

Repositório bibliográfico: [AlanzitoGameplays/plano_estudo_matematico_corpus](https://github.com/AlanzitoGameplays/plano_estudo_matematico_corpus).

A revisão de referência desta transferência é o commit [`84a520a71feefa255b5105c306403e474bc0c3b3`](https://github.com/AlanzitoGameplays/plano_estudo_matematico/commit/84a520a71feefa255b5105c306403e474bc0c3b3), que publicou o mestre teórico definitivo e organizou as macroestruturas por geração.

| Autoridade ou material | Caminho no repositório de produção | Função |
|---|---|---|
| Documento-mãe V5.0 | `referencias/v5.0/fontes/Plano_de_Estudo_Matematico_V5.0.md` | Identidade, escopo curricular, formação e governança. |
| Estruturas Canônicas V2.0 | `regras/v5.0/Estruturas_Canonicas_Plano_Matematico_V2.0.md` | Núcleo comum, arquiteturas teórica e prática, contratos e auditoria. |
| Diretrizes Teóricas V4.0 | `regras/v5.0/Diretrizes_Construcao_Texto_Teorico_Matematico_V4.0.md` | Conhecimento construído e estatuto das justificações. |
| Diretrizes Práticas V4.0 | `regras/v5.0/Diretrizes_Construcao_Texto_Pratico_Matematico_V4.0.md` | Autoridade metodológica principal da autoria das atividades e soluções. |
| Sistema editorial V5.0 | `regras/v5.0/01_Diretrizes_Editoriais_V5.0.md`, `02_Sistema_Tecnico_e_Componentes_V5.0.md` e `03_Producao_e_Validacao_V5.0.md` na mesma pasta | Fidelidade, representação, implementação e validação da futura edição. |
| Instrumento operacional | `AGENTS.md` | Roteamento, contexto e escopo das intervenções. |
| Texto Mestre Teórico definitivo | `macroestruturas/v5.0/macroestrutura_01/topico_1-1/fontes/Texto_Teorico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md` | Referência efetiva para o contrato de entrada prático. |
| Texto Prático experimental | `referencias/v5.0/topico_experimental/fontes/Texto_Pratico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0_Experimental.md` | Precedente de 44 atividades e 44 resoluções, passível de aproveitamento crítico. |
| Registro Técnico prático | `referencias/v5.0/topico_experimental/fontes/Registro_Tecnico_Texto_Pratico_Topico_1.1_V5.0.md` | Cobertura, proveniência, progressão, verificações e limitações do ensaio. |
| Texto Teórico experimental | `referencias/v5.0/topico_experimental/fontes/Texto_Teorico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0_Experimental.md` | Precedente histórico; não governa a nova prática em caso de divergência com o mestre definitivo. |
| Registro de produção experimental | `referencias/v5.0/topico_experimental/Registro_de_Producao_e_Validacao_Experimental_V5.0.md` | Evidências e limites da edição experimental. |

Acesse diretamente a [revisão aprovada do Texto Mestre Teórico](https://github.com/AlanzitoGameplays/plano_estudo_matematico/blob/84a520a71feefa255b5105c306403e474bc0c3b3/macroestruturas/v5.0/macroestrutura_01/topico_1-1/fontes/Texto_Teorico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md), identificada pelo blob Git `07bbe8abbab43c3ae29d27ae1b2b4be7444ae1a8`. Antes da autoria prática, conferir a revisão efetivamente recebida. Se não houver acesso ao GitHub, utilizar uma cópia verificada desse mestre e das normas pertinentes. Este documento orienta a leitura, mas não substitui a consulta ao mestre integral.

---

# Parte I — Núcleo da Arquitetura Matemática

## 3. Identidade, finalidade e pergunta central

O primeiro Tópico da V5.0 desenvolve a capacidade de ler, formular, interpretar, transformar e investigar afirmações matemáticas com precisão. Estuda a lógica como instrumento de pensamento matemático e como objeto elementar de investigação, não como curso completo de lógica formal ou catálogo de símbolos.

**Pergunta central:** o que exatamente uma afirmação matemática diz, sob quais condições ela é verdadeira e até onde se estende sua validade?

O percurso parte de objetos familiares — números, escolhas, comparações, expressões e frases — e progride em direção à estrutura das fórmulas, às relações de garantia, à generalidade e à dependência entre escolhas. A profundidade decorre do trabalho intelectual realizado sobre objetos elementares, não da introdução prematura de técnicas avançadas.

## 4. Unidade matemática e divisão da produção

| Dimensão | Decisão aprovada |
|---|---|
| Unidade curricular | Tópico 1.1 integrado. |
| Blocos | Nenhum. Não reproduzir a divisão da V4.0. |
| Texto Teórico | Quatro Partes articuladas. |
| Texto Prático | Cinco movimentos matemáticos, sem espelhamento obrigatório das Partes teóricas. |
| Unidade preferencial de autoria | Tópico completo, com um Prompt-Mestre teórico e um prático nas respectivas etapas. |
| Unidade preferencial de edição | Apostila integrada, com teoria, exercícios e gabarito. |

As Partes são movimentos de compreensão; os movimentos práticos organizam ações matemáticas. Nenhum deles equivale a uma apostila independente. A densidade pode justificar produção parcelada, desde que o produto final seja recomposto como unidade coerente. A divisão de páginas e a organização de cabeçalhos não são determinadas pela divisão matemática.

## 5. Posição curricular e fronteiras positivas

- **1.1 — Linguagem e Lógica Matemática:** o que uma afirmação diz, exige e permite estabelecer.
- **1.2 — Argumentação, Demonstração e Refutação:** como premissas, inferências e métodos demonstrativos sustentam ou refutam afirmações.
- **1.3 — Teoria dos Conjuntos:** como organizar objetos e condições em coleções, relações de pertinência e inclusão, operações e propriedades.

O Tópico 1.1 prepara a argumentação sistemática, mas já emprega justificações proporcionais, contraposição elementar, testemunhas, contraexemplos, enumeração exaustiva e pequenos argumentos gerais. Também emprega coleções e a notação de pertinência para delimitar domínios, sem desenvolver a teoria dos conjuntos como objeto de estudo.

Não antecipar um curso de inferência, métodos formais de prova, operações de conjuntos, cardinalidade geral ou teoria de modelos. A passagem final para 1.2 decorre da pergunta sobre a suficiência dos argumentos utilizados na investigação dos complementos.

## 6. Contrato de entrada comum

Não existem Tópicos anteriores no Plano. O estudante pode mobilizar conhecimentos elementares familiares, desde que a dificuldade auxiliar não substitua o objetivo lógico.

| Recurso | Limite |
|---|---|
| Números inteiros e comparação | Inteiros pequenos, positivos, zero e negativos quando explicitamente admitidos; ordem elementar. |
| Aritmética | Adição, subtração, multiplicação e transformações simples de somas. |
| Igualdade e desigualdade | Significados e convenções locais explicitados. |
| Paridade e múltiplos | Definições elementares introduzidas na Parte III; não pressupor teoria da divisibilidade. |
| Representação decimal | Separação das dezenas e unidades, com justificativa local. |
| Letras e expressões | Construídas no próprio Tópico; não pressupor álgebra sistemática. |
| Listas, tabelas e duplas | Leitura e organização elementares, com significado dos eixos e entradas definido. |
| Linguagem cotidiana | Ponto de partida para traduzir condições; resolver ambiguidades antes de exigir resposta. |

## 7. Contrato de saída e evidências

O domínio funcional exige que o estudante consiga mobilizar os recursos centrais em situações não idênticas aos exemplos acompanhados. O domínio integrado será aprofundado ao longo do Plano. Não exigir domínio integral de todas as capacidades antes de prosseguir para 1.2 nem utilizar uma porcentagem universal de acertos como certificação automática.

| Capacidade formativa | Evidência observável esperada |
|---|---|
| Conceitual | Distinguir objetos, representações, expressões, proposições, sentenças abertas e estatutos de afirmações. |
| Operacional | Construir e interpretar tabelas-verdade, negar e transformar fórmulas sem perda de significado. |
| Lógico-demonstrativa | Isolar violações, construir testemunhas e contraexemplos e justificar relações elementares com o alcance adequado. |
| Representacional | Traduzir entre prosa, símbolos, tabelas de atribuição, árvores e configurações relacionais. |
| Estratégica e heurística | Escolher entre linha decisiva, enumeração, transformação, casos extremos, construção e argumento geral. |
| Estrutural e de generalização | Distinguir instância, domínio e forma lógica; estabelecer condições necessárias e suficientes; controlar dependência. |
| Investigativa e de modelagem | Variar condições, explorar configurações, formular conjecturas, estabelecer caracterizações e interpretar dados insuficientes. |
| Metacognitiva e de autonomia | Reconhecer evidência insuficiente, identificar o erro de uma transformação, revisar uma tentativa e escolher recursos sem pistas indevidas. |

Evidência de compreensão inicial: leitura, explicação e execução ainda apoiadas. Evidência de domínio funcional: mobilização independente das distinções e operações centrais em tarefas adequadas. Evidência de domínio integrado: transferência, articulação e controle de generalidade em investigações novas. As três descrições orientam a avaliação, sem constituir níveis rígidos para classificar cada questão.

## 8. Gargalos conceituais

| Distinção decisiva | Erro que a prática deverá permitir detectar e superar |
|---|---|
| Objeto × expressão | Confundir o número com a escrita que o representa. |
| Verdade × conhecimento da verdade | Tratar desconhecimento como terceiro valor lógico. |
| Sentença aberta × proposição | Julgar abertura pela variação do valor lógico, ignorando ocorrências livres. |
| Atribuição × valoração | Confundir escolha de objetos com escolha de valores V/F para letras proposicionais. |
| Sintaxe × semântica | Perder agrupamento, conectivo principal ou alcance da negação. |
| Instância × domínio × forma lógica | Generalizar a partir de um caso; confundir validade aritmética com tautologia ou consequência proposicional. |
| Condicional × recíproca × inversa × negação | Inverter ou negar a regra incorretamente. |
| Necessidade × suficiência | Trocar a direção da garantia ou ignorar o domínio. |
| Bicondicional × equivalência × caracterização | Confundir concordância numa linha com identidade de valores em todas as valorações. |
| Existência × unicidade × identificação | Deduzir solução única ou conhecida a partir da existência. |
| Dependência × uniformidade | Confundir uma resposta para cada escolha com uma resposta comum a todas; confundir resposta comum com resposta única. |
| Evidência particular × argumento geral | Apresentar uma solução possível quando se pede exaustão, impossibilidade ou caracterização. |

## 9. Profundidade e exigibilidade

**Núcleo fundamental:** objetos e expressões; proposições; variáveis e sentenças abertas; domínios; conectivos; tabelas-verdade; equivalências elementares; condicionais; necessidade e suficiência; predicados; quantificadores; negações.

**Aprofundamentos estruturantes:** composição e estrutura sintática das fórmulas; transformações lógicas; distinção entre instância, domínio e consequência proposicional; vacuidade; ligação e alcance de variáveis; existência e unicidade; quantificação alternada; dependência entre escolhas; caracterizações elementares e argumentos gerais. Esses aprofundamentos fazem parte do percurso efetivo, não constituem mera leitura opcional.

**Horizontes matemáticos:** álgebra booleana, circuitos lógicos, lógica computacional, sistemas formais, teoria de modelos, decidibilidade e limitações de sistemas axiomáticos. São possibilidades de desenvolvimento posterior, não requisitos de saída nem pré-requisitos práticos. Não exigir atividades baseadas em resultados apenas mencionados como horizonte.

Os regimes conceitual, simbólico-notacional, operacional, demonstrativo, representacional e investigativo se combinam ao longo de todo o percurso. Não precisam receber partes próprias.

---

# Parte II — Arquitetura do Texto Teórico

## 10. Visão geral e distribuição da profundidade

| Parte | Pergunta orientadora | Função e profundidade relativa |
|---|---|---|
| I — A linguagem das afirmações matemáticas | Qual é a diferença entre representar um objeto e afirmar algo sobre ele? | Introdução conceitual relativamente breve. |
| II — Estrutura lógica das afirmações | Como combinar, negar e transformar condições? | Desenvolvimento estrutural e fluência intermediária. |
| III — Condições e relações matemáticas | O que uma condição garante ou exige? | Aprofundamento das relações lógicas e da suficiência dos dados. |
| IV — Generalidade, existência e quantificação | Para quais objetos vale uma afirmação e como as escolhas podem depender umas das outras? | Maior densidade conceitual e investigativa; integração final. |

O problema dos complementos é o fio condutor: começa com uma soma simples e a ambiguidade de “outro”; reaparece quando se combinam condições; ganha alcance por quantificação e culmina em caracterizações gerais. As retomadas devem produzir trabalho novo. A prática não precisa repetir esse objeto para manter a continuidade matemática.

## 11. Parte I — A linguagem das afirmações matemáticas

### 11.1. Conteúdo contratado

- Objeto matemático, numeral, expressão, valor e representação. Igualdade como afirmação de que duas expressões designam o mesmo objeto.
- Proposição e valor lógico; distinção entre declaração, pergunta e ordem. Lógica clássica bivalente. Verdade e conhecimento da verdade; afirmação sob interpretação determinada.
- Variável, atribuição, domínio, expressão literal, sentença aberta e condição. Coerência das ocorrências de uma variável; letras distintas não exigem valores distintos.
- Tabelas de atribuição que separam o valor de uma expressão da verdade de condições. Exemplos que mostram o papel da igualdade nas fronteiras de desigualdades.
- Sentença aberta verdadeira sob toda atribuição, como $x=x$: a abertura não depende da variação do valor lógico.

### 11.2. Encadeamento e saída local

A distinção entre $10-x$ e $10-x>5$ permite passar da designação de uma resposta à formulação de uma condição. A comparação entre $x+y=10$ e $x\ne y$ revela a necessidade de combinar exigências, preparando a Parte II.

Ao final, o estudante deve conseguir produzir e interpretar condições simples e distinguir uma atribuição de uma afirmação sobre a escolha. Não pressupor ainda o fechamento formal mediante quantificadores.

### 11.3. Âncoras no mestre aprovado

- “O que uma expressão designa e o que uma afirmação diz”.
- “Uma letra e seus possíveis valores”.

## 12. Parte II — Estrutura lógica das afirmações

### 12.1. Conectivos e tabelas-verdade

Negação $\neg p$, conjunção $p\land q$, disjunção inclusiva $p\lor q$ e disjunção exclusiva. O ou exclusivo é construído com os conectivos disponíveis:

$$
(p\lor q)\land\neg(p\land q)
\equiv (p\land\neg q)\lor(\neg p\land q).
$$

A disjunção inclusiva é a convenção de $\lor$. Uma tabela-verdade enumera as valorações das letras proposicionais. Duas letras têm quatro valorações; três têm oito; $n$ letras distintas têm $2^n$, por duplicação sucessiva das possibilidades. Repetir a mesma letra não cria uma nova escolha. Condições concretas podem realizar apenas parte dessas linhas. A condicional e o bicondicional são desenvolvidos sistematicamente na Parte III.

### 12.2. Sintaxe e semântica

Conectivo principal, partes componentes, alcance, agrupamento e parênteses. Comparar $\neg(p\land q)$ com $(\neg p)\land q$; comparar $(p\land q)\lor r$ com $p\land(q\lor r)$. Ler a estrutura de fora para dentro e avaliar as partes de dentro para fora. Introduzir árvores sintáticas simples, sem gramática formal ou algoritmos de análise sintática.

No mestre definitivo, a árvore de $\neg(p\land q)$ tem raiz $\neg$, filho $\land$ e folhas $p,q$. A de $(\neg p)\land q$ tem raiz $\land$, filhos $\neg,q$, e $p$ como filho de $\neg$. Esses dados autorizam posterior desenho em SVG, mas permitem também tarefas de leitura e construção em Markdown.

### 12.3. Equivalências e transformação

Equivalência lógica proposicional significa igualdade do valor lógico em todas as valorações das letras envolvidas. Usar $\equiv$ para a relação metalinguística. As identidades contratadas são:

| Família | Identidades |
|---|---|
| Dupla negação | $\neg\neg p\equiv p$ |
| De Morgan | $\neg(p\land q)\equiv\neg p\lor\neg q$; $\neg(p\lor q)\equiv\neg p\land\neg q$ |
| Comutatividade | $p\land q\equiv q\land p$; $p\lor q\equiv q\lor p$ |
| Associatividade | $(p\land q)\land r\equiv p\land(q\land r)$; $(p\lor q)\lor r\equiv p\lor(q\lor r)$ |
| Idempotência | $p\land p\equiv p$; $p\lor p\equiv p$ |
| Distributividade | $p\land(q\lor r)\equiv(p\land q)\lor(p\land r)$; $p\lor(q\land r)\equiv(p\lor q)\land(p\lor r)$ |

Justificar as leis por significados, tabelas ou análise de casos e utilizá-las em transformações compostas. A substituição de uma parte por fórmula logicamente equivalente preserva o valor de contextos proposicionais. Uma coincidência isolada não autoriza essa substituição geral.

Não exigir formas normais sistemáticas, minimização booleana ou catálogo extenso de identidades adicionais. Uma reconstrução particular de fórmula a partir de uma coluna pode ser tarefa de descoberta.

### 12.4. Tautologia, contradição e contingência

Classificar fórmulas pela totalidade das valorações. $p\lor\neg p$ é tautologia; $p\land\neg p$ é contradição; $p\land q$ é contingência para letras independentes. Uma fórmula contingente pode ser impossível ou verdadeira em todo domínio quando suas letras recebem significados concretos. Distinguir impossibilidade da forma e impossibilidade decorrente dos objetos ou do domínio.

### 12.5. Âncoras no mestre aprovado

“Como combinar condições”; “Ler de fora para dentro, calcular de dentro para fora”; “Quando duas escritas podem substituir uma à outra”; “Reorganizar uma condição sem alterar seu sentido”; “O que se pode saber apenas pela forma”.

## 13. Parte III — Condições e relações matemáticas

### 13.1. Condicional e implicação material

A condicional $p\to q$ é falsa precisamente na valoração V,F. Antecedente e consequente. Verdade com antecedente falso não determina o valor de $q$. A implicação material não codifica causalidade, temporalidade, relevância empírica ou explicação.

$$
(p\to q)\equiv\neg p\lor q,
\qquad
\neg(p\to q)\equiv p\land\neg q.
$$

Construir a interpretação a partir da violação e não da memorização de tabela.

### 13.2. Três escalas e consequência proposicional

| Escala | Pergunta |
|---|---|
| Instância | A condicional é verdadeira sob esta atribuição? |
| Domínio | A regra vale para todos os objetos admissíveis? |
| Forma lógica | Toda valoração que satisfaz $A$ satisfaz também $B$? |

$A\models B$ representa consequência lógica proposicional: vale precisamente quando $A\to B$ é tautologia. $\to$ é conectivo de uma fórmula; $\models$ é relação metalinguística. Uma única valoração falsificadora basta para refutar a consequência. A ausência de antecedente satisfatível pode tornar a consequência vacuamente válida, sem estabelecer o consequente isoladamente.

Exemplo central: ser maior que 7 implica ser maior que 2 pela ordem numérica, não pela forma de duas letras proposicionais independentes. A propriedade do domínio precisa permanecer explícita. O estudo sistemático de premissas e inferências pertence a 1.2.

### 13.3. Direção das condicionais

| Forma | Fórmula |
|---|---|
| Original | $p\to q$ |
| Recíproca | $q\to p$ |
| Inversa | $\neg p\to\neg q$ |
| Contrapositiva | $\neg q\to\neg p$ |

Original e contrapositiva são logicamente equivalentes; recíproca e inversa também. Não há equivalência geral entre as duas famílias. Negar a original produz $p\land\neg q$, não a inversa. A teoria exemplifica a contraposição com paridade e com a soma de dois inteiros maior que 20, sem instituir um curso de métodos de prova.

### 13.4. Necessidade e suficiência

Quando a regra $P(x)\to Q(x)$ vale para todo objeto de um domínio, $P$ é suficiente para $Q$ e $Q$ é necessária para $P$. Examinar os quatro regimes: necessária apenas, suficiente apenas, necessária e suficiente, nenhuma das duas. Mostrar a direção correta de “P se Q”, “P somente se Q”, “P sempre que Q” e “se e somente se”.

Uma instância verdadeira não estabelece a relação geral. A classificação pode mudar com o domínio. Uma condição impossível pode ser formalmente suficiente sem oferecer um caso de partida. As afirmações devem ser justificadas e as relações falsas refutadas por exemplos adequados.

### 13.5. Bicondicional, definição e caracterização

$$
(p\leftrightarrow q)\equiv(p\to q)\land(q\to p)
\equiv(p\land q)\lor(\neg p\land\neg q).
$$

Distinguir verdade de um bicondicional numa valoração, equivalência proposicional e coincidência de propriedades em um domínio. $A\equiv B$ no cálculo proposicional equivale a $A\leftrightarrow B$ ser tautologia. Definição estabelece significado; caracterização demonstra um critério equivalente. Justificar ambas as direções.

Recursos auxiliares efetivamente disponibilizados: múltiplo de inteiro positivo $d$ é um inteiro da forma $dk$; par $2k$; ímpar $2k+1$, com $k$ inteiro. O mestre justifica o critério decimal de paridade em inteiros positivos mediante $n=10a+b$ e a paridade de $10a$. Não extrapolar automaticamente esse critério para outras divisibilidades ou bases sem fornecer o suporte necessário.

### 13.6. O que os dados realmente determinam?

A teoria utiliza uma adaptação identificada da questão 20 da primeira fase da OBMEP 2012, nível 1, sobre três casais que compram livros. O argumento identifica Pedro como maior comprador; duas distribuições admissíveis demonstram que sua quantidade de livros não está determinada. A retirada seletiva de dados examina quais informações são dispensáveis para identificar o vencedor e quais conclusões se perdem quando se retiram condições.

A função matemática é distinguir existência de cenário, garantia em todos os cenários, determinação, indeterminação e suficiência de informações. Para refutar a determinação de uma resposta, construir dois cenários compatíveis com os dados que discordem quanto ao resultado procurado. Para garantir uma resposta, justificar seu caráter geral.

### 13.7. Âncoras no mestre aprovado

“Que caso desmente uma condicional?”; “Uma linha, um domínio e todas as valorações”; “Direção, recíproca e contraposição”; “O que basta e o que é indispensável”; “Duas direções, uma definição e uma caracterização”; “O que os dados realmente determinam?”.

## 14. Parte IV — Generalidade, existência e quantificação

### 14.1. Predicados, domínios e quantificadores

Predicados de uma ou várias variáveis; propriedade e relação; ordem dos argumentos. Interpretação fixa domínio e significado dos símbolos; atribuição escolhe valores para variáveis livres. $\forall$ significa “para todo”; $\exists$ significa “existe pelo menos um”. Escrever $\forall x\in D\,P(x)$ e $\exists x\in D\,P(x)$, introduzindo localmente $\in$ e chaves. Trabalhar com domínios de quantificação não vazios, admitindo restrições que não selecionem objetos.

Em domínios finitos, quantificação pode ser examinada por conjunção ou disjunção exaustiva das instâncias; essa enumeração não se estende automaticamente a domínios infinitos.

### 14.2. Alcance, ocorrências livres e ligadas

A fórmula $\exists y\,(x+y=10)$ liga $y$ e conserva $x$ livre. Uma fórmula fechada não possui ocorrências livres e, fixada a interpretação, exprime proposição. Uma letra pode ter ocorrências livres e ligadas em partes diferentes da fórmula. A renomeação deve substituir exatamente as ocorrências ligadas pelo quantificador correspondente, usando letra nova que evite captura.

Exemplo de captura efetivamente estudado: substituir indevidamente $y$ por $x$ em $\exists y\,(x+y=10)$ produz $\exists x\,(x+x=10)$ e altera o sentido. Entre inteiros positivos, atribuir 10 ao $x$ livre torna a primeira falsa, enquanto a segunda é verdadeira. Não exigir teoria formal de substituição.

### 14.3. Generalidade e evidência

| Afirmação | Para estabelecer a verdade | Para estabelecer a falsidade |
|---|---|---|
| Universal | Justificar todos os casos admissíveis, por argumento geral ou enumeração completa quando cabível. | Exibir ou garantir um contraexemplo admissível. |
| Existencial | Exibir ou garantir uma testemunha admissível. | Justificar que nenhuma testemunha admissível existe. |

Distinguir verificação particular, conjectura, exaustão e demonstração. Existência pode ser garantida sem identificação antecipada da testemunha (exemplo teórico dos três cartões e duas paridades). Não confundir refutar uma afirmação com encontrar falha na justificativa que a acompanha.

### 14.4. Existência, unicidade e identificação

A teoria definitiva disponibiliza explicitamente os seguintes recursos, que não estavam todos formalizados no experimento:

$$
\exists! x\,P(x)\equiv
\exists x\,\bigl(P(x)\land\forall y\,(P(y)\to y=x)\bigr).
$$

$$
\forall x\,\forall y\,\bigl((P(x)\land P(y))\to x=y\bigr).
$$

A segunda fórmula exprime **no máximo uma** testemunha; não garante existência. Uma solução pode ser única sem que sua identidade esteja determinada pelas informações disponíveis (por exemplo, a posição de um cartão ímpar entre cartões embaralhados).

A negação da existência única é:

$$
\neg(\exists!x\,P(x))\equiv
(\forall x\,\neg P(x))\lor
\exists x\,\exists y\,(P(x)\land P(y)\land x\ne y).
$$

Ela admite zero testemunhas ou pelo menos duas distintas. O estudante deverá distinguir “pelo menos uma”, “no máximo uma”, “exatamente uma”, “pelo menos duas” e identificação efetiva, sem antecipar métodos gerais de resolução de equações ou funções.

### 14.5. Negação de generalizações

$$
\neg\forall x\,P(x)\equiv\exists x\,\neg P(x),
\qquad
\neg\exists x\,P(x)\equiv\forall x\,\neg P(x).
$$

Justificar a transformação pelo significado das afirmações, não por mera troca de símbolos. Integrar De Morgan e negação de condicionais. Na Parte IV, $\equiv$ entre fórmulas quantificadas se refere à concordância em todas as interpretações admissíveis e, havendo ocorrências livres, em todas as atribuições a elas; não confundir com simples coincidência num domínio fixado.

### 14.6. Restrição e vacuidade

Uma universal restrita se escreve $\forall x\,(A(x)\to B(x))$; a busca existencial de um objeto de tipo $A$ com propriedade $B$ se escreve $\exists x\,(A(x)\land B(x))$. Trocar os conectivos altera a afirmação. Uma restrição vazia num domínio não vazio torna a universal verdadeira por vacuidade, mas não garante a existência de um caso do tipo procurado.

$$
\neg\forall x\,(A(x)\to B(x))
\equiv\exists x\,(A(x)\land\neg B(x)).
$$

O contraexemplo precisa reunir hipótese verdadeira e conclusão falsa no mesmo objeto.

### 14.7. Ordem, dependência e uniformidade

Com domínios fixos $D$ e $E$ e relação $R(x,y)$:

$$
\forall x\in D\,\exists y\in E\,R(x,y)
\qquad\text{e}\qquad
\exists y\in E\,\forall x\in D\,R(x,y).
$$

A primeira permite resposta dependente de $x$ (não exige que varie); a segunda exige alguma resposta comum que funciona independentemente de $x$ (não exige que seja única). A segunda garante a primeira; a recíproca não vale em geral. Em uma tabela relacional: alguma marca por linha versus uma coluna inteiramente marcada. A existência de uma única marca por linha não garante coluna comum. Uma coluna comum não impede várias marcas numa linha nem várias colunas comuns.

Com domínios fixos e predicado preservado, permutar quantificadores do mesmo tipo conserva a afirmação. Permutar tipos diferentes pode alterar o sentido. Não trocar as posições de $x,y$ nos argumentos de $R$ nem supor simetria da relação. A ordem dos quantificadores expressa dependência lógica, não uma ordem obrigatória de cálculo.

### 14.8. Negação de quantificadores alternados

$$
\neg\forall x\,\exists y\,R(x,y)
\equiv\exists x\,\forall y\,\neg R(x,y),
$$

$$
\neg\exists y\,\forall x\,R(x,y)
\equiv\forall y\,\exists x\,\neg R(x,y).
$$

A primeira negação exige uma linha inteira sem resposta; a segunda, alguma falha para cada resposta fixa, possivelmente em linhas diferentes. Uma única dupla fracassada não basta para nenhuma das conclusões gerais sem justificar o alcance restante. Manter domínios, variáveis, agrupamento e predicado ao transformar.

### 14.9. Generalidade em domínios infinitos

Entre os inteiros positivos, $\forall x\,\exists y\,(x<y)$ é verdadeira com $y=x+1$. Não existe inteiro positivo maior que todos os demais: para a versão estrita, $x=y$ já é objeção; para $\exists y\,\forall x\,(x\le y)$, o contraexemplo a qualquer candidato é $x=y+1$. A mesma construção pode servir de testemunha ou de refutação conforme a afirmação investigada.

Não pressupor cardinalidade infinita, axiomas da ordem, completude ou teoria formal dos conjuntos infinitos.

### 14.10. Âncoras no mestre aprovado

“De uma condição a uma afirmação sobre o domínio”; “O que ficou livre?”; “O alcance de uma verificação”; “Quantas respostas há e o que sabemos delas?”; “Como negar uma generalização”; “Restringir uma regra e procurar uma exceção”; “A ordem das escolhas”; “Como fracassa uma escolha dependente”; “Quando o tabuleiro não termina”; “Investigação integradora — O jogo dos complementos”.

## 15. Investigação integradora — O jogo dos complementos

Fixar $N$ inteiro positivo, $s$ inteiro e $D_N=\{1,2,\ldots,N\}$. As duas escolhas devem pertencer ao mesmo domínio. Variar o alvo, o tamanho da lista, a possibilidade de repetição e a dependência entre escolhas.

| Modalidade | Promessa | Caracterização necessária e suficiente |
|---|---|---|
| A — Resposta dependente com repetição | $\forall x\in D_N\,\exists y\in D_N\,(x+y=s)$ | $s=N+1$ |
| B — Resposta dependente sem repetição | $\forall x\in D_N\,\exists y\in D_N\,((x+y=s)\land(x\ne y))$ | $s=N+1$ e $N$ par |
| C — Resposta fixa com repetição | $\exists y\in D_N\,\forall x\in D_N\,(x+y=s)$ | $N=1$ e $s=2$ |

**Necessidade e suficiência na modalidade A.** A escolha $x=1$ exige $s\le N+1$, e $x=N$ exige $s\ge N+1$. Logo, $s=N+1$. A construção $y=N+1-x$ pertence a $D_N$ para cada $x$ permitido e satisfaz a soma. A resposta é única para cada $x$.

**Modalidade B.** Como toda resposta sem repetição também satisfaz A, o alvo continua forçosamente $N+1$. A única obstrução é o ponto fixo $2x=N+1$. Se $N$ é par, $N+1$ é ímpar e o ponto fixo inteiro não existe; se $N=2k+1$ é ímpar, $x=k+1$ exige repetir a primeira escolha. A impossibilidade inclui $N=1$.

**Modalidade C.** Para $N\ge2$, uma resposta comum precisaria satisfazer $1+y=s$ e $2+y=s$, impossível. Para $N=1$, a única dupla é $(1,1)$ e o alvo exigido é 2.

As três caracterizações foram construídas e demonstradas no mestre definitivo. Integram formulação, condições compostas, necessidade e suficiência, quantificadores, dependência, unicidade, casos extremos e argumento geral. A caracterização é parte do conhecimento disponível, não modelo a ser repetido mecanicamente no exercício integrador final.

O texto encerra perguntando por que as duas extremidades bastam para estabelecer a necessidade do alvo, mas não bastam, sem uma construção adicional, para provar sua suficiência. Essa questão conduz naturalmente ao Tópico 1.2.

---

# Parte III — Arquitetura do Texto Prático

## 16. Contrato de entrada prático e contrato negativo

A prática definitiva deve tomar como referência o mestre aprovado, não o experimental. Pode exigir o conhecimento efetivamente construído nas quatro Partes, considerando o ponto de uso. Os cinco movimentos são cumulativos e integradores; não pressupõem que tudo o que foi acompanhado na leitura já esteja disponível de forma autônoma. A aquisição de fluência e a retirada gradual de apoio fazem parte da autoria prática.

| Conhecimento ou técnica não exigível como pré-requisito | Desenvolvimento posterior |
|---|---|
| Métodos sistemáticos de demonstração, cálculo de inferências e prova formal | 1.2 |
| Operações, inclusão e propriedades de conjuntos; conjunto das partes | 1.3 |
| Indução matemática | 2.4 |
| Divisibilidade avançada, fatoração geral e aritmética modular | 2.5 e 2.6 |
| Manipulações algébricas sistemáticas, equações e inequações | Macroestrutura 4 |
| Teoria formal de relações e funções | 6.1 e desenvolvimentos posteriores; relações de equivalência e ordem em 9.1 |
| Técnicas combinatórias gerais e algoritmos de enumeração avançados | Macroestrutura 9 |
| Teoria dos conjuntos infinitos, limites e cálculo | 9.6 e Macroestrutura 11 |
| Formalismos lógicos avançados e demais horizontes | Fora do contrato do Tópico |

São legítimas pequenas enumerações, listas finitas, argumentos elementares, comparações de extremos, definições locais necessárias e descobertas acessíveis com o repertório construído. O conhecimento novo pode ser objeto de descoberta, mas não requisito tácito para começar. Uma solução alternativa espontânea mais avançada pode ser válida; o gabarito precisa disponibilizar ao menos uma via acessível e respeitar eventual método explicitamente solicitado.

## 17. Estrutura prática aprovada

O Texto Prático organiza-se em cinco movimentos. O núcleo de entrega é composto por exercícios e Gabarito Comentado, com correspondência inequívoca. Não impor blocos, quizzes, desafios, níveis fixos ou quotas de questões. A prática predominantemente acumulada pode conter sequências locais de aquisição e estabilização quando necessárias.

### Movimento I — Ler, interpretar e formular

**Base predominante:** Parte I, com retomadas pertinentes das Partes II e IV.

**Ação:** classificar escritas; distinguir expressão, afirmação, pergunta e ordem; avaliar atribuições; construir sentenças abertas verdadeiras sob toda atribuição ou com verdade variável; traduzir condições; identificar ambiguidades.

**Evidência:** o estudante formula escritas próprias, conserva a identidade das variáveis e distingue desconhecimento, abertura e falsidade. Não reduzir a atividade à repetição de definições.

### Movimento II — Construir e transformar condições

**Base predominante:** Parte II, recuperando os conceitos da Parte I.

**Ação:** construir tabelas-verdade; separar valorações de atribuições; identificar agrupamento e conectivo principal; negar e transformar fórmulas; interpretar ou construir árvores simples; reconstruir fórmula a partir de uma seleção de linhas; comparar fórmulas; localizar transformações inválidas.

**Evidência:** fluência simbólica com controle semântico, capacidade de escolher linhas decisivas e justificar equivalências. Inverter a pergunta (da coluna para a fórmula) é uma oportunidade de construção, não apenas de cálculo.

### Movimento III — Investigar relações e consequências

**Base predominante:** Parte III, integrando as transformações da Parte II.

**Ação:** identificar violações; distinguir original, recíproca, inversa, contrapositiva e negação; construir condições necessárias e suficientes; comparar instâncias e domínios; distinguir consequência proposicional de validade com propriedades aritméticas; investigar determinação, compatibilidade e suficiência de dados; justificar as duas direções de uma caracterização.

**Evidência:** o estudante seleciona a direção correta, constrói contraexemplos admissíveis e reconhece o que os dados permitem concluir. Distinguir grupo de informações **minimal por inclusão** (nenhuma informação pode ser retirada sem perder a garantia) de grupo de **cardinalidade mínima** (menor quantidade possível entre todos os grupos). A terminologia formal de conjuntos não precisa ser exigida: o enunciado deve esclarecer qual dessas condições está pedindo.

### Movimento IV — Controlar generalidade, existência e dependência

**Base predominante:** Parte IV, integrando as demais Partes.

**Ação:** formular, fechar, negar e comparar sentenças quantificadas; identificar ocorrências livres e ligadas; renomear com segurança; construir domínios contrastantes, testemunhas e contraexemplos; distinguir existência, unicidade, no máximo uma e identificação; investigar restrição, vacuidade e alternância de quantificadores; construir tabelas relacionais e examinar a ordem de escolhas.

**Evidência:** o estudante controla o alcance das afirmações, distingue falha de uma linha inteira de falha em cada coluna e justifica o que é ou não possível sem confundir resposta comum com resposta única.

### Movimento V — Investigar, caracterizar e generalizar

**Base:** integração das quatro Partes.

**Ação:** explorar problemas que não anunciam o método; comparar cenários, investigar condições, encontrar construções, excluir alternativas, justificar casos extremos e formular caracterizações. Trabalhar com informações incompletas, configurações discretas, regras de aceitação, domínios variáveis, existência e impossibilidade.

**Evidência:** transferência para situações cuja estrutura não é mera reprodução do jogo dos complementos; escolha autônoma de representação e estratégia; argumento suficiente para a totalidade dos casos contratados. O problema final deverá exigir investigação estrutural própria, sem fornecer a demonstração da teoria como procedimento pronto.

## 18. Progressão, fluência e autonomia

A progressão não se limita a aumentar o tamanho das fórmulas, número de variáveis ou extensão do cálculo. Deve variar a ação matemática: reconhecer, executar, inverter a pergunta, construir, justificar, escolher estratégia e generalizar. A concentração de fluência simbólica no Movimento II é compatível com posteriores retomadas da mesma operação sob exigências novas.

Distinguir dificuldade-alvo, dificuldade auxiliar e dificuldade acidental. Repetição funcional é legítima para estabilizar a execução; repetição meramente cosmética não garante transferência. A retirada de orientação deve preservar os dados e hipóteses necessários, devolvendo ao estudante decisões antes assumidas pelo material.

Precedente significativo: questão 34 do experimento fornece uma tabela e exige interpretação, negação e reparo mínimo; questão 35 indica o formato, mas exige que o estudante construa a relação; questão 44 deixa aberta a escolha de representação e estratégia. Preservar essa progressão funcional quando pertinente, sem obrigar a conservação literal das três questões.

## 19. Aproveitamento do Texto Prático experimental

O precedente contém 44 questões com 44 resoluções. Sua distribuição é histórica, não quota da nova versão.

| Movimento | Questões experimentais | Função observada |
|---|---|---|
| I | 1–6 (6) | Valor, referência, atribuição, formulação e contraste de leituras. |
| II | 7–16 (10) | Valorações, agrupamento, construção de fórmulas, auditoria de transformações, informação parcial. |
| III | 17–26 (10) | Violações, direção, critérios, limites, informações mínimas e incompatibilidade. |
| IV | 27–38 (12) | Fechamento, evidência, domínios, testemunhas, relações e estratégias. |
| V | 39–44 (6) | Informação parcial, critérios decimais, possibilidades numéricas e caracterizações. |

O conjunto deve ser lido e auditado à luz da teoria definitiva. Preservar as questões que continuem corretas, acessíveis e funcionalmente necessárias. Reformular ou substituir as que contenham lacunas, redundância sem ganho, pré-requisitos indevidos, apoios excessivos ou enunciados incompatíveis com a nova exposição. Resolver novamente cada questão alterada e conferir também as preservadas. Não considerar as verificações históricas uma aprovação da versão definitiva.

Famílias particularmente relevantes do precedente:

| Questões | Valor arquitetônico a examinar |
|---|---|
| 7, 10 e 16 | Da avaliação de condições à construção de fórmula e investigação de informação desconhecida. |
| 17–23 | Violação, direção, contraposição, consequência, necessidade, suficiência e caracterização. |
| 24–26 e 39 | Conclusão sem identificação, exaustão, informações indispensáveis, cenários compatíveis ou incompatíveis. |
| 27–29 | Fechamento, unicidade, ocorrências livres e ligadas, captura e alcance. |
| 31–38 | Domínios, vacuidade, testemunhas, ordem de quantificadores, negação e construção de relações. |
| 34, 35 e 44 | Passagem de representação fornecida para construção e escolha autônoma. |
| 40–43 | Transferência, casos extremos, investigação de critérios e configurações finitas. |
| 41 e 44 | Problemas de transferência estrutural distintos do jogo teórico dos complementos. |

O Registro Técnico documenta verificações finitas de certas questões, entre elas os grupos de dados de 25, os reparos mínimos de 34, as seleções de 32 e 44 e casos numéricos de 41–42. A demonstração geral deve permanecer no gabarito. A experiência não certifica fluência, retenção ou eficácia pedagógica.

## 20. Sincronização com o Texto Teórico definitivo: pontos de refinamento

A arquitetura aprovada foi cumprida na teoria. Não se propõe reabrir seu escopo. Os pontos abaixo especificam o que o projeto prático deve conferir em sua cobertura antes de decidir se preserva, adapta ou acrescenta questões.

| Recurso agora explicitamente construído | Implicação para a revisão prática |
|---|---|
| Árvores sintáticas e leitura estrutural de fórmulas | Verificar se há oportunidades reais de ler, construir e distinguir árvores, sem depender somente de preenchimento de tabelas. |
| Distinção entre atribuição, valoração e interpretações | Conferir que os problemas com condições concretas não pressupõem realização de todas as valorações proposicionais. |
| Relação $\models$ e tautologia condicional | Examinar cobertura de consequência proposicional, relação com $\to$ e antecedente impossível. |
| Equivalência em diferentes regimes | Diferenciar equivalência proposicional, concordância num domínio e equivalência de fórmulas quantificadas no regime adotado. |
| Existência única formalizada por $\exists!$ | Atualizar o estatuto das atividades que anteriormente solicitavam sua construção sem que a teoria apresentasse a fórmula. Pode-se pedir interpretação, reconstrução justificada ou aplicação, evitando simples cópia. |
| No máximo uma e negação da existência única | Conferir cobertura dos casos zero, um e pelo menos dois; distinguir unicidade de identificação. |
| Captura e renomeação segura | Solicitar controle das ocorrências e, quando pertinente, uma atribuição que evidencie a mudança de sentido. |
| Múltiplas respostas comuns | Verificar situações com várias colunas completas; não confundir uniformidade com unicidade. |
| Permutação de quantificadores do mesmo tipo | Controlar domínios fixos, ordem dos argumentos e ausência de simetria presumida. |
| Três modalidades do jogo dos complementos | Utilizar o conhecimento para transferência, sem transformar a investigação final da prática em repetição da caracterização teórica. |
| Critério decimal de paridade e suficiência de dados | Permitir novas investigações acessíveis, explicitando dados, fronteiras e obrigação de demonstrar as duas direções quando se pede caracterização. |

O delimitador excedente que bloqueava o antigo mestre experimental foi corrigido no Texto Mestre definitivo. O experimento original mantém seu estatuto histórico. Não corrigir nem regenerar a edição experimental durante a autoria prática.

## 21. Cobertura e critérios de suficiência das respostas

A seguinte matriz serve de interface de cobertura; não define número de questões por competência.

| Base | Evidência a obter na prática |
|---|---|
| I | Classificar e formular escritas, atribuir valores coerentemente, interpretar domínio e detectar ambiguidade. |
| II | Avaliar e construir fórmulas, justificar transformações, identificar conectivo principal, classificar por valorações e separar aparência de significado. |
| III | Determinar direção, exibir violações, justificar equivalências e consequências, comparar condições, investigar compatibilidade e determinação. |
| IV — quantificação simples | Fechar e negar afirmações, produzir testemunhas e contraexemplos, justificar exaustão e distinguir restrição de existência. |
| IV — unicidade | Distinguir existência, no máximo uma, exatamente uma, negação da unicidade e identificação; justificar condições de unicidade. |
| IV — dependência | Interpretar prefixos, construir relações, distinguir escolhas dependentes e comuns, negar alternâncias e preservar domínios e argumentos. |
| Integração | Escolher recursos, investigar casos, estabelecer necessidade e suficiência, excluir possibilidades e transferir estruturas a problemas novos. |

Uma resposta correta não é sempre suficiente. Em problemas de existência, exigir testemunha ou argumento de existência adequado; em impossibilidade, excluir todas as alternativas admissíveis; em caracterização, demonstrar necessidade e suficiência; em mínimo ou máximo, atingir o valor e justificar por que não pode ser melhorado; em enumeração, justificar completude. Quando houver várias respostas legítimas, estabelecer critérios de suficiência em vez de impor exclusivamente a solução-modelo.

O Gabarito Comentado deverá respeitar a mesma matemática e as mesmas condições dos enunciados, explicar estratégias decisivas, reconhecer alternativas válidas e desenvolver argumentos proporcionais ao comando. Não usar técnicas futuras como única via. Não transformar o gabarito em outra exposição teórica nem antecipá-lo nas atividades destinadas à tentativa independente.

---

# Parte IV — Investigação bibliográfica e representacional

## 22. Regime bibliográfico

O Texto Mestre definitivo registra como utilizadas as seguintes referências. Trata-se da proveniência declarada na revisão aprovada; este documento de transferência não certifica nova consulta integral a cada obra.

| Fonte | Recorte registrado pelo mestre e contribuição |
|---|---|
| Richard Hammack — *Book of Proof*, 3ª ed., versão 3.4 | Cap. 2, §§2.5–2.8: tabelas, equivalência, quantificação e leitura de condicionais com variáveis. |
| Kenneth H. Rosen — *Discrete Mathematics and Its Applications*, 8ª ed. | Cap. 1, §§1.1, 1.3, 1.4 e 1.5: condicionais associadas, equivalências, predicados, unicidade e ordem dos quantificadores. |
| Gelson Iezzi e Carlos Murakami — *Fundamentos de Matemática Elementar*, vol. 1, 9ª ed., 2013 | Cap. I, itens I e II: proposição, expressão aberta e negação de desigualdades; terminologia brasileira. |
| *forall x: Calgary*, Fall 2025 | [Cap. 27, §27.3](https://forallx.openlogicproject.org/html/Ch27.html): alcance e ocorrências livres e ligadas. |
| Yuriko Yamamoto Baldin e Aparecida Francisco da Silva — *Resolução de problemas na sala de aula*, vol. 1, 2016 | [Parte 3, §3.1, pp. 46–49](https://portaldosaber.obmep.org.br/uploads/material_teorico/a25843me6wowk.pdf#page=46): questão 20 da OBMEP 2012, nível 1, adaptada na Parte III. |

Para a autoria prática, investigar os acervos teórico, prático e formativo segundo as necessidades de cobertura, dificuldade e transferência. Além das fontes estruturantes, considerar:

- Oscar Levin, *Discrete Mathematics: An Open Introduction*, especialmente [quantificação e exercícios](https://discrete.openmathbooks.org/dmoi2/sec_quantifiers.html).
- OpenStax, *Contemporary Mathematics*, para transição entre linguagem verbal e formal.
- OBMEP, coleções de problemas e provas nacionais ou estrangeiras pertinentes ao contrato; consultar enunciado, solução e versão efetivos.
- Fomin, Genkin e Itenberg, *Mathematical Circles*; Pólya, *How to Solve It*; Zeitz, *The Art and Craft of Problem Solving*, para investigação, heurística e autonomia.

O Registro Técnico experimental documenta consultas a Hammack, OpenStax, Levin e ao problema [Alguém Mentiu](https://clubes.obmep.org.br/blog/probleminha-alguem-mentiu/) dos Clubes de Matemática da OBMEP, utilizado como inspiração da questão 26. Também registra fontes apenas localizadas ou inspecionadas e limitações do Git LFS. Não atribuir à nova produção acesso direto que pertenceu somente ao experimento ou ao mestre teórico.

Distinguir identificação, inspeção, consulta efetiva e contribuição incorporada. Um ponteiro Git LFS não constitui leitura do PDF. Preservar a classificação de questões autênticas, baseadas/adaptadas e originais; verificar fonte, edição, identificação e condições. Toda adaptação precisa ser resolvida como novo item. Não impor quotas de fontes ou de problemas externos; a seleção deve ampliar o trabalho matemático sem ultrapassar o contrato.

## 23. Regime representacional e multimodalidade

| Representação | Função matemática | Uso predominante |
|---|---|---|
| Tabelas de atribuições | Relacionar objetos, escolhas, valores e condições. | I e IV |
| Tabelas-verdade | Examinar valorações, equivalências, violações e estrutura. | II e III |
| Árvores sintáticas simples | Tornar visíveis conectivo principal, filhos e agrupamento. | II |
| Retas numéricas | Examinar fronteiras, ordem e extremos. | II e III |
| Diagramas de relações | Tornar perceptíveis garantias e restrições. | III |
| Tabelas relacionais / matrizes de incidência | Investigar generalidade, dependência e uniformidade. | IV |
| Configurações discretas | Explorar construções, impossibilidades e caracterizações. | IV e V prático |

Não exigir todos os formatos. Diagramas de Venn não constituem representação central do Tópico, pois a teoria dos conjuntos será desenvolvida em 1.3. Uma tabela relacional deverá especificar domínio de cada eixo, ordem dos argumentos, relação representada e significado de marcas e ausências.

Preservar a cadeia **Função matemática → Representação → Fidelidade → Implementação**. Distinguir representação fornecida, parcial, solicitada e livre. A escolha do regime deve corresponder à ação-alvo: interpretar uma figura não é o mesmo que construí-la ou escolher como representar o problema. A aparência, os títulos e as descrições acessíveis não devem oferecer pistas que antecipem decisões estratégicas.

O Markdown deve conter o significado matemático, os dados e as convenções necessários; LaTeX expressa a matemática. Representações já suficientemente especificadas podem ser materializadas na edição em SVG, MathML, HTML ou outro recurso pertinente. Não produzir código editorial como requisito da autoria prática. Não criar uma seção obrigatória “Visual para HTML”. Se um recurso avançado exigir arquivo externo, referenciá-lo e preservar os dados e a descrição matemática no mestre; a pasta `recursos/` é opcional e será criada apenas quando houver necessidade concreta. Qualquer interatividade futura deverá possuir alternativa estática suficiente para o estudo no PDF. Imagens geradas por IA não constituem fonte de verdade matemática.

---

# Parte V — Produção, auditoria e transferência entre projetos

## 24. Percurso de autoria prática

A arquitetura e o mestre teórico já estão aprovados. A próxima etapa é refinar a arquitetura prática no que se refere às atividades concretas, não reabrir o currículo.

1. Conferir este arquivo, a revisão do mestre teórico e as Diretrizes Práticas V4.0.
2. Examinar o Texto Prático experimental e seu Registro Técnico, verificando a cobertura do conhecimento efetivamente construído.
3. Investigar fontes pertinentes e decidir o aproveitamento, a adaptação e a criação de atividades; definir progressão e retirada de apoio.
4. Elaborar o Texto Prático e resolver integralmente todas as atividades, inclusive as preservadas e modificadas.
5. Recompor os cinco movimentos, auditar as atividades e soluções e verificar a correspondência com o mestre teórico.
6. Entregar candidato a Texto Mestre Prático definitivo em Markdown, acompanhado de relato conciso das verificações, decisões e limitações; submeter à aprovação do responsável.
7. Somente após aprovação dos mestres, encaminhar a produção editorial integrada aos documentos 01–03, com contrato próprio, emissão e auditoria da edição.

A unidade preferencial de produção continua sendo o Tópico. Uma matriz de cobertura ou registro técnico adicional pode ser útil quando a complexidade justificar, mas não é obrigatória como documento separado. Nenhuma atividade se torna definitiva pela simples existência no experimento.

## 25. Auditoria e encerramento

Conferir, de maneira proporcional:

- **Aderência:** identidade, contrato de entrada prático, contrato negativo, profundidade, fronteiras e dependências.
- **Cobertura:** oportunidades reais de mobilização das ações centrais, incluindo os aprofundamentos do mestre definitivo, sem repetição disfuncional.
- **Engenharia:** enunciados determinados, domínios e hipóteses explícitos, comandos correspondentes à evidência, casos degenerados, exigências de existência, unicidade, exaustão e optimalidade.
- **Progressão:** fluência, variedade funcional, retirada de apoio, escolhas autônomas e transferência além dos exemplos da teoria.
- **Matemática:** resolução de todas as atividades, controle de valorações, transformações, testemunhas, contraexemplos, limites e demonstrações; testes adversariais e computacionais quando úteis, sem confundi-los com prova geral.
- **Representação:** dados, escalas quando cabíveis, eixos, associações, marcas, domínios, fidelidade e ausência de pistas indevidas.
- **Gabarito:** correspondência integral, caminhos acessíveis, soluções alternativas legítimas e critérios de suficiência.
- **Proveniência e integridade:** referências efetivamente verificadas, identificação das adaptações, numeração, remissões, delimitadores e especificações matemáticas.

Se uma resolução aparentemente exigir teoria ausente, procurar primeiro uma via compatível. Se a técnica avançada for escolha do gabarito, alterar a solução; se a questão ultrapassar o contrato, adaptá-la, deslocá-la ou retirá-la; se uma ação central revelar lacuna efetiva do mestre teórico, identificar a passagem e devolver a decisão à autoria teórica. Se o problema for excesso de decisões novas simultâneas, ajustar os apoios. Se decorrer de repertório anterior insuficiente do estudante, recuperar seletivamente esse recurso. Não modificar silenciosamente o mestre congelado nem os limites da arquitetura.

O encerramento exige cumprimento do contrato, atividades e resoluções verificadas, e identificação das limitações restantes. A aprovação definitiva cabe ao responsável pelo Plano. A aprovação de um mestre não equivale à aprovação do outro, à homologação de ferramentas ou à validação da apostila. O experimento não comprova eficácia pedagógica.

## 26. Estado sincronizado e continuidade do trabalho

| Objeto | Estado nesta transferência |
|---|---|
| Arquitetura matemática local | Aprovada em 26/12/2026. |
| Texto Mestre Teórico V5.0 | Definitivo e congelado em 27/12/2026. |
| Texto Prático experimental | Precedente disponível para revisão crítica; não definitivo. |
| Texto Mestre Prático e Gabarito Comentado definitivos | Autoria e auditoria a realizar no projeto de prática. |
| Recursos visuais e edição integrada definitivos | Materialização posterior, condicionada aos mestres autorizados. |
| Apostila experimental | Preservada como ensaio histórico, não aprovada automaticamente pela nova teoria. |

**Nome previsto do futuro produto prático:** `Texto_Pratico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md`. Trata-se de convenção de identificação proposta para a entrega, não de arquivo existente.

**Destino previsto dos Textos Mestres aprovados no repositório:** `macroestruturas/v5.0/macroestrutura_01/topico_1-1/fontes/`. A publicação exige autorização e registro próprios.

## 27. Convenção de transferência para os próximos Tópicos

Por decisão do responsável pelo Plano, cada Tópico deverá possuir uma arquitetura matemática consolidada em Markdown para comunicação entre os projetos de teoria e prática. Este arquivo é a primeira aplicação dessa convenção.

A arquitetura deverá ser transferida após sua aprovação e sincronizada com o Texto Mestre Teórico quando este for consolidado. Deverá identificar o escopo, contratos, fronteiras, graus de profundidade, organização teórica e prática, investigação bibliográfica e representacional, evidências de saída e revisão do mestre de referência. A transferência ao projeto prático deve distinguir decisões aprovadas de orientações de refinamento, indicando eventuais mudanças em relação ao precedente.

Se a autoria prática revelar lacuna real da teoria ou da arquitetura, registrar a passagem, a consequência e a intervenção necessária para decisão do projeto responsável. Atualizar o arquivo de transferência quando houver alteração autorizada que afete a prática. Manter um único documento integrado por Tópico, sem produzir versões paralelas incompatíveis ou repetir integralmente os Textos Mestres. A convenção conecta os projetos sem criar uma nova camada normativa ou burocrática.

---

**Princípio de unidade:** a teoria constrói os recursos matemáticos; a prática desenvolve a capacidade de mobilizá-los, justificá-los e integrá-los em situações novas. O primeiro Tópico estabelece a linguagem que permitirá ao estudante passar da leitura de afirmações à construção autônoma de argumentos no Tópico 1.2.
