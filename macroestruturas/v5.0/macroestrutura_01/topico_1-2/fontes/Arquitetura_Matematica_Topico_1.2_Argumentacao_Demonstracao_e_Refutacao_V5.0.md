# Arquitetura Matemática — Tópico 1.2: Argumentação, Demonstração e Refutação

**Projeto:** Plano de Estudo Matemático V5.0 — Programa de Formação Matemática Fundamental  
**Macroestrutura 1:** Linguagem, Lógica e Raciocínio Matemático  
**Natureza:** arquitetura matemática integrada e documento de transferência entre os projetos de autoria teórica e prática  
**Estatuto:** arquitetura consolidada e autorizada como base de produção, em 31 de dezembro de 2026  
**Revisão do documento:** 1 — formalização anterior à autoria dos Textos Mestres  
**Sincronização com o Texto Mestre Teórico de 1.2:** a realizar após sua aprovação.

---

## 1. Finalidade, autoridade e uso do documento

Este arquivo formaliza a arquitetura apresentada na discussão do Tópico 1.2 e autorizada pelo responsável do Plano como base para produzir os respectivos Textos Mestres. Preserva o núcleo comum, as quatro Partes teóricas, os cinco movimentos práticos, os contratos curriculares, a investigação integradora e as condições de auditoria e transferência.

Não constitui um Texto Teórico, um Texto Prático, um Prompt-Mestre ou uma nova norma geral. As decisões de identidade, escopo, fronteiras, sequência matemática e resultados contratados orientam as duas autorias. Exemplos candidatos, famílias de atividades, fontes complementares, representações e escolhas de acabamento são propostas de implementação didática: podem ser refinados dentro do contrato, sem eliminar obrigações matemáticas nem alterar silenciosamente a arquitetura.

O Plano rege o currículo e a governança; as Estruturas Canônicas regem a arquitetura; as Diretrizes Teóricas e Práticas regem suas respectivas autorias; os Textos Mestres autorizados regem o conteúdo da edição; os documentos editoriais regem sua materialização. A precedência opera por competência. A autorização deste documento não aprova antecipadamente os mestres, a prática, a edição ou ferramentas.

## 2. Autoridades e materiais de referência

Repositório de produção: [plano_estudo_matematico](https://github.com/AlanzitoGameplays/plano_estudo_matematico). Repositório bibliográfico: [plano_estudo_matematico_corpus](https://github.com/AlanzitoGameplays/plano_estudo_matematico_corpus).

Revisão de partida consultada: branch main, commit 18ccb20222e7e53659857b15d6a353ad681c67bb. Os caminhos abaixo são relativos à raiz do repositório de produção.

| Documento | Caminho | Competência |
|---|---|---|
| Plano V5.0 | referencias/v5.0/fontes/Plano_de_Estudo_Matematico_V5.0.md | Identidade, currículo, dependências e governança. |
| Estruturas Canônicas V2.0 | regras/v5.0/Estruturas_Canonicas_Plano_Matematico_V2.0.md | Núcleo, arquiteturas, contratos e auditoria. |
| Diretrizes Teóricas V4.0 | regras/v5.0/Diretrizes_Construcao_Texto_Teorico_Matematico_V4.0.md | Construção de conceitos, justificações e demonstrações. |
| Diretrizes Práticas V4.0 | regras/v5.0/Diretrizes_Construcao_Texto_Pratico_Matematico_V4.0.md | Atividades, autonomia, resoluções e auditoria. |
| Sistema editorial | regras/v5.0/01_Diretrizes_Editoriais_V5.0.md; 02_Sistema_Tecnico_e_Componentes_V5.0.md; 03_Producao_e_Validacao_V5.0.md, na mesma pasta | Fidelidade, implementação, produção e validação. |
| Roteamento | AGENTS.md | Contexto suficiente, escopo e encerramento. |

Referências de continuidade em macroestruturas/v5.0/macroestrutura_01/topico_1-1/fontes/:

| Objeto | Arquivo | Identificador Git do conteúdo |
|---|---|---|
| Arquitetura de 1.1 | Arquitetura_Matematica_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md | 061b6236f5f22cb3e7be50f3badb1a32e742abc7 |
| Mestre teórico definitivo | Texto_Teorico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md | 07bbe8abbab43c3ae29d27ae1b2b4be7444ae1a8 |
| Mestre prático definitivo | Texto_Pratico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md | 739b14aecd229db8579a3823643a9aa4ba3072b9 |

O mestre teórico de 1.1 termina distinguindo a prova da necessidade do alvo no jogo dos complementos da prova de sua suficiência. A prática regular contém 50 questões, incluindo investigação de consequências (22), informações indispensáveis (27), testemunhas (30) e uma investigação final de identificação por consultas (50). Esses materiais são referências de entrada e continuidade, não modelos a copiar. Não confundir a prática regular com as 44 questões do precedente experimental.

---

# Parte I — Núcleo da Arquitetura Matemática

## 3. Identidade, finalidade e pergunta central

O Tópico 1.1 ensinou a controlar o significado, as condições de verdade e o alcance das afirmações matemáticas. O Tópico 1.2 transforma esses recursos em instrumentos de argumentação, demonstração e refutação.

**Pergunta central:** como estabelecer que uma conclusão matemática é sustentada pelas razões apresentadas e como descobrir quando essa sustentação falha?

O objetivo é aprender a ler, construir, descobrir, examinar e reconstruir argumentos. A demonstração deve aparecer como meio de estabelecer resultados, explicar mecanismos, controlar hipóteses e investigar generalizações, e não como um catálogo de técnicas ou uma sequência de cálculos formalmente ornamentada.

O recorte do documento-mãe exige premissas, inferências e validade, inclusive argumentos inválidos com conclusão verdadeira; demonstrações diretas, por contraposição, contradição e análise de casos; e distinção entre refutação por contraexemplo e identificação de falha numa prova. A saída sustenta 1.3 e prepara, mais adiante, a indução.

## 4. Unidade curricular e divisões

| Escala | Decisão |
|---|---|
| Unidade curricular | Um Tópico integrado. |
| Blocos | Nenhum. |
| Texto Teórico | Quatro Partes. |
| Texto Prático | Cinco movimentos matemáticos. |
| Produção | Preferencialmente o Tópico completo; divisão de trabalho apenas quando a densidade exigir. |
| Edição | Preferencialmente apostila integrada, conforme os mestres e o contrato editorial. |

Argumentação, métodos demonstrativos e refutação possuem dependências recíprocas. Separá-los em Blocos ocultaria o encadeamento entre inferência, hipótese, método, contraexemplo e revisão. As Partes realizam mudanças substantivas no raciocínio sem criar apostilas independentes. Não exigir aberturas físicas de página para cada Parte.

O número de Partes e movimentos não decorre de simetria com 1.1 e não é um padrão para os próximos Tópicos.

## 5. Contrato de entrada e continuidade curricular

Não reconstruir integralmente a lógica já estudada. Recuperar cada recurso quando adquirir uma função demonstrativa nova.

| Conhecimento de 1.1 | Função em 1.2 |
|---|---|
| Objeto, expressão, proposição e sentença aberta | Identificar o conteúdo e o domínio de um argumento. |
| Conectivos, tabelas-verdade e equivalências | Investigar formas inferenciais e sua validade. |
| Consequência proposicional | Controlar a passagem das premissas à conclusão. |
| Condicional, recíproca, inversa e contrapositiva | Ler hipóteses e resultados; escolher vias indiretas. |
| Necessidade e suficiência | Demonstrar caracterizações em duas direções. |
| Predicados, quantificadores, variáveis livres e ligadas | Controlar generalidade e escopo de escolhas e suposições. |
| Negação de afirmações simples e alternadas | Formular obrigações de prova e refutação. |
| Testemunhas, contraexemplos, existência e unicidade | Distinguir os compromissos demonstrativos. |
| Instância, domínio e forma lógica | Separar inferência proposicional de consequência sustentada por propriedades matemáticas. |

Admitem-se aritmética elementar, comparação, igualdade, leitura de tabelas e as convenções locais trabalhadas em 1.1. Paridade, múltiplos e pequenas manipulações literais devem receber sustentação proporcional onde utilizados. Estabelecer ou admitir explicitamente as propriedades auxiliares necessárias, tais como a divisão dos inteiros em pares e ímpares, o fechamento das operações empregadas e a distributividade. Não pressupor o tratamento sistemático de aritmética, divisibilidade ou álgebra.

Manter o regime de lógica clássica e domínios não vazios adotado em 1.1. O uso de coleções finitas, listas e objetos arbitrários é legítimo sem pressupor teoria dos conjuntos. Distinguir conhecimento disponível para leitura de conhecimento já suficientemente fluente para produção independente.

## 6. Contrato de saída e evidências

| Capacidade formativa | Evidência de domínio funcional |
|---|---|
| Conceitual | Distinguir verdade, validade, solidez, conjectura, prova e refutação. |
| Operacional | Mobilizar inferências e transformações elementares conservando as condições de aplicação. |
| Lógico-demonstrativa | Construir provas diretas, por contraposição, contradição e casos, e justificar as duas direções de uma caracterização. |
| Representacional | Ler e construir argumentos verbais, simbólicos, tabulares e visuais, conservando o alcance. |
| Estratégica | Escolher uma via pertinente sem que o método esteja sempre indicado. |
| Estrutural | Reconhecer a mesma estrutura demonstrativa em contextos diferentes. |
| Investigativa | Formular, testar, refutar ou demonstrar conjecturas e determinar seus limites. |
| Metacognitiva | Identificar a primeira passagem injustificada, avaliar seu efeito, reparar e verificar novamente. |

O estudante deverá conseguir distinguir demonstração inválida de afirmação falsa, justificar cobertura de casos, estabelecer existência e unicidade separadamente e reconhecer quando os dados não garantem uma conclusão.

A compreensão inicial pode ser observada em argumentos acompanhados; o domínio funcional requer produção independente em situações representativas; o integrado depende de transferência e retomadas posteriores. Não exigir domínio integral de toda a capacidade demonstrativa antes de 1.3 nem adotar porcentagem arbitrária de acertos como condição de progressão.

## 7. Gargalos e regimes matemáticos

| Gargalo | Distinção a construir |
|---|---|
| Verdade e validade | Conclusão verdadeira não torna válido um argumento. |
| Premissa e conclusão | Não utilizar como razão aquilo que se quer estabelecer. |
| Hipótese e fato | Uma suposição temporária não é conclusão incondicional. |
| Arbitrário e particular | Um objeto arbitrário não foi escolhido por conveniência especial. |
| Implicação e equivalência | Inverter uma inferência exige justificar a volta. |
| Descoberta e justificação | Explorar retrospectivamente não autoriza supor a conclusão. |
| Contraposição e contradição | Métodos relacionados, com obrigações distintas. |
| Falha de prova e falsidade | Refutar a prova não basta para refutar a afirmação. |
| Existência, identificação e unicidade | Garantir uma testemunha não implica identificá-la nem garantir que seja única. |
| Casos e exemplos | A prova por casos depende de cobertura, não de quantidade de testes. |
| Solução e otimalidade | Uma construção viável não prova que é a melhor possível. |

Predominam os regimes demonstrativo, estratégico (na escolha do caminho), investigativo e conceitual. No vocabulário das Estruturas Canônicas, a estratégia articula sobretudo os regimes demonstrativo e investigativo; não constitui um sétimo regime canônico. Os regimes simbólico-notacional, operacional e representacional sustentam esses trabalhos. A profundidade deve incidir nas inferências decisivas, nas escolhas e nas restrições, não na dificuldade aritmética incidental.

## 8. Profundidade, exigibilidade e fronteiras positivas

**Núcleo fundamental:** premissas, conclusão, validade, inferências elementares, demonstração direta, contraposição, contradição, análise de casos e refutação. Inclui o controle da hipótese e do domínio que torna cada método legítimo.

**Aprofundamentos estruturantes:** escopo de suposições, generalização legítima, existência e unicidade, caracterizações, reversibilidade, descoberta de provas, suficiência de informações, diagnóstico e reparação de argumentos, comparação de estratégias, invariantes e limite inferior com construção que o atinge. Mobilizar os aprofundamentos efetivamente construídos, com apoio proporcional à dificuldade.

**Horizontes matemáticos:** sistemas axiomáticos formais, dedução natural, assistentes de prova, lógica intuicionista, teoria da prova e limites dos sistemas formais. Não constituem conteúdos obrigatórios nem requisitos de saída. Não desenvolver os teoremas de incompletude de Gödel neste Tópico.

| Destino curricular | Fronteira |
|---|---|
| 1.3 — Teoria dos Conjuntos | Pertinência, inclusão, igualdade, operações e cardinalidade elementar serão objetos sistemáticos posteriores. Preparar o elemento arbitrário e a prova em duas direções. |
| 2.2 — Operações Fundamentais | Justificação sistemática de propriedades e algoritmos aritméticos. |
| 2.4 — Indução Matemática | Não ensinar nem exigir indução formal ou princípio do menor contraexemplo como método. |
| 2.5 e 2.6 | Divisibilidade, primos e congruências em desenvolvimento sistemático posterior. |
| 2.7 e 2.9 | Racionais, irracionais e reais; reservar a prova de irracionalidade de raiz de 2 para quando houver suporte aritmético. |
| Macroestrutura 4 | Manipulações algébricas e resolução sistemática de equações. |
| Macroestrutura 5 | Teoremas geométricos; figuras elementares são admissíveis como representações. |
| Macroestrutura 9 | Combinatória, algoritmos e grafos; usar apenas casos discretos acessíveis. |
| Macroestrutura 11 | Generalidade e hipóteses em limites e cálculo, sem antecipar suas definições. |

Não excluir argumentos gerais sobre inteiros por causa dessas fronteiras: a antecipação localizada é legítima se os recursos forem explicados e suficientes. Não usar uma propriedade futura como premissa oculta. Se um exemplo depender de uma cadeia de resultados ainda indisponíveis, substituí-lo ou adiar seu tratamento.

---

# Parte II — Arquitetura do Texto Teórico

## 9. Percurso geral

| Parte | Pergunta | Saída local |
|---|---|---|
| I — Das afirmações aos argumentos | O que legitima uma passagem das premissas à conclusão? | Critério de validade, inferências elementares e controle de generalidade. |
| II — A construção das demonstrações | Como construir razões suficientes? | Prova direta, análise de casos, descoberta, equivalências, existência e unicidade. |
| III — Demonstrações indiretas | Como a negação pode orientar a prova? | Contraposição, contradição, controle de suposições e comparação de métodos. |
| IV — Refutação, reconstrução e investigação matemática | Como encontrar limites, falhas e resultados mais precisos? | Refutação, reparação, revisão de conjecturas e investigação integradora. |

A Parte I será substancial, mas não repetirá todo 1.1. A Parte II concentra a formação das ações demonstrativas. A Parte III aprofunda o tratamento das suposições e da estratégia. A Parte IV integra prova e descoberta. Não impor proporções de palavras, páginas, exemplos ou demonstrações.

## 10. Parte I — Das afirmações aos argumentos

### 10.1. Abertura e estrutura de um argumento

Uma abertura candidata contrasta três afirmações verdadeiras com uma passagem inválida: todo múltiplo de 4 é par; 12 é par; logo 12 é múltiplo de 4. A estrutura inferencial é a afirmação do consequente; a substituição por 6 revela premissas verdadeiras e conclusão falsa. Explicitar que se examina a forma ou a regra geral de inferência, não se está negando um fato aritmético independente sobre 12.

Construir premissa, hipótese, conclusão, inferência, argumento, validade e solidez (argumento válido com premissas verdadeiras). Um argumento é válido quando não há interpretação admissível em que todas as premissas sejam verdadeiras e a conclusão falsa. Em contexto proposicional, essa noção é expressa pelas valorações.

Distinguir argumento válido de conclusão verdadeira. Confrontar também uma forma válida com premissa falsa: todo inteiro par é múltiplo de 4; 6 é par; logo 6 é múltiplo de 4. O erro nesse caso é a premissa, não o modus ponens.

### 10.2. Inferência proposicional e contraexemplos

Para premissas finitas $A_1,\ldots,A_k$ e conclusão $B$, estabelecer a relação entre consequência e tautologia:

$$
A_1,\ldots,A_k\models B
\quad\Longleftrightarrow\quad
(A_1\land\cdots\land A_k)\to B
\text{ é uma tautologia proposicional}.
$$

A escrita com várias premissas é uma extensão conveniente da relação estudada em 1.1. Justificar pela ausência de valoração falsificadora. Distinguir a validade da inferência da verdade das premissas no domínio matemático. Se as premissas forem incompatíveis, a inferência é vacuamente válida; isso não torna a conclusão uma tautologia isolada.

| Inferência selecionada | Estrutura |
|---|---|
| Modus ponens | $p,\ p\to q\ \therefore q$ |
| Modus tollens | $p\to q,\ \neg q\ \therefore\neg p$ |
| Encadeamento de condicionais | $p\to q,\ q\to r\ \therefore p\to r$ |
| Silogismo disjuntivo | $p\lor q,\ \neg p\ \therefore q$ |
| Eliminação da conjunção | $p\land q\ \therefore p$ (ou $q$) |
| Introdução da conjunção | $p,\ q\ \therefore p\land q$ |
| Introdução da disjunção | $p\ \therefore p\lor q$ |

Justificar as estruturas por razões semânticas e usar tabelas quando necessárias. Introduzir a notação de conclusão sem exigir memorização da nomenclatura latina. Examinar afirmação do consequente e negação do antecedente; ambas admitem a valoração $p=F,q=V$ como contraexemplo à respectiva inferência. Não confundir valoração falsificadora com contraexemplo a uma proposição matemática em um domínio específico.

Não construir um catálogo completo de dedução formal.

### 10.3. Quantificadores e generalização

A partir de $\forall x\,P(x)$, obter $P(a)$ para qualquer objeto admissível $a$. De uma testemunha que satisfaz $P$, concluir $\exists x\,P(x)$. De uma existencial não concluir $P(a)$ para um objeto previamente selecionado: pode-se raciocinar sobre uma testemunha cuja existência foi estabelecida, sem atribuir-lhe propriedades não garantidas.

Para estabelecer uma universal, raciocinar sobre um objeto arbitrário do domínio, sem utilizar hipóteses particulares não autorizadas. Explicitar as dependências da escolha, as hipóteses ainda ativas e a diferença entre objeto arbitrário e exemplo. Não desenvolver um cálculo formal de regras de quantificadores.

### 10.4. Estatuto dos resultados

Construir as funções de definição, axioma ou postulado, teorema, lema, corolário e conjectura. Uma demonstração utiliza hipóteses, definições, regras válidas e resultados disponíveis. Um resultado admitido deve ser identificado, com seu domínio e alcance de uso. Uma definição não constitui prova de que exista um objeto que a satisfaça.

Distinguir observação, experimentação, verificação, conjectura, argumentação, demonstração e refutação. A descoberta pode recorrer a verificações, mas sua força justificativa deve ser explicitada. Como contraste opcional, a expressão $n^2+n+41$ é prima para $n=0,\ldots,39$, mas em $n=40$ vale $41^2$; usar somente se a primalidade dos casos iniciais for verificada e a noção de primo for suficientemente explicada. É possível escolher outro contraste mais econômico.

## 11. Parte II — A construção das demonstrações

### 11.1. Anatomia da prova e demonstração direta

Ler domínio, hipótese, conclusão, definições relevantes e resultados disponíveis. Distinguir o que é admitido, o que é produzido e o que ainda falta estabelecer.

Para demonstrar $\forall x(P(x)\to Q(x))$, tomar um objeto arbitrário admissível, assumir $P(x)$ e estabelecer $Q(x)$ com recursos legítimos. Explicar a passagem da prova sob a hipótese à condicional e, quando pertinente, à universal.

Exemplo candidato: se $a=2k+1$ e $b=2m+1$, com $k,m$ inteiros, então $a+b=2(k+m+1)$ é par. Justificar o papel das definições, das propriedades aritméticas e da escolha independente de $k$ e $m$. Não limitar a explicação à sequência de igualdades.

### 11.2. Descoberta e justificação

Investigar do dado para o resultado e do resultado para condições suficientes. O caminho de descoberta pode alternar entre essas direções; o texto demonstrativo deve reconstruir inferências válidas a partir do que está autorizado. Diferenciar procurar uma condição suficiente para a conclusão de obter apenas uma condição necessária.

Comparar provas que chegam ao mesmo resultado por vias diferentes. Considerar validade, custo dos requisitos, clareza do mecanismo e transferibilidade. A mais curta nem sempre é a mais esclarecedora. Não impor um formato rígido de prova nem exigir que toda passagem seja formalizada em regras nomeadas.

### 11.3. Análise de casos

Uma prova por casos exige uma cobertura justificada do domínio e a demonstração da conclusão sob cada caso. Os casos podem sobrepor-se; sua disjunção precisa esgotar as situações admissíveis. Diferenciar verificação de exemplos, enumeração exaustiva de um domínio finito e análise geral de classes de situações.

Exemplo candidato: $n(n+1)$ é par para qualquer inteiro $n$: se $n$ é par, o primeiro fator é par; se $n$ é ímpar, $n+1$ é par. Explicitar por que todo inteiro pertence a um dos casos e por que um fator par garante produto par.

Tratar casos de fronteira, reduções por simetria e a expressão “sem perda de generalidade” somente quando houver justificativa da redução. Não omitir casos por parecerem semelhantes.

### 11.4. Equivalências e caracterizações

Estabelecer as duas direções de uma equivalência em seu domínio. Não inferir a recíproca de uma condicional demonstrada.

Exemplo candidato: um inteiro é ímpar se e somente se é soma de dois inteiros consecutivos. A soma $k+(k+1)=2k+1$ é ímpar; para um inteiro ímpar $2k+1$, os inteiros consecutivos $k$ e $k+1$ fornecem a representação. Distinguir necessidade, suficiência e existência da construção. Preparar a estrutura que será reutilizada nas inclusões recíprocas de 1.3, sem introduzi-las sistematicamente.

### 11.5. Existência, unicidade e construção

Para $\exists x\,P(x)$, estabelecer a existência de uma testemunha admissível. Quando a estratégia produz um objeto, verificar que ele cumpre as condições. Para $\exists!x\,P(x)$, estabelecer existência e que quaisquer duas testemunhas coincidem, ou demonstrar equivalentemente que não podem existir duas distintas. Não confundir “no máximo uma” com “exatamente uma”.

Distinguir existência, identificação efetiva de uma testemunha e procedimento de construção. Como exemplo acessível, três cartões com paridades desconhecidas garantem que ao menos dois têm a mesma paridade: se os dois primeiros têm paridades diferentes, o terceiro coincide com um deles; se têm a mesma, já há uma dupla. Sem conhecer as paridades, não se identifica necessariamente uma dupla específica. Esse exemplo ilustra a diferença entre garantir e identificar; não pretende caracterizar tecnicamente toda prova não construtiva. O aprofundamento filosófico da construtividade fica como horizonte.

## 12. Parte III — Demonstrações indiretas

### 12.1. Contraposição

Transformar em estratégia demonstrativa a equivalência já construída:

$$
(P\to Q)\equiv(\neg Q\to\neg P).
$$

Para estabelecer uma condicional geral, provar a contrapositiva no mesmo domínio e recuperar a original. Identificar precisamente a negação da conclusão e da hipótese; não confundir contrapositiva, inversa e recíproca.

Exemplo candidato: se $n^2$ é par, então $n$ é par. Admitindo $n=2k+1$, segue $n^2=2(2k^2+2k)+1$, ímpar. A contrapositiva fornece uma representação manejável; a expansão deve ser sustentada pela distributividade, não por produtos notáveis previamente dominados.

### 12.2. Contradição

No regime clássico, para demonstrar uma afirmação $A$, admitir temporariamente $\neg A$ juntamente com as hipóteses disponíveis e deduzir uma contradição, como $R\land\neg R$. Isso exclui a negação sob aquelas hipóteses e estabelece $A$.

Para provar $P\to Q$, pode-se assumir $P\land\neg Q$ e deduzir uma contradição. A negação de uma universal deve ser formulada com seu quantificador e testemunha pertinentes. A contradição precisa decorrer das hipóteses e inferências legítimas, não de uma mudança arbitrária de domínio ou de uma premissa sabidamente falsa acrescentada sem justificativa.

Uma prova de impossibilidade pode surgir do conflito entre uma propriedade invariável e um objetivo. Selecionar exemplos em que o mecanismo contraditório fique claro sem depender de teoremas futuros.

### 12.3. Controle de suposições e comparação de métodos

| Método | Ponto de partida | Obrigação local |
|---|---|---|
| Direto | $P$ | Estabelecer $Q$. |
| Contraposição | $\neg Q$ | Estabelecer $\neg P$. |
| Contradição de uma condicional | $P\land\neg Q$ | Deduzir incompatibilidade. |
| Casos | Condições que cobrem o domínio | Estabelecer a conclusão em cada caso. |

Os métodos podem ser combinados; não exigir classificação mutuamente exclusiva. Explicitar quando uma suposição é introduzida e quando deixa de governar o argumento. Uma consequência dependente da hipótese temporária não pode ser usada posteriormente como verdade incondicional.

Escolher métodos por razões heurísticas: representação útil oferecida pela hipótese, negação mais manejável, restrições incompatíveis, decomposição em casos. Não transformar essas razões em regras universais. A exposição deverá comparar caminhos, inclusive tentativas que chegam a um impasse, sem tratar a dificuldade de encontrar uma prova como evidência de falsidade.

## 13. Parte IV — Refutação, reconstrução e investigação matemática

### 13.1. Refutar afirmações

Refutar $A$ é estabelecer $\neg A$. Para refutar $\forall x(P(x)\to Q(x))$, construir uma testemunha admissível de $\exists x(P(x)\land\neg Q(x))$. Conferir domínio, satisfação da hipótese e violação da conclusão.

Para refutar uma existencial, excluir todas as testemunhas admissíveis; um único objeto que não satisfaz a propriedade é insuficiente. A refutação de uma caracterização pode atacar qualquer uma de suas direções.

### 13.2. Auditar e reparar demonstrações

Distinguir:

- uma demonstração suficiente;
- uma tentativa inconclusiva ou inválida;
- uma afirmação demonstradamente falsa;
- uma afirmação verdadeira acompanhada de prova inválida;
- uma afirmação cujo valor ainda não foi determinado.

Uma prova do tipo “8 é múltiplo de 4 e par; portanto todo múltiplo de 4 é par” falha por generalização indevida, embora o resultado seja verdadeiro. Reparar a prova usando a definição de múltiplo e um inteiro arbitrário.

Investigar erros produtivos: generalização indevida, circularidade, inversão, perda de hipóteses, casos omitidos, testemunhas incompatíveis e insuficiência de dados. Como candidato, a falsa demonstração de $2=1$ pode ser examinada pelo cancelamento de $a-b$ sob $a=b=1$: o fator é zero. Sustentar localmente as condições do cancelamento, sem desenvolver a teoria algébrica inteira.

Localizar a primeira passagem injustificada e explicar seu efeito. Uma reparação pode modificar o argumento mantendo a afirmação; uma reformulação da conjectura altera a afirmação e deve ser explicitamente identificada e demonstrada. Não apresentar uma conjectura simplesmente enfraquecida como se fosse a proposição original.

### 13.3. Descoberta, refutação e reformulação

A investigação pode partir de observação, formulação de conjectura, procura de objeções, identificação da estrutura decisiva e prova ou reformulação. Esses movimentos não são uma sequência obrigatoriamente linear.

A experimentação é legítima e pode orientar a descoberta, mas não substitui a demonstração geral. O contraexemplo pode indicar uma hipótese ausente ou delimitar o domínio correto. Considerar, seletivamente, contribuições metodológicas de Pólya e Lakatos sem converter o Tópico em história ou filosofia sistemática da matemática.

## 14. Investigação integradora — O jogo das duas fichas

### 14.1. Situação e convenções

Uma fileira contém $N$ fichas, $N$ inteiro positivo. Cada ficha apresenta uma de duas faces, clara ou escura. Um movimento consiste em escolher exatamente duas fichas distintas, em quaisquer posições, e virar ambas. É permitida uma sequência finita de movimentos, inclusive a sequência vazia. O objetivo inicial é deixar todas as fichas claras.

O número inicial de fichas escuras é $m$, com $0\le m\le N$. Investigar o efeito dos movimentos antes de anunciar a caracterização. O caso $N=1$ é admissível, embora não haja movimento possível.

### 14.2. Caracterização da possibilidade

Resultado contratado:

$$
\text{É possível clarear todas as fichas}
\quad\Longleftrightarrow\quad
m\text{ é par}.
$$

Necessidade: examinar os três tipos de par escolhido — duas escuras, uma de cada face, duas claras. O número de escuras muda respectivamente em $-2,0,+2$. A paridade permanece invariável. Para uma sequência finita, justificar a conservação pela soma de alterações pares, sem pressupor indução formal. Como o objetivo tem zero fichas escuras, um número inicial ímpar não pode alcançá-lo.

Suficiência: se $m$ é par, ordenar ou agrupar as fichas inicialmente escuras em pares disjuntos e virar cada par uma vez. Os movimentos são admissíveis, não alteram as demais fichas e atingem o objetivo. Para $m=0$, não é necessário movimento. Não confundir a obstrução necessária com a suficiência; ambas precisam de prova.

### 14.3. Otimalidade

Para $m$ par, o menor número de movimentos é

$$
\boxed{m/2}.
$$

A construção anterior atinge esse número. Para demonstrar que é mínimo, mostrar que um movimento pode reduzir em, no máximo, dois o número de escuras. Se uma solução tem $t$ movimentos, a redução total $m$ não ultrapassa $2t$; logo $t\ge m/2$. A construção e o limite inferior são obrigações distintas. Para $m$ ímpar, não há sequência que atinja o objetivo, portanto não atribuir a fórmula de mínimo a uma situação impossível.

### 14.4. Generalização a um objetivo arbitrário

Para duas configurações inicial e final sobre as mesmas $N$ posições, seja $d$ o número de posições em que as faces discordam. Substituir “ficha escura” por “posição que discorda do alvo”. Virar duas fichas troca, nas duas posições escolhidas, concordância por discordância e vice-versa. O número de discordâncias muda por $-2,0,+2$.

Estabelecer:

- a transformação é possível precisamente quando $d$ é par;
- se possível, o mínimo é $d/2$;
- se $d=0$, o mínimo é zero;
- se $d$ é ímpar, a impossibilidade decorre do invariante.

A suficiência deve construir pares de posições discordantes, e a otimalidade exige o mesmo limite inferior aplicado às discordâncias. Explicar por que a mudança de objetivo preserva a estrutura matemática.

### 14.5. Papel no percurso

O jogo integra análise de casos, definição local de invariante, impossibilidade, demonstração direta, argumentos indiretos, necessidade, suficiência, construção, existência, otimalidade e generalização. Não é obrigatório forçar todos os métodos a aparecer numa mesma prova. A atividade deverá mostrar por que cada recurso é útil, e não simplesmente ilustrar técnicas previamente listadas.

As representações poderão usar fichas, tabelas das mudanças e sequências de configurações. A investigação deve preservar momentos de previsão e conjectura antes da exposição dos resultados. Não usar simulação como prova geral. O caso de movimentos restritos a vizinhas fica como possibilidade de transferência prática, não como desenvolvimento teórico obrigatório.

---

# Parte III — Arquitetura do Texto Prático

## 15. Contrato de entrada prático e refinamento

A arquitetura abaixo orienta a produção, mas não atesta que o futuro mestre teórico de 1.2 já disponibilizou todos os recursos. Antes de redigir a prática definitiva, conferir a versão aprovada do mestre e sincronizar este arquivo com seus conteúdos efetivos, seus exemplos e o grau de exigibilidade das justificações.

Recuperar seletivamente 1.1 quando for necessário para controlar a validade, a direção de uma condicional, a negação, a escolha de testemunha ou a generalidade. Não repetir o curso de lógica proposicional. A teoria não deve antecipar todas as estratégias dos exercícios.

## 16. Cinco movimentos matemáticos

### Movimento I — Ler e examinar argumentos

Identificar premissas, hipóteses, conclusão e inferências; traduzir prosa e símbolos; verificar formas válidas; construir valorações falsificadoras; separar verdade e validade, inclusive conclusão verdadeira com argumento inválido. Investigar premissas incompatíveis, domínio de validade e hipóteses que não foram fornecidas.

Recuperar funcionalmente as questões 22 e 27 de 1.1: consequência proposicional e informações indispensáveis. A ação nova é examinar cadeias argumentativas e suas razões, não repetir apenas a classificação de fórmulas.

### Movimento II — Construir demonstrações

Estabilizar a produção de provas elementares. Iniciar, quando pertinente, com argumentos parcialmente construídos e progredir para demonstrações independentes. Utilizar objeto arbitrário, definições, provas diretas, cobertura de casos, caracterizações em duas direções, existência e unicidade.

Uma sequência candidata de retirada de apoio: completar uma consequência de $n=2k+1$; demonstrar diretamente que a diferença de dois ímpares é par; investigar sem método indicado se o produto de três inteiros consecutivos pode ser ímpar. Os enunciados definitivos e sua posição dependerão da teoria efetiva e da dificuldade auxiliar.

### Movimento III — Escolher e transformar estratégias

Mobilizar contraposição, contradição e análise de casos; interpretar e negar o objetivo; identificar o que cada hipótese permite; reconstruir tentativas que chegam a um impasse; comparar provas válidas e justificar a escolha do caminho.

Alternar situações em que o método é indicado para estabilizar sua execução e situações em que a escolha é parte da tarefa. Propor afirmações que admitam mais de uma via, sem exigir soluções alternativas artificialmente. Distinguir a competência de provar um resultado da competência de aplicar um método específico.

### Movimento IV — Refutar, diagnosticar e reconstruir

Três famílias centrais: demonstrar ou refutar sem valor de verdade anunciado; auditar uma tentativa identificando a primeira falha; reparar o argumento ou reformular explicitamente uma conjectura e demonstrar o novo resultado.

Exemplo candidato: investigar se $a+b$ par implica que $a$ e $b$ sejam ambos pares. Construir um contraexemplo com dois ímpares e estabelecer a caracterização correta: a soma de dois inteiros é par precisamente quando eles têm a mesma paridade. A correção precisa demonstrar as duas direções.

Incluir tarefas sobre uma prova inválida de afirmação verdadeira, generalização indevida, hipótese omitida, casos sem cobertura, inversões e testemunhas incompatíveis. Não revelar pelo título se uma conjectura é falsa quando essa decisão faz parte da atividade.

### Movimento V — Investigar, demonstrar e caracterizar

Integrar os conhecimentos em problemas de configurações discretas, relações aritméticas, restrições, estratégias, construção, impossibilidade e caracterização, sem anunciar a técnica decisiva.

Transferência candidata: permitir apenas virar fichas vizinhas em uma fileira. O invariante de paridade permanece, mas a construção da teoria não é diretamente utilizável. Investigar se a condição é ainda suficiente. Para a auditoria do autor, a suficiência pode ser demonstrada varrendo da esquerda para a direita: ao encontrar uma discordância, virar a ficha e sua vizinha à direita; a posição tratada fica correta e não será alterada depois; ao final, a paridade par exclui uma última discordância. Explicar essa garantia sem pressupor indução formal. Não fornecer esse método no enunciado quando a escolha da estratégia for a ação avaliada. Não pressupor a mesma fórmula de mínimo do jogo irrestrito.

Incluir pelo menos uma oportunidade de transferência em estrutura substancialmente diferente do jogo, para que a autonomia não se reduza à identificação de invariantes de paridade. Os exemplos aqui são propostas de autoria, não questões aprovadas nem quotas.

## 17. Progressão, cobertura e autonomia

A prática combinará aquisição local, variação deliberada para fluência e integração cumulativa. A distribuição preferencial é híbrida: estabilizar inferências e ações demonstrativas antes de solicitar sua seleção conjunta. Os movimentos II, III e IV tendem a concentrar maior trabalho, sem proporções obrigatórias.

A retirada de apoio deve conservar as hipóteses indispensáveis: primeiro pode fornecer uma representação ou um passo decisivo; depois, apenas o método; finalmente, deixar o método e a representação sob responsabilidade do estudante. Não remover informações essenciais.

| Conhecimento teórico | Evidência prática a procurar |
|---|---|
| Validade, premissas e consequência | Reconstruir e julgar argumento novo; dar contraexemplo à inferência. |
| Generalidade e escopo | Distinguir objeto arbitrário de caso escolhido; localizar hipótese indevida. |
| Prova direta | Produzir uma prova completa em situação não idêntica ao exemplo. |
| Casos | Justificar cobertura e todos os ramos relevantes. |
| Equivalências | Estabelecer necessidade e suficiência separadamente. |
| Existência e unicidade | Construir ou garantir uma testemunha e excluir multiplicidade quando exigido. |
| Contraposição e contradição | Formular a negação pertinente, construir a via e controlar suposições. |
| Refutação | Exibir contraexemplo admissível ou excluir todas as testemunhas. |
| Diagnóstico | Localizar falha, justificar o veredicto e reparar quando possível. |
| Investigação e otimização | Formular conjectura, provar limites e construir realização; transferir a estratégia. |

A quantidade de atividades será determinada pela cobertura, variedade funcional, fluência e custo de trabalho. Não replicar as 50 questões de 1.1 como quota. Uma demonstração extensa pode exigir muito mais esforço que várias questões breves. Distinguir dificuldade demonstrativa pretendida de dificuldade aritmética, notacional ou editorial acidental.

## 18. Contrato negativo

A prática não poderá exigir como conhecimento previamente dominado operações e propriedades formais de conjuntos, indução ou princípio do menor contraexemplo, fatoração em primos e divisibilidade avançada, congruências, teoria sistemática de racionais e irracionais, manipulações algébricas avançadas, teoremas geométricos, princípios combinatórios gerais, grafos ou sistemas formais de dedução.

Um procedimento novo pode ser objeto de descoberta se os dados, as condições e o repertório anterior permitirem reconstruí-lo. A estratégia avançada espontaneamente empregada pelo estudante pode ser aceita se válida e compatível com o comando, mas não deve ser o único caminho da resolução-modelo. A irracionalidade de $\sqrt 2$ não será demonstração central obrigatória deste Tópico.

## 19. Gabarito comentado e auditoria prática

Resolver integralmente todas as atividades e subitens. O gabarito deve identificar as hipóteses, a ideia decisiva, o argumento suficiente e a conclusão. Explicar passos não evidentes, alternativas úteis e erros produtivos quando pertinentes; não impor uma estrutura padronizada a cada resolução.

Para questões de validade, conferir as interpretações pertinentes; para refutação universal, verificar hipótese e falha da conclusão; para inexistência, excluir todos os candidatos; para prova por casos, justificar cobertura; para unicidade, provar existência e exclusão de duas testemunhas distintas; para ótimo, provar limite e realização. Para perguntas abertas, definir critérios de suficiência e aceitar estratégias válidas, desde que atendam à competência especificamente solicitada.

Se houver lacuna, distinguir uma solução-modelo que escolheu método futuro, uma atividade fora do contrato, uma omissão real da teoria, apoio retirado prematuramente e requisito anterior insuficientemente dominado. Corrigir a camada responsável. Não introduzir teoria indispensável pela primeira vez no gabarito como solução silenciosa para uma lacuna.

---

# Parte IV — Investigação bibliográfica e representacional

## 20. Programa de investigação

As fontes abaixo foram selecionadas na discussão arquitetônica como referências prioritárias ou complementares. Sua enumeração não certifica consulta integral nem contribuição efetivamente incorporada. A autoria deverá conferir as edições e seções no exemplar real, sem confundir apontador Git LFS, catálogo ou sumário com acesso ao conteúdo.

| Fonte | Recorte a investigar | Função |
|---|---|---|
| Richard Hammack, Book of Proof, 3ª ed. | §2.11 e capítulos 4, 5, 6, 7 e 9, conferir no exemplar | Inferências, provas diretas, contraposição, contradição, outras provas e refutação. |
| Kenneth H. Rosen, Discrete Mathematics and Its Applications, 8ª ed. | §§1.6–1.8 | Regras de inferência, métodos e estratégias de demonstração. |
| George Pólya, How to Solve It | Estratégias de descoberta, trabalho retrospectivo e exame da solução | Articular investigação e prova. |
| George Pólya, Mathematics and Plausible Reasoning | Raciocínio plausível e generalização | Distinguir conjectura e justificação. |
| Imre Lakatos, Proofs and Refutations | Objeções, contraexemplos e revisão de conjecturas | Orientar a investigação, não ensinar a filosofia integral. |
| Paul Zeitz, The Art and Craft of Problem Solving | Estratégias, paridade, invariantes e problemas | Apoiar a seleção de problemas demonstrativos e a autonomia. |
| Roger B. Nelsen, Proofs Without Words | Representações de argumentos | Examinar condições de generalidade das provas visuais. |
| Fomin, Genkin e Itenberg, Mathematical Circles: Russian Experience | Problemas elementares de estrutura e estratégia | Investigações e transferência. |

Investigar também materiais pertinentes da OBMEP e outras coleções presentes no corpus. A seleção deverá responder a necessidades matemáticas concretas. Não reproduzir a sequência de uma obra, importar seus pré-requisitos indevidamente ou impor quotas de referências.

Distinguir localização, consulta ao sumário, exame efetivo de passagens, verificação e contribuição incorporada. Identificar problemas autênticos, adaptados e originais; resolver novamente toda adaptação e registrar mudanças significativas. Não inventar origem, página, edição, consulta ou verificação. O jogo das fichas é uma proposta didática da arquitetura; sua atribuição bibliográfica específica não foi estabelecida nesta formalização.

## 21. Representações e multimodalidade

| Registro | Função |
|---|---|
| Tabelas de valorações | Mostrar validade e valoração falsificadora. |
| Diagramas de dependência e árvores de argumentos | Identificar premissas, passos, conclusão e hipóteses ativas. |
| Diagramas de casos | Mostrar a cobertura e os caminhos de uma prova. |
| Arranjos de pontos | Explorar propriedades de paridade e decomposição. |
| Configurações de fichas | Investigar movimentos, invariantes, impossibilidade e construções. |
| Comparação de provas | Evidenciar caminhos e condições de aplicação diferentes. |

Uma representação particular pode sugerir uma prova, mas não estabelece a generalidade por si só. Por exemplo, um arranjo de 5 e 3 pontos em pares ilustra uma soma par; a prova para quaisquer inteiros positivos ímpares requer mostrar que cada parcela é formada por pares e uma unidade restante. A extensão a inteiros negativos exige argumento adequado, não a simples leitura do desenho.

Preservar a cadeia função matemática → representação → fidelidade → implementação. Diferenciar representação já construída pelo autor, especificada para materialização editorial e reservada ao estudante. Especificar no mestre os dados, relações, domínios, rótulos e propriedades indispensáveis de uma figura. Uma simulação digital pode apoiar conjecturas, mas sua alternativa estática deve permitir o trabalho central no PDF.

Não criar uma seção ou arquivo obrigatório “Visual para HTML”. Markdown e LaTeX guardam a autoridade semântica; recursos gráficos específicos podem ser materializados depois, com arquivos auxiliares apenas quando necessários. Não impor a utilização de todos os registros nem introduzir pistas por meio do desenho, de sua legenda ou da descrição acessível.

---

# Parte V — Produção, auditoria e transferência entre projetos

## 22. Obrigações de autoria e sequência

1. Conferir as autoridades, o escopo de 1.2 e os mestres definitivos de 1.1.
2. Investigar as fontes pertinentes e estabelecer os conhecimentos auxiliares legítimos.
3. Produzir um único Texto Mestre Teórico integrado, guiado por um Prompt-Mestre do Tópico.
4. Auditar e submeter o mestre à aprovação; registrar sua revisão exata.
5. Sincronizar este documento com o mestre efetivamente aprovado, incluindo âncoras de conteúdo, diferenças e eventuais dependências.
6. Transferir a arquitetura atualizada e o mestre teórico ao projeto prático; refinar o plano de atividades e elaborar um único Prompt-Mestre prático.
7. Produzir e resolver integralmente a prática, auditar a integração e submeter o mestre prático à aprovação.
8. Materializar a apostila, aplicar o contrato editorial, emitir e validar, mediante autorização própria.

Esses passos organizam dependências, não exigem documentos intermediários adicionais. Se a densidade justificar produção por Partes, recompor a unidade antes da entrega. Não elaborar prompts independentes para cada Parte como regra.

A teoria deve distinguir conhecimento a acompanhar, a reconstruir e a produzir autonomamente. A prática deverá desenvolver essa independência sem que a exposição resolva antecipadamente todas as investigações. Os dois projetos compartilham a arquitetura, mas possuem responsabilidades autorais próprias.

## 23. Auditoria arquitetônica e controles matemáticos

| Eixo | Critério de suficiência |
|---|---|
| Currículo | Cobertura do escopo de 1.2 e preparação de 1.3, sem antecipações sistemáticas indevidas. |
| Dependências | Recursos de 1.1 efetivamente disponíveis; propriedades auxiliares explicitadas antes do uso. |
| Validade | Inferências, domínios, hipóteses e conclusões conferidos; distinção de validade proposicional e matemática. |
| Demonstrações | Cada resultado contratado possui justificativa suficiente; casos cobertos, suposições controladas, generalizações legítimas. |
| Refutação | Contraexemplo admissível ou argumento suficiente de impossibilidade; veredicto sobre a prova separado do veredicto sobre a afirmação. |
| Investigação integradora | Necessidade e suficiência, mínimo e generalização comprovados; situações ímpares, zero movimentos e $N=1$ examinadas. |
| Didática | Continuidade, prosa professoral, profundidade assimétrica, descoberta distinta de justificação e economia de exemplos. |
| Prática | Soluções integrais, cobertura funcional, liberdade estratégica e transferência efetiva. |
| Representações | Correspondência com as relações matemáticas, generalidade justificada e ausência de pistas indevidas. |
| Bibliografia e notação | Acesso real, proveniência, adaptações e consistência de fórmulas, delimitadores e escopos. |

Testes finitos e tabelas podem auxiliar a auditoria, mas não substituem argumentos gerais. Uma auditoria de arquitetura não certifica a correção de textos que ainda não foram escritos. A aprovação dos mestres e a validação da edição são atos distintos.

## 24. Estado de produção e destino

| Objeto | Estado nesta revisão |
|---|---|
| Arquitetura de 1.2 | Consolidada para orientar a produção. |
| Texto Teórico de 1.2 | A produzir, auditar e aprovar. |
| Sincronização com o mestre teórico | A realizar após o aceite do mestre. |
| Texto Prático e Gabarito Comentado | A produzir após refinamento à luz do mestre aprovado. |
| Edição integrada | Posterior aos mestres autorizados. |

Pasta de fontes: macroestruturas/v5.0/macroestrutura_01/topico_1-2/fontes/.

Nomes previstos para as entregas (não representam arquivos existentes):

- Texto_Teorico_Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.md
- Texto_Pratico_Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.md

Preservar o histórico e os materiais de 1.1. Não modificar as sete autoridades, a infraestrutura ou os materiais históricos nesta intervenção.

## 25. Convenção permanente de transferência

Este documento segue a convenção instituída em 1.1: uma arquitetura matemática integrada em Markdown por Tópico, armazenada junto aos mestres e compartilhada entre os projetos. Não produzir arquiteturas paralelas incompatíveis.

Após a aprovação do Texto Teórico de 1.2, acrescentar a referência à revisão exata, o mapa das passagens correspondentes aos conteúdos contratados e os refinamentos exigidos pela teoria efetiva. Distinguir decisões aprovadas, escolhas autorais já realizadas e sugestões de prática. Preservar a revisão anterior por Git.

Se a prática revelar uma lacuna real, identificar a passagem, o impacto e a menor intervenção suficiente; encaminhar a questão à autoria responsável. Não alterar silenciosamente o contrato ou o mestre aprovado. Toda alteração substantiva exige decisão autorizada e conferência das dependências. A aprovação final pertence ao responsável do Plano.

---

**Princípio de unidade:** 1.1 constrói a linguagem das afirmações; 1.2 constrói a responsabilidade pelas razões que as sustentam. A teoria torna os instrumentos demonstrativos disponíveis; a prática desenvolve a capacidade de escolhê-los, aplicá-los, contestá-los e integrá-los autonomamente. A saída prepara a investigação de propriedades dos conjuntos em 1.3.
