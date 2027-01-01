# Arquitetura Matemática — Tópico 1.3: Teoria dos Conjuntos

**Projeto:** Plano de Estudo Matemático V5.0 — Programa de Formação Matemática Fundamental  
**Macroestrutura 1:** Linguagem, Lógica e Raciocínio Matemático  
**Natureza:** arquitetura matemática integrada e documento de transferência entre os projetos de autoria teórica e prática  
**Estatuto:** arquitetura consolidada e autorizada como base de produção, em 1 de janeiro de 2027  
**Revisão do documento:** 2 — sincronização arquitetônica com o mestre teórico definitivo, em 1 de janeiro de 2027  
**Sincronização com o Texto Mestre Teórico de 1.3:** concluída; base de transferência para a autoria prática (ver §26).

---

## 1. Finalidade e autoridade

Este documento formaliza a arquitetura discutida para o terceiro e último Tópico da Macroestrutura 1. Preserva o núcleo matemático comum, as quatro Partes teóricas, os cinco movimentos práticos, os contratos curriculares, a investigação dos três filtros e as condições de auditoria e transferência. Constitui a referência local compartilhada pelos dois projetos.

Não constitui um Texto Mestre, um Prompt-Mestre, um plano de aulas, uma seleção definitiva de exercícios ou uma nova norma geral. As decisões de identidade, fronteiras, percurso e resultados contratados regem a autoria. Exemplos candidatos, famílias de atividades, representações específicas e fontes complementares são possibilidades de implementação, a refinar por sua função e pelo repertório efetivamente disponível.

O Plano rege o currículo; as Estruturas Canônicas regem a arquitetura; as Diretrizes Teóricas e Práticas regem as respectivas autorias; os mestres aprovados regem o significado matemático da edição; os documentos editoriais regem sua materialização. Respeitar a precedência por competência. A autorização da arquitetura não aprova antecipadamente mestres, exercícios, derivados ou ferramentas.

## 2. Autoridades e materiais de continuidade

Repositório de produção: [plano_estudo_matematico](https://github.com/AlanzitoGameplays/plano_estudo_matematico). Repositório bibliográfico: [plano_estudo_matematico_corpus](https://github.com/AlanzitoGameplays/plano_estudo_matematico_corpus).

Revisão de partida da formalização: branch main, commit cbcf7ccd3db4d8414af42ea494f8c9e8d980f81c. A revisão 1 foi publicada no commit d3c86eae2b534952a6b9c876983a6d72de7f0f0f (blob 0fb5518d29d46bc2ff23910594dabb375d30299a). A revisão 2 parte do commit 79572e4a1a255e102354798a51cd0bd4cbdcb911, que aprovou o mestre teórico de 1.3. Caminhos relativos à raiz do repositório de produção:

| Autoridade | Caminho | Competência |
|---|---|---|
| Documento-mãe V5.0 | referencias/v5.0/fontes/Plano_de_Estudo_Matematico_V5.0.md | Identidade, currículo, dependências e governança. |
| Estruturas Canônicas V2.0 | regras/v5.0/Estruturas_Canonicas_Plano_Matematico_V2.0.md | Núcleo, contratos, arquiteturas e auditoria. |
| Diretrizes Teóricas V4.0 | regras/v5.0/Diretrizes_Construcao_Texto_Teorico_Matematico_V4.0.md | Conceitos, demonstrações, investigação e prosa. |
| Diretrizes Práticas V4.0 | regras/v5.0/Diretrizes_Construcao_Texto_Pratico_Matematico_V4.0.md | Atividades, progressão, autonomia e resoluções. |
| Sistema editorial V5.0 | regras/v5.0/01_Diretrizes_Editoriais_V5.0.md; 02_Sistema_Tecnico_e_Componentes_V5.0.md; 03_Producao_e_Validacao_V5.0.md, na mesma pasta | Fidelidade, implementação e validação. |
| Roteamento | AGENTS.md | Escopo, precedência, operação e encerramento. |

Os seis documentos matemáticos abaixo estão na pasta macroestruturas/v5.0/macroestrutura_01/, distribuídos entre topico_1-1/fontes/ e topico_1-2/fontes/. Os identificadores são blobs Git, não números de versão semântica.

| Objeto | Arquivo | Blob Git |
|---|---|---|
| Arquitetura de 1.1 | Arquitetura_Matematica_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md | 061b6236f5f22cb3e7be50f3badb1a32e742abc7 |
| Teoria de 1.1 | Texto_Teorico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md | 07bbe8abbab43c3ae29d27ae1b2b4be7444ae1a8 |
| Prática de 1.1 | Texto_Pratico_Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.md | 739b14aecd229db8579a3823643a9aa4ba3072b9 |
| Arquitetura sincronizada de 1.2, revisão 2 | Arquitetura_Matematica_Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.md | c6e0975958fad8d407c04fa16623865362f8571e |
| Teoria de 1.2 | Texto_Teorico_Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.md | f56c4f35feba7efd463014356dd6f84207400bbd |
| Prática de 1.2 | Texto_Pratico_Topico_1.2_Argumentacao_Demonstracao_e_Refutacao_V5.0.md | 071879a14d3dd3affc124eea24a49fc937afee93 |

Os mestres de 1.1 e 1.2 são definitivos. As práticas possuem respectivamente 50 e 43 atividades. A edição de 1.2 possui registro de produção e validação com estatuto definitivo e congelado em 01/01/2027 (blob 300af7a9d1df1a4daa76dd3d25eb6758edaf6758). Esses precedentes sustentam a continuidade, mas não estabelecem quotas, formatos gráficos obrigatórios ou aprovação automática de recursos.

O documento-mãe exige pertinência, inclusão, igualdade, conjunto vazio, operações, representações, conjunto das partes e cardinalidade elementar; tradução de condições em coleções; justificação de igualdades por pertinência de elemento arbitrário. A comparação sistemática de infinitos pertence a 9.6. O Tópico sustenta domínios, intervalos, eventos e relações posteriores.

---

# Parte I — Núcleo da Arquitetura Matemática

## 3. Identidade, pergunta central e finalidade

Em 1.1, o estudante aprendeu a formular e interpretar afirmações, controlar condições e quantificadores. Em 1.2, aprendeu a examinar razões, construir demonstrações, produzir refutações e caracterizar possibilidades. Em 1.3, passa a tratar os objetos determinados por condições como coleções que podem ser comparadas, transformadas e novamente organizadas.

**Pergunta central:** como organizar objetos por suas propriedades, transformar condições em conjuntos e investigar rigorosamente as relações e estruturas resultantes?

O Tópico não deverá reduzir-se a um vocabulário de símbolos, uma taxonomia de coleções, procedimentos de pintura de diagramas ou problemas de contagem de pessoas. A primeira experiência sistemática com conjuntos deverá tornar perceptível a ligação entre pertinência, predicados, operações, demonstrações e estrutura.

O estudo adotará uma perspectiva elementar de conjuntos, com compreensão restrita a domínios estabelecidos. Não constitui curso de fundamentos axiomáticos da matemática. A centralidade demonstrativa recai sobre a pertinência de um elemento arbitrário: propriedades do conjunto inteiro são estabelecidas por condições de pertencimento, sem depender de enumeração.

## 4. Unidade curricular, Partes e movimentos

| Escala | Decisão |
|---|---|
| Unidade curricular | Um Tópico integrado. |
| Blocos | Nenhum. |
| Texto Teórico | Quatro Partes. |
| Texto Prático | Cinco movimentos matemáticos. |
| Produção | Preferencialmente integral; divisão apenas se a densidade justificar. |
| Edição | Preferencialmente apostila integrada. |

Constituir, comparar e operar com conjuntos são ações que se apoiam reciprocamente; conjuntos de conjuntos e cardinalidades reorganizam e aprofundam esses recursos. Não há um resultado intermediário que exija um Bloco autônomo para manter suas dependências inteligíveis. As Partes são mudanças de foco no raciocínio, não cursos separados. Não impor abertura física de página, divisão de trabalho ou encerramento padronizado para cada Parte.

A coincidência com a quantidade de Partes e movimentos dos Tópicos anteriores é uma decisão local, não uma regra curricular.

## 5. Contrato de entrada

| Conhecimento efetivamente construído | Função nova em 1.3 |
|---|---|
| Objeto, expressão e representação (1.1) | Distinguir conjunto, seus elementos e sua escrita. |
| Predicados, atribuições, domínios e quantificação (1.1) | Constituir conjuntos por compreensão e traduzir inclusão, igualdade e não vacuidade. |
| Conectivos, equivalências e negações (1.1) | Definir operações, investigar perfis de pertinência e demonstrar identidades. |
| Necessidade, suficiência e consequência em um domínio (1.1) | Interpretar inclusão e igualdade como relações entre condições. |
| Testemunhas, contraexemplos e existência única (1.1–1.2) | Refutar inclusões, distinguir conjuntos, reconhecer seleção vazia e determinação. |
| Objeto arbitrário, demonstração direta e casos (1.2) | Provar inclusões, decomposições e cobertura de regiões. |
| Demonstração de caracterizações e controle de suposições (1.2) | Estabelecer dupla inclusão e critérios necessários e suficientes. |
| Diagnóstico, reconstrução, limite e realização (1.2) | Investigar identidades falsas, distribuições possíveis e suficiência de dados. |

Recuperar esses recursos quando adquirirem função conjuntista, sem repetir o curso de lógica ou de demonstrações. Os problemas de consultas fixas e perfis de respostas já foram investigados na questão 50 de 1.1 e na questão 43 de 1.2. Podem ser reinterpretados por conjuntos, mas não devem ser reapresentados como descoberta inédita.

Admitem-se inteiros familiares, comparação, paridade, operações elementares, contagem de coleções finitas e pequenas transformações literais justificadas. Não pressupor a fundamentação sistemática dos números, indução, combinatória, relações ou funções.

Preservar a lógica clássica e a convenção de domínios gerais de quantificação não vazios. Um subconjunto, inclusive aquele que serve de restrição de quantificação, pode ser vazio. Interpretar quantificação restrita por implicação ou conjunção no domínio ambiente. Não confundir domínio geral com conjunto selecionado, nem universo local com um conjunto de todos os conjuntos.

## 6. Contrato de saída e evidências

| Capacidade canônica | Evidência de domínio funcional |
|---|---|
| Conceitual | Distinguir conjunto, elemento, singleton, subconjunto, vazio e conjunto das partes. |
| Operacional | Determinar e transformar operações, respeitando agrupamento, universo e condições. |
| Lógico-demonstrativa | Provar inclusões, igualdades, caracterizações e identidades por pertinência; produzir refutações admissíveis. |
| Representacional | Ler, construir e escolher descrições verbais, extensão, compreensão, diagramas e tabelas de pertinência. |
| Estratégica/heurística | Selecionar uma representação, decomposição ou via de prova adequada sem indicação permanente. |
| Estrutural/generalização | Reconhecer a mesma condição sob diferentes registros, investigar propriedades das operações e das famílias de subconjuntos. |
| Investigativa/modelagem | Reconstruir conjuntos ou distribuições a partir de restrições, demonstrar possibilidade e impossibilidade e distinguir informação determinada de indeterminada. |
| Metacognitiva/autonomia | Diagnosticar erros de pertinência, nível, universo, agrupamento, contagem e generalização; verificar e reparar argumentos. |

A precisão simbólico-notacional sustenta todas essas capacidades; não substitui a capacidade estrutural. O estudante deverá conseguir raciocinar também sobre conjuntos não dados por enumeração.

Compreensão inicial: acompanhar e reconstruir os desenvolvimentos. Domínio funcional: produzir argumentos e resolver problemas representativos de modo independente. Domínio integrado: transferir os recursos para outras estruturas e Tópicos. O domínio integrado continuará amadurecendo ao longo do Plano, sem condição arbitrária de porcentagem de acertos para prosseguir.

## 7. Gargalos conceituais e regimes

| Gargalo | Distinção a estabelecer |
|---|---|
| Objeto e representação | Ordem da escrita e repetições não alteram o conjunto. |
| Objeto e singleton | Distinguir $a$ de $\{a\}$; observar o nível de cada elemento. |
| Pertinência e inclusão | $a\in A$ não é a mesma afirmação que $a\subseteq A$; esta última pressupõe que $a$ seja um conjunto. |
| Vazio e unitário | $\varnothing$ não possui elementos, $\{\varnothing\}$ possui um. |
| Inclusão e igualdade | Uma direção não estabelece as duas. |
| Inclusão e inclusão própria | Uma inclusão admite igualdade. |
| Igualdade e mesma cardinalidade | A quantidade não identifica os elementos. |
| Disjunção e vazio | $A\cap B=\varnothing$ não obriga $A$ ou $B$ a ser vazio. |
| Diferença e complementar | O complementar depende do universo local. |
| Diagrama e estrutura | Formas, posições e áreas do desenho não constituem propriedades conjuntistas por si mesmas. |
| Região lógica e região realizada | Uma combinação possível de pertinência pode não ocorrer. |
| Conjunto e conjunto das partes | Elementos de $\mathcal P(A)$ são subconjuntos de $A$, não automaticamente elementos de $A$. |
| Necessidade e realizabilidade | Cardinalidades não negativas precisam ser acompanhadas da verificação e construção de uma configuração admissível. |
| Cardinalidade regional e identificação | Conhecer quantos objetos ocupam uma região não determina quais objetos a ocupam. |

Predominam os regimes conceitual, operacional, demonstrativo e representacional, articulados com o simbólico-notacional e o investigativo. A capacidade estrutural torna-se especialmente importante: compreender como condições e operações preservam relações. Não criar uma nova classificação de regimes para este Tópico.

## 8. Graus de compromisso e fronteiras positivas

**Núcleo fundamental:** conjunto, elemento, pertinência, extensão, compreensão, vazio, inclusão, igualdade, união, interseção, diferença, complementar, conjunto das partes e cardinalidade finita.

**Aprofundamentos estruturantes:** conjuntos como elementos; extensionalidade; dupla inclusão; propriedades e caracterizações das operações; diferença simétrica; representações de Venn, Euler e perfis; decomposições disjuntas; operações em famílias finitas não vazias; propriedades do conjunto das partes; contagem elementar por escolhas; reconstrução e determinação de informações. Desenvolver os mecanismos contratados nas §§9–14 de modo proporcional.

**Horizontes:** teoria axiomática, paradoxos, álgebra booleana, reticulados, relações de ordem e cardinalidades infinitas. Podem situar ideias futuras, mas não constituem requisitos de saída.

| Destino | Fronteira |
|---|---|
| Macroestrutura 2 | Fundamentação de números e operações; números reais e intervalos em 2.9. Usar números conhecidos como objetos, não construir sistemas numéricos por conjuntos. |
| 2.4 | Indução matemática e seu método formal; não exigir para justificar contagens elementares. |
| 6.1 | Pares ordenados, produto cartesiano, relações, domínio e imagem de funções. Não incluir produto cartesiano como conteúdo obrigatório de 1.3. |
| 6.3 | Injetividade, sobrejetividade, bijetividade e inversão como conteúdos sistemáticos. |
| 9.1 | Relações de equivalência, partições e ordem. A decomposição disjunta e diagramas de subconjuntos preparam esse estudo. |
| 9.2–9.3 | Princípios aditivo e multiplicativo gerais, inclusão-exclusão sistemática, combinações e identidades combinatórias. Contagens locais justificadas são legítimas. |
| 9.6 | Comparação de infinitos, enumerabilidade, bijeções infinitas e argumento diagonal. |
| 10.3 | Espaços amostrais, eventos e probabilidade. As operações conjuntistas serão recursos posteriores. |
| Além do recorte sistemático | Axiomática de Zermelo–Fraenkel, teoria de ordinais, construção conjuntista dos números, teoria geral de reticulados e álgebra booleana. |

Uma menção às limitações de compreensão irrestrita pode motivar o domínio previamente dado; não desenvolver paradoxos como núcleo obrigatório. Não ensinar uma técnica futura em profundidade apenas porque é possível aplicá-la a um exemplo presente.

---

# Parte II — Arquitetura do Texto Teórico

## 9. Percurso geral

| Parte | Pergunta orientadora | Saída local |
|---|---|---|
| I — Dos objetos aos conjuntos | Como uma coleção se torna um objeto matemático? | Pertinência, representação, domínio, vazio e níveis. |
| II — Inclusão, igualdade e relações entre conjuntos | Como comparar conjuntos e justificar suas relações? | Inclusão, refutação, extensionalidade, dupla inclusão e tradução lógica. |
| III — Operações e estrutura dos conjuntos | Como construir conjuntos e investigar as operações? | Operações, identidades, caracterizações, decomposição e famílias finitas. |
| IV — Conjuntos de conjuntos, cardinalidade e investigação | Que estruturas e quantidades resultam de seleções e combinações? | Conjunto das partes, contagem elementar, perfis e investigação integradora. |

A Parte I será econômica, mas não superficial. As Partes II e III concentram os fundamentos demonstrativos e a estrutura das operações. A Parte IV introduz um novo nível de abstração e integra os conhecimentos na investigação dos três filtros. Não fixar extensões relativas, quantidade de demonstrações ou frequência de recursos visuais.

## 10. Parte I — Dos objetos aos conjuntos

### 10.1. A condição que determina uma coleção

Abertura candidata: cartões numerados de 1 a 12. Selecionar pares, números maiores que 5 e aqueles que satisfazem simultaneamente ambas as condições. A pergunta não se limita ao valor lógico de uma sentença para cada cartão: a seleção resultante passa a constituir um objeto matemático próprio.

Introduzir conjunto e elemento em sentido elementar, adotando o comportamento extensional. Construir $x\in A$ e $x\notin A$. Diferenciar o objeto da sua representação. Ordem e repetições de elementos na escrita são irrelevantes: $\{1,2,3\}=\{3,2,1,1\}$. Não confundir conjunto com lista ou sequência.

Conjuntos podem conter objetos distintos, inclusive outros conjuntos. Usar símbolos ou objetos cujas identidades estejam estabelecidas, evitando pressuposições sobre uma construção conjuntista dos números.

### 10.2. Representações e compreensão restrita

Construir extensão, descrição verbal e compreensão:

$$
A=\{x\in D:P(x)\}.
$$

A pertinência a $A$ é determinada pelo pertencimento a $D$ e pela condição $P(x)$ nesse domínio. Diferenciar constituir uma coleção de afirmar que todos os elementos de $D$ satisfazem $P$.

Uma condição pode determinar conjuntos diferentes em domínios diferentes. Condições distintas podem selecionar os mesmos elementos em um domínio. As reticências só são adequadas quando uma regra ou convenção suficientemente precisa determina sua continuação.

Não exigir enumeração quando a condição define uma coleção de modo inteligível. Não definir conjuntos pela compreensão irrestrita de todos os objetos concebíveis.

### 10.3. Vazio, singleton e níveis

O vazio $\varnothing$ surge quando nenhuma testemunha do domínio satisfaz a condição. Distinguir ausência de elementos de ausência de descrição ou desconhecimento de elementos. A unicidade do vazio será justificada pelo critério de igualdade na Parte II.

Construir explicitamente os contrastes

$$
\varnothing,\qquad
\{\varnothing\},\qquad
\{\varnothing,\{\varnothing\}\}.
$$

As respectivas cardinalidades são 0, 1 e 2. Distinguir elemento direto e elemento de um conjunto que, por sua vez, é elemento de outro. Um conjunto unitário contendo um objeto não se confunde com o objeto. Evitar figuras que confundam inclusão de regiões com pertinência de um conjunto-objeto.

A classificação finito/infinito será retomada brevemente na Parte IV. Não construir uma longa taxonomia de tipos de conjuntos.

## 11. Parte II — Inclusão, igualdade e relações entre conjuntos

### 11.1. Inclusão e sua refutação

Para conjuntos $A$ e $B$ contidos em um universo comum $U$, construir

$$
A\subseteq B
\iff
\forall x\in U\,(x\in A\to x\in B).
$$

Estabelecer sua negação:

$$
A\nsubseteq B
\iff
\exists x\in U\,(x\in A\land x\notin B).
$$

Na demonstração de inclusão, considerar um elemento arbitrário sob a hipótese de que pertence a $A$ e provar que pertence a $B$. Não pressupor que $A$ tenha elementos; quando vazio, a inclusão é verdadeira por vacuidade. Para refutar uma inclusão, apresentar uma testemunha admissível, não apenas um desenho ou uma instância que satisfaz a relação.

### 11.2. Pertinência e inclusão

Distinguir a relação de um objeto com um conjunto da relação entre dois conjuntos. Para $A=\{1,2,3\}$, $1\in A$ e $\{1\}\subseteq A$, mas $\{1\}\notin A$, considerando os números como objetos distintos dos singletons exibidos.

Para $B=\{1,\{2,3\}\}$, $\{2,3\}\in B$; isso não implica $\{2,3\}\subseteq B$. Trabalhar exemplos com conjuntos como elementos, incluindo casos em que ambas as relações são verdadeiras, apenas uma é verdadeira ou nenhuma é verdadeira. Uma comparação por inclusão só é usada quando os dois termos são conjuntos.

Estabelecer $a\in A\iff\{a\}\subseteq A$. A partir desse critério, investigar a diferença de nível sem impor uma regra de escolha mecânica baseada na aparência das letras ou na presença de chaves.

### 11.3. Propriedades e inclusão própria

Demonstrar reflexividade, inclusão do vazio e transitividade:

$$
A\subseteq A,\qquad \varnothing\subseteq A,
$$

$$
(A\subseteq B\land B\subseteq C)\Rightarrow A\subseteq C.
$$

Trabalhar inclusão própria $A\subsetneq B$ como inclusão acompanhada de desigualdade. Caracterizá-la pela existência de um elemento de $B$ que não pertence a $A$, além da inclusão. Explicitar a convenção: $\subseteq$ admite igualdade; $\subsetneq$ a exclui; $\subset$ varia entre autores. Não desenvolver ordens parciais sistematicamente.

### 11.4. Extensionalidade, igualdade e dupla inclusão

Adotar a extensionalidade como princípio fundamental: conjuntos com os mesmos elementos são iguais.

$$
A=B
\iff
\forall x\in U\,(x\in A\leftrightarrow x\in B).
$$

Justificar a unicidade do vazio e a irrelevância da ordem e das repetições. Estabelecer

$$
A=B\iff(A\subseteq B\land B\subseteq A).
$$

Demonstrar por dupla inclusão ou por uma equivalência de condições de pertinência para um elemento arbitrário. Distinguir igualdade de inclusão em uma direção. Para provar desigualdade, produzir um elemento que pertença exatamente a um dos conjuntos.

A demonstração por pertinência não deverá pressupor que conhecemos individualmente os elementos de $A$ ou $B$. O argumento permanece válido em conjuntos não enumerados.

### 11.5. Relações entre condições e relações entre conjuntos

Para $A=\{x\in D:P(x)\}$ e $B=\{x\in D:Q(x)\}$, estabelecer

$$
A\subseteq B\iff\forall x\in D\,(P(x)\to Q(x)),
$$

$$
A=B\iff\forall x\in D\,(P(x)\leftrightarrow Q(x)).
$$

Interpretar a suficiência de $P$ para $Q$ e a necessidade de $Q$ para $P$ na primeira relação. A equivalência válida num domínio pode depender das propriedades dos objetos; não apresentá-la como equivalência lógica proposicional irrestrita. Recuperar as distinções de 1.1 e 1.2 apenas na função nova.

Construir exemplos em que as inclusões sejam determinadas e outros em que os dados não determinem uma comparação. O contraexemplo a uma conclusão garantida deve respeitar todas as hipóteses. Preparar a passagem das relações para as operações.

## 12. Parte III — Operações e estrutura dos conjuntos

### 12.1. Operações como condições de pertinência

| Operação | Condição para pertencer |
|---|---|
| União $A\cup B$ | $x\in A\lor x\in B$. |
| Interseção $A\cap B$ | $x\in A\land x\in B$. |
| Diferença $A\setminus B$ | $x\in A\land x\notin B$. |
| Complementar $A^c=U\setminus A$ | $x\in U\land x\notin A$, com $A\subseteq U$. |
| Diferença simétrica $A\triangle B$ | Pertencer a exatamente um de $A$ e $B$. |

A união é inclusiva. A diferença simétrica é derivada:

$$
A\triangle B=(A\setminus B)\cup(B\setminus A).
$$

Trabalhar exemplos que mostrem que a diferença não é em geral comutativa. O complementar é sempre relativo a um universo explicitado, e a diferença entre conjuntos não exige um universo externo adicional. Quando conveniente, escrever $A^c$ apenas dentro de um contexto que fixe $U$.

Compor operações e controlar agrupamento. Não depender de uma convenção tácita de precedência para misturas de união, interseção e diferença.

### 12.2. Representações de Venn, Euler e perfis

Construir diagramas como representações de condições de pertinência, não como definições das operações. Diagramas de Venn mostram todas as combinações consideradas, inclusive regiões que podem ser vazias. Diagramas de Euler representam relações particulares por disposição e convenções explícitas.

Uma região desenhada não garante existência de elemento nela. Para afirmar inclusão própria a partir da representação, deve haver informação de que existe elemento na região exclusiva do conjunto maior. Para representar disjunção, não se deve inferir que ambos os conjuntos são não vazios apenas porque foram desenhados dois contornos. Áreas, posições e tamanhos não exprimem cardinalidade sem codificação autorizada.

Usar tabelas de pertinência para comparar condições e operações, especialmente quando diagramas com muitos conjuntos se tornam pouco manejáveis. Distinguir uma tabela de valorações possíveis de um registro das valorações efetivamente realizadas por elementos do universo.

### 12.3. Famílias de identidades

Investigar, em domínio e universo adequados, as leis de comutatividade, associatividade, idempotência, distributividade (ambas as direções duais), absorção, identidades com vazio e universo, complementação, duplo complementar e as duas leis de De Morgan. Considerar também a relação $A\setminus B=A\cap B^c$ no universo comum.

Não produzir um catálogo extenso seguido de demonstrações mecanicamente repetidas. Selecionar provas representativas e justificar o mecanismo geral de tradução lógica. Os resultados utilizados posteriormente precisam estar estabelecidos ou legitimamente dedutíveis do que foi construído.

Exemplo contratado de mecanismo:

$$
\begin{aligned}
x\in A\cap(B\cup C)
&\iff (x\in A)\land((x\in B)\lor(x\in C))\\
&\iff ((x\in A)\land(x\in B))\\
&\qquad\lor((x\in A)\land(x\in C))\\
&\iff x\in(A\cap B)\cup(A\cap C).
\end{aligned}
$$

Para todo $x$ no universo comum, as condições são equivalentes; a extensionalidade estabelece a igualdade. Essa passagem integra equivalência lógica (1.1), controle do objeto arbitrário (1.2) e identidade conjuntista (1.3).

Utilizar diagramas e tabelas quando esclarecem ou sugerem a identidade. Uma figura particular não prova uma identidade geral. Uma tabela exaustiva de perfis possíveis, interpretada para um elemento arbitrário, pode fornecer um argumento geral. Não confundir confirmação num exemplo com demonstração.

### 12.4. Caracterizações por operações

Estabelecer e justificar as equivalências

$$
A\subseteq B
\iff A\cap B=A
\iff A\cup B=B
\iff A\setminus B=\varnothing.
$$

Também relacionar $A=B$ a $A\triangle B=\varnothing$ como consequência natural da definição de diferença simétrica. As duas direções precisam ser justificadas, não somente a substituição de um caso conhecido.

Essas relações constituem uma introdução à investigação estrutural: reconhecer uma relação por operações diferentes. Não antecipar a teoria geral de reticulados.

### 12.5. Decomposição em regiões disjuntas

Demonstrar

$$
A=(A\setminus B)\cup(A\cap B)
$$

e

$$
A\cup B=(A\setminus B)\cup(A\cap B)\cup(B\setminus A).
$$

Justificar cobertura e disjunção duas a duas. A decomposição pode conter partes vazias; não confundir essa convenção com a definição posterior de partição por partes não vazias.

Para três conjuntos, construir regiões por conjunções de condições positivas ou negativas de pertinência. Cada objeto do universo pertence exatamente à região determinada por seu perfil, inclusive o perfil de nenhuma pertinência. Essa ideia será central na investigação final.

### 12.6. Famílias finitas de conjuntos

Para $n\geq1$ e uma família $A_1,\ldots,A_n$, introduzir a união e a interseção finitas:

$$
x\in\bigcup_{i=1}^n A_i
\iff \exists i\in\{1,\ldots,n\}\,(x\in A_i),
$$

$$
x\in\bigcap_{i=1}^n A_i
\iff \forall i\in\{1,\ldots,n\}\,(x\in A_i).
$$

Explicitar índices como rótulos que percorrem uma coleção finita. A família pode incluir conjuntos iguais ou vazios. O número de conjuntos da família é positivo; não exigir união ou interseção de família vazia, operações sobre famílias arbitrariamente indexadas ou resultados sobre infinitos. O conjunto das partes será introduzido a seguir como coleção de todos os subconjuntos de um conjunto dado.

## 13. Parte IV — Conjuntos de conjuntos, cardinalidade e investigação

### 13.1. Conjunto das partes

Construir $\mathcal P(A)$ como o conjunto de todos os subconjuntos de $A$:

$$
X\in\mathcal P(A)\iff X\subseteq A.
$$

A escrita $\mathcal P(A)=\{X:X\subseteq A\}$ é abreviação dessa construção relativa a $A$, não aplicação de compreensão irrestrita. Explicitar que $X$ percorre subconjuntos, não elementos simples de $A$.

Exemplo candidato: $A=\{a,b,c\}$, com três objetos distintos. Enumerar os oito subconjuntos e organizá-los por cardinalidade ou escolhas. Um diagrama de inclusão pode unir dois subconjuntos quando o superior é obtido do inferior pela adição de exatamente um elemento. Não tratar todo cruzamento de linhas como novo vértice; não exigir teoria de Hasse, grafos ou reticulados.

Estabelecer

$$
\varnothing\in\mathcal P(A),\quad A\in\mathcal P(A),\quad
\mathcal P(\varnothing)=\{\varnothing\}.
$$

O conjunto das partes nunca é vazio.

### 13.2. Propriedades e investigação de conjecturas

Demonstrar

$$
A\subseteq B\iff\mathcal P(A)\subseteq\mathcal P(B).
$$

Na direção inversa, usar $A\in\mathcal P(A)$. Investigar e demonstrar

$$
\mathcal P(A\cap B)=\mathcal P(A)\cap\mathcal P(B).
$$

Distinguir a interseção da união. A identidade proposta

$$
\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B)
$$

não vale em geral: por exemplo, para singletons disjuntos $A=\{a\}$ e $B=\{b\}$ com $a\ne b$, o conjunto $\{a,b\}$ pertence ao membro esquerdo e não ao direito. A autoria pode investigar a inclusão sempre válida e as situações em que ocorre igualdade, se o desenvolvimento for proporcional. Essa caracterização adicional não constitui novo requisito de saída. O núcleo contratado é reconhecer o nível das pertinências, demonstrar as propriedades anteriores e refutar a falsa identidade geral.

### 13.3. Cardinalidade finita

Construir $|A|$ como quantidade de elementos distintos de um conjunto finito. Estabelecer $|\varnothing|=0$ e a diferença entre igualdade de conjuntos e igualdade de cardinalidades.

Para conjuntos finitos, justificar

$$
(A\subseteq B\land |A|=|B|)\Rightarrow A=B.
$$

Se houvesse um elemento de $B$ ausente de $A$, a inclusão seria própria e $B$ teria pelo menos um elemento a mais. Usar contagem de coleções finitas e decomposição disjunta, sem pressupor teoria de bijeções. A propriedade é finita; não estender indiscriminadamente a infinitos.

### 13.4. Quantidade de subconjuntos

Para $A$ finito, estabelecer

$$
\boxed{|\mathcal P(A)|=2^{|A|}}.
$$

Explicar a correspondência entre cada subconjunto e uma escolha de incluir ou excluir cada elemento de uma lista que enumera $A$ sem repetição. Justificar que toda sequência de escolhas determina exatamente um subconjunto, que subconjuntos distintos diferem em alguma escolha e que nenhum é omitido. A cada elemento acrescentado, as possibilidades duplicam; para $n$ elementos o produto de $n$ fatores 2 é $2^n$. Para $n=0$, existe a única seleção vazia e $2^0=1$.

Essa é uma contagem elementar por escolhas sucessivas, com significado local de potência de expoente natural. Explicar a duplicação para uma lista finita arbitrária, não apenas observar os primeiros valores. Não utilizar indução formal, fórmula de combinações ou teorema binomial como pré-requisitos. O caso de restrições sobre seleções pode servir a exemplos e problemas posteriores.

### 13.5. Contagem por decomposição

Para conjuntos finitos, justificar aditividade local de cardinalidades de coleções disjuntas pela contagem sem omissão nem repetição. A partir das decomposições da Parte III, demonstrar

$$
\boxed{|A\cup B|=|A|+|B|-|A\cap B|}.
$$

A soma das cardinalidades individuais conta duas vezes os elementos da interseção. A prova deve tornar essa correção necessária, em vez de apresentar uma regra mnemônica.

Investigar cardinalidades de regiões exclusivas, casos disjuntos, inclusões e limites de uma união. Por exemplo, para $A,B\subseteq U$ finitos, a união não pode ser menor que o maior conjunto nem maior que a soma das cardinalidades ou que $|U|$. Tratar limites como argumentos locais, não como uma coleção de fórmulas a decorar.

A investigação dos três filtros usará oito regiões e contagem por decomposição; não precisa assumir um teorema geral de inclusão-exclusão.

### 13.6. Finitude e horizonte do infinito

Reconhecer conjuntos finitos, inclusive o vazio, e conjuntos que não podem ser esgotados por uma lista finita. Distinguir infinitude de uma lista muito longa ou de uma descrição com reticências ambíguas.

Uma breve observação sobre a possibilidade de comparar tamanhos de conjuntos infinitos por correspondências pode motivar 9.6, mas não constituirá teoria cardinal neste Tópico. Não usar aritmética cardinal infinita nas fórmulas de contagem finita; não pressupor enumerabilidade, bijeções infinitas, Cantor ou diagonalização.

## 14. Investigação integradora — O problema dos três filtros

### 14.1. Situação e pergunta

Um arquivo possui um universo $U$ de 14 registros distintos. Os subconjuntos $A,B,C\subseteq U$ representam três critérios. Um registro pode satisfazer qualquer combinação de critérios, inclusive nenhum. As interseções de dois critérios incluem aqueles registros que também satisfazem o terceiro.

| Informação fornecida | Cardinalidade |
|---|---:|
| Universo $U$ | 14 |
| $A$ | 10 |
| $B$ | 8 |
| $C$ | 7 |
| $A\cap B$ | 6 |
| $A\cap C$ | 5 |
| $B\cap C$ | 4 |

Investigar compatibilidade, determinação das regiões, possibilidades de interseção tripla e quantidades que satisfazem nenhum critério. Distinguir a distribuição de quantidades da identificação dos registros.

Não apresentar a fórmula ou todos os resultados imediatamente ao estudante. Permitir tentativas de organizar os dados; a necessidade de um parâmetro e de regiões disjuntas deverá surgir da investigação.

### 14.2. Reconstrução das oito regiões

Seja $t=|A\cap B\cap C|$. Os números nas regiões são forçados a assumir os valores abaixo.

| Perfil de pertinência a $A,B,C$ | Região | Cardinalidade |
|---|---|---:|
| 100 | $A\setminus(B\cup C)$ | $t-1$ |
| 010 | $B\setminus(A\cup C)$ | $t-2$ |
| 001 | $C\setminus(A\cup B)$ | $t-2$ |
| 110 | $(A\cap B)\setminus C$ | $6-t$ |
| 101 | $(A\cap C)\setminus B$ | $5-t$ |
| 011 | $(B\cap C)\setminus A$ | $4-t$ |
| 111 | $A\cap B\cap C$ | $t$ |
| 000 | $U\setminus(A\cup B\cup C)$ | $4-t$ |

Aqui 1 indica pertinência e 0 indica não pertinência. Justificar cada expressão pela decomposição: por exemplo, $(A\cap B)\setminus C$ possui $6-t$ registros; somente $A$ possui $10-(6-t)-(5-t)-t=t-1$. A união é formada pelas sete regiões internas e possui $10+t$ registros; o exterior possui $14-(10+t)=4-t$.

Trabalhar manipulações inteiras simples com explicação local. Não pressupor sistemas lineares, inequações sistemáticas ou inclusão-exclusão geral.

### 14.3. Caracterização de todas as distribuições

**Necessidade.** As oito cardinalidades devem ser inteiros não negativos. As regiões somente $B$ e somente $C$ exigem $t\geq2$; a região $BC$ sem $A$ e a região exterior exigem $t\leq4$. As outras restrições são satisfeitas nesse intervalo. Como $t$ é inteiro, necessariamente $t\in\{2,3,4\}$.

**Suficiência.** Para cada $t$ em $\{2,3,4\}$, todas as quantidades são não negativas e somam 14. Distribuir os 14 registros distintos em oito grupos disjuntos dessas quantidades (permitir grupos vazios). Definir $A$ como reunião dos grupos cujo primeiro indicador é 1, e analogamente $B$ e $C$. Verificar, pela soma dos grupos correspondentes, as seis cardinalidades fornecidas. A construção estabelece realizabilidade e exclui a hipótese de que as restrições numéricas sejam apenas necessárias.

| $t$ | Somente A | Somente B | Somente C | AB sem C | AC sem B | BC sem A | ABC | Nenhum |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 4 | 3 | 2 | 2 | 2 |
| 3 | 2 | 1 | 1 | 3 | 2 | 1 | 3 | 1 |
| 4 | 3 | 2 | 2 | 2 | 1 | 0 | 4 | 0 |

Resultado contratado:

$$
\boxed{|A\cap B\cap C|\in\{2,3,4\},\text{ e os três valores são realizáveis}.}
$$

Essas são exatamente as três distribuições de cardinalidades regionais, não exatamente três triplas de conjuntos de registros identificados.

### 14.4. Determinação e indeterminação

| Interseção tripla | União | Exterior |
|---:|---:|---:|
| 2 | 12 | 2 |
| 3 | 13 | 1 |
| 4 | 14 | 0 |

Os dados originais não determinam a interseção tripla, a união nem toda a distribuição. O conhecimento de $t$, da cardinalidade da união ou do exterior é suficiente para determinar as oito cardinalidades, pois as relações são respectivamente $t$, $10+t$ e $4-t$. Uma informação adicional redundante pode não resolver a indeterminação.

Distinguir informação que determina quantidades de informação que identifica os registros individualmente. Por exemplo, permutar dois registros de regiões não vazias distintas conserva as quantidades e altera a atribuição de pelo menos um critério. Logo conhecer a distribuição não garante a identificação dos conjuntos específicos.

Não confundir o caráter necessário de uma condição com a necessidade de conhecer uma informação específica: diferentes dados adicionais podem determinar a mesma estrutura quantitativa.

### 14.5. Perfis de pertinência e conexão com o conjunto das partes

Cada registro possui um perfil de três valores de pertinência. Existem oito perfis possíveis, correspondentes às seleções dos três critérios. Essa correspondência se apoia na construção do conjunto das partes e nas valorações lógicas de 1.1.

Cada registro realiza exatamente um perfil. As regiões são disjuntas e sua união é $U$, mesmo quando algumas regiões são vazias. As oito possibilidades lógicas não asseguram oito regiões ocupadas.

Como aprofundamento integrador, justificar que registros com o mesmo perfil não podem ser distinguidos pela pertinência a qualquer conjunto obtido somente por operações de união, interseção, diferença, complementar e diferença simétrica a partir de $A,B,C$, com universo fixo $U$. Cada condição resultante depende apenas dos valores de pertinência iniciais: aplicar sucessivamente as operações preserva a igualdade desses valores. Não desenvolver recursão formal, relações de equivalência ou álgebra booleana geral.

Não converter esse aprofundamento em novo curso de classificação de todas as expressões possíveis. Seu papel é mostrar que a capacidade de distinguir objetos depende das informações de pertinência disponíveis.

### 14.6. Função formativa e conferência arquitetônica

A investigação mobiliza predicados, equivalências e perfis (1.1); necessidade, suficiência, contraexemplo, construção e determinação (1.2); operações, decomposição, conjunto das partes e cardinalidade (1.3). O fechamento deve mostrar a unidade da Macroestrutura, não repetir os textos anteriores.

Na formalização desta arquitetura, foi executada uma enumeração independente dos 116.280 vetores ordenados de oito inteiros não negativos com soma 14. Após aplicar as seis restrições de cardinalidade, restaram precisamente os três vetores da tabela do §14.3. Os valores de $t$ e as expressões regionais coincidiram integralmente. A enumeração confirma a consistência do problema contratado, mas a autoria deverá apresentar a demonstração matemática por necessidade e construção, não substituir a prova por busca computacional.

A investigação dos três filtros é uma proposta didática local; não foi estabelecida atribuição bibliográfica específica. A autoria deverá preservar os resultados contratados e explicitar eventual adaptação posterior.

---

# Parte III — Arquitetura do Texto Prático

## 15. Contrato de entrada prático e relação com a teoria

A prática partirá do mestre de 1.3 definitivo e congelado em 01/01/2027, não apenas dos conteúdos planejados. A sincronização foi concluída nesta revisão (§26), que identifica a teoria disponível, as demonstrações e investigações já resolvidas e os refinamentos da autoria prática. Consultar o mestre integral na revisão indicada no §26.1 e distinguir conhecimentos disponíveis para mobilização de competências ainda a adquirir. A sincronização não aprova antecipadamente as atividades.

A teoria disponibiliza conceitos, procedimentos, provas e estratégias; a prática desenvolve fluência, seleção autônoma, transferência e controle dos argumentos. Não antecipar na teoria todas as estratégias dos problemas práticos. Não corrigir silenciosamente uma lacuna teórica no gabarito.

## 16. Cinco movimentos matemáticos

### Movimento I — Constituir, interpretar e representar conjuntos

Traduzir condições em coleções, extensionais em descrições por compreensão e representações em afirmações de pertinência; variar domínios; reconhecer quando a mesma condição seleciona conjuntos diferentes; investigar descrições equivalentes num domínio. Trabalhar chaves, vazio, singleton, objetos que são conjuntos e níveis de pertinência.

Exemplo candidato: dado $A=\{2,4,6,8\}$, produzir condições diferentes que selecionem exatamente seus elementos em um domínio explicitado. Variar o domínio e examinar quais descrições continuam válidas.

Não limitar a prática inicial a classificar sentenças com símbolos. O estudante deve construir objetos que satisfaçam restrições e explicar por que suas descrições são suficientes.

### Movimento II — Comparar, caracterizar e demonstrar relações

Demonstrar inclusões com elementos arbitrários; refutar inclusões por testemunhas; demonstrar igualdade por dupla inclusão ou equivalência de pertinência; distinguir pertinência de inclusão e inclusão própria. Investigar relações garantidas por hipóteses parciais.

Exemplo candidato: $A\subseteq B$ e $A\subseteq C$. Essas hipóteses não garantem comparabilidade entre $B$ e $C$. Construir situações compatíveis que realizem relações diferentes e justificar o que é realmente garantido, como $A\subseteq B\cap C$, quando a interseção já estiver disponível. Não pedir prova de inexistência de uma consequência apenas a partir de um exemplo que não respeita todas as hipóteses.

### Movimento III — Operar, transformar e justificar

Estabilizar operações simples e compostas, uso do universo, agrupamento, traduções lógicas, diagramas, decomposições e identidades. Progredir de representações fornecidas para representações solicitadas e finalmente escolhidas pelo estudante.

Alternar cálculo e demonstração. Solicitar a investigação de identidades sem anunciar se são verdadeiras ou falsas quando essa decisão for parte do trabalho. Para uma identidade válida, acompanhar a pertinência arbitrária ou estabelecer as duas inclusões; para uma falsa identidade, construir conjuntos e elemento que a violem.

Trabalhar também hipóteses adicionais que tornem uma identidade válida, desde que o estudante tenha recursos para encontrá-las. Evitar transformar toda a prática em pintura mecânica de regiões.

### Movimento IV — Construir subconjuntos e investigar cardinalidades

Explorar conjuntos das partes, seleções restritas, famílias de subconjuntos, comparação de cardinalidades, decomposição disjunta, cardinalidade da união e reconstrução de regiões.

Exemplo candidato: em $A=\{a,b,c,d,e\}$, com cinco elementos distintos, investigar os subconjuntos que contêm $a$, excluem $e$ e contêm exatamente um de $b,c$. A solução pode organizar as duas alternativas para $b,c$ e as duas decisões sobre $d$, produzindo quatro subconjuntos, com cobertura e ausência de duplicatas justificadas. Não pressupor combinações.

Incluir atividades que investiguem as propriedades de $\mathcal P(A)$ e níveis de pertinência, e não apenas enumeração. Controlar que condições sobre elementos de $A$ e condições sobre elementos de $\mathcal P(A)$ não são intercambiáveis.

### Movimento V — Reconstruir, investigar e generalizar

Investigar compatibilidade de informações, reconstrução de conjuntos a partir de operações e relações fornecidas, condições de existência, indeterminação e caracterizações. Preservar ao estudante decisões sobre representação, decomposição, método e suficiência das informações.

Uma possibilidade é fornecer resultados de algumas operações sem fornecer os conjuntos originais e pedir que se investigue a realizabilidade, a unicidade ou as possibilidades de reconstrução. Outra é selecionar restrições de pertinência e investigar quais informações adicionais distinguem coleções admissíveis.

Incluir ao menos uma oportunidade de transferência substancialmente diferente do problema dos três filtros. Não basta alterar as seis cardinalidades e repetir o mesmo esquema de parâmetro. A questão nova deve exigir a descoberta de uma estrutura, representação ou argumento, e pode inclusive trabalhar conjuntos não especificados por quantidades.

Os exemplos deste documento orientam a autoria; não são exercícios já aprovados.

## 17. Progressão, cobertura e distribuição de esforço

A distribuição será híbrida: aquisição local de conceitos e operações, demonstração de propriedades e integração cumulativa. Espera-se maior concentração de trabalho nos movimentos II, III e IV, mantendo o V como espaço de decisão independente. Não fixar quantidades de atividades por movimento nem replicar 50 ou 43 questões dos Tópicos anteriores.

| Conhecimento teórico | Evidência prática |
|---|---|
| Constituição e níveis | Construir conjunto por condição, distinguir vazio e singleton e pertinência direta. |
| Inclusão e igualdade | Provar uma relação geral, produzir testemunha da falha ou construir configuração compatível. |
| Operações | Calcular, traduzir, compor e controlar universo e agrupamento. |
| Identidades | Justificar por pertinência ou dupla inclusão; refutar ou reparar uma proposta. |
| Decomposição | Demonstrar cobertura e disjunção; escolher regiões úteis à investigação. |
| Conjunto das partes | Construir seleções com restrições, controlar níveis e demonstrar propriedades. |
| Cardinalidade | Contar sem omissões nem repetições; justificar limites e correções de sobreposição. |
| Reconstrução | Demonstrar necessidade, construir realizações e distinguir determinação de indeterminação. |
| Integração de 1.1–1.3 | Formular condições, escolher representações, construir demonstrações e transferir estruturas sem método anunciado. |

A retirada de apoio deve retirar passos, indicações de estratégia e representações prontas, não hipóteses essenciais. Uma tabela ou diagrama pode ser fornecido quando sua leitura é a competência pretendida; não fornecer de antemão a decomposição decisiva quando descobri-la é a finalidade.

As atividades finais de 1.1 e 1.2 já investigaram identificação por consultas fixas, perfis de respostas e limites de estratégias. Aproveitar o conhecimento, mas variar substancialmente o trabalho se houver recuperação desses contextos. A novidade não se mede pela troca de nomes ou números.

## 18. Contrato negativo

Não pressupor construção formal dos sistemas numéricos, intervalos reais, indução, produto cartesiano, funções, bijeções, relações de equivalência, ordens, partições gerais, grafos, princípios gerais de contagem, combinações, inclusão-exclusão de número arbitrário de conjuntos, cardinalidade infinita ou teoria axiomática.

Justificar localmente toda aritmética ou notação auxiliar necessária. Uma técnica nova pode ser objeto de descoberta se os dados e conhecimentos disponíveis permitirem reconstruí-la. Não fazer de uma técnica futura uma premissa indispensável da solução-modelo.

Estratégias mais avançadas espontaneamente escolhidas pelo estudante podem ser aceitas quando válidas e compatíveis com a competência solicitada. Não confundir possibilidade de uma solução avançada com autorização para exigir esse repertório.

## 19. Gabarito comentado e auditoria prática

Resolver integralmente todas as atividades e subitens. Adaptar a resolução à obrigação matemática, sem impor um modelo textual repetitivo.

| Tipo de tarefa | Obrigação |
|---|---|
| Inclusão | Argumento geral sobre elemento arbitrário, incluindo vacuidade quando pertinente. |
| Não inclusão | Testemunha que pertence ao primeiro conjunto e não ao segundo. |
| Igualdade | Duas inclusões ou equivalência das condições de pertinência. |
| Desigualdade | Elemento que pertença exatamente a um dos conjuntos. |
| Operações | Domínio, universo, agrupamento e condição de pertinência corretos. |
| Conjunto das partes | Nível de pertinência, cobertura dos subconjuntos e ausência de duplicatas. |
| Cardinalidade | Finitude, decomposição, cobertura, disjunção e correção de sobreposição. |
| Reconstrução | Necessidade das restrições e construção que realiza cada possibilidade anunciada. |
| Indeterminação | Duas ou mais configurações admissíveis que discordem quanto à informação investigada. |
| Reformulação | Identificar alteração do enunciado e demonstrar o resultado reformulado. |

Aceitar argumentos alternativos válidos. Uma figura pode integrar a prova se sua interpretação sustenta a generalidade. Conferir toda atividade e adaptação independentemente, incluindo casos extremos, conjuntos vazios, restrições incompatíveis, universos diferentes e informações insuficientes.

Ao detectar lacuna, distinguir falha real na teoria, tarefa fora do contrato, método futuro escolhido pelo gabarito, retirada prematura de apoio ou requisito anterior insuficientemente dominado. Corrigir a camada responsável e registrar a intervenção.

---

# Parte IV — Investigação bibliográfica e representacional

## 20. Programa de investigação

O corpus pode ser localizado tanto no [GitHub](https://github.com/AlanzitoGameplays/plano_estudo_matematico_corpus) quanto no [Google Drive](https://drive.google.com/drive/folders/1WOdCIrRbiyK_q8RRn0op2mPs9KRUXeYB), com [núcleo teórico](https://drive.google.com/drive/folders/1U_Lw4ANBjpJ8Wjp5cb44HWObBrJZHiPV), [núcleo prático](https://drive.google.com/drive/folders/15kVcGSjQrbB5pVd4BUytvjSR93zBLT7F) e [núcleo formativo](https://drive.google.com/drive/folders/18SwD5WOrMlXaGjG6tJDoshkdoe63j2-3).

As pastas foram localizadas em etapa anterior. Se o GitHub retornar ponteiros Git LFS, procurar a edição correspondente no Drive ou nas cópias disponíveis no ambiente. Não confundir a existência de um arquivo com sua leitura. Consultar o Catálogo do Corpus V5.0 e identificar exemplares reais, edições, recortes e contribuições.

| Fonte | Recorte a investigar | Função matemática/didática |
|---|---|---|
| Richard Hammack, Book of Proof, 3ª ed., versão 3.4 | Cap. 1, §§1.1, 1.3–1.8; cap. 8 sobre provas envolvendo conjuntos, conferir no exemplar | Pertinência, inclusão, conjunto das partes, operações, diagramas, famílias e demonstrações. |
| Kenneth H. Rosen, Discrete Mathematics and Its Applications, 8ª ed. | §§2.1–2.2 | Definições, identidades, tabelas de pertinência, inclusão recíproca e limites dos diagramas. |
| Gelson Iezzi e Carlos Murakami, Fundamentos de Matemática Elementar, vol. 1 | Capítulo de conjuntos, conferir no exemplar | Terminologia brasileira, notação, exemplos e calibração de aplicações elementares. |
| Oscar Levin, Discrete Mathematics: An Open Introduction | Recortes pertinentes sobre conjuntos e prova | Investigação e construção de significados. |
| OpenStax, Contemporary Mathematics | Capítulo de conjuntos, conferir na edição | Representações e problemas de interpretação e aplicação. |
| OBMEP e coleções de problemas do corpus | Seleção, classificação, dados suficientes e contagem | Problemas autênticos ou adaptados com trabalho matemático significativo. |
| Fomin, Genkin e Itenberg, Mathematical Circles; Paul Zeitz, The Art and Craft of Problem Solving | Problemas estruturais, mudança de representação e estratégia | Construção de problemas investigativos. |
| Pólya, Lakatos e Nelsen | Recortes de descoberta, conjectura, refutação e pensamento visual | Qualidade da investigação e legitimidade das representações. |

Na discussão arquitetônica anterior, foram examinados o sumário e passagens de Hammack (incluindo diagramas e famílias indexadas) e Rosen (incluindo §2.2 e provas de identidades). Isso fundamenta sua prioridade, mas não certifica leitura integral nem verificação bibliográfica de todas as obras da tabela. A formalização não repetiu essa pesquisa. A bibliografia efetivamente declarada no mestre aprovado encontra-se nas linhas 958–975 e está mapeada no §26.7. A sincronização não certifica reconsulta independente dos exemplares; a prática deverá realizar investigação própria.

Selecionar os mecanismos úteis, sem importar automaticamente o produto cartesiano, sistemas numéricos, paradoxos, famílias infinitas ou contagem avançada presentes em algumas fontes. Distinguir localização, consulta de sumário, exame de conteúdo e contribuição verificada. Identificar proveniência de problemas autênticos, adaptados e originais; resolver novamente cada adaptação, registrar mudanças e evitar atribuições inventadas.

Não impor quotas bibliográficas, número mínimo de obras por Parte ou referências que não tenham função demonstrável.

## 21. Representações e multimodalidade

| Registro | Função matemática |
|---|---|
| Coleções de objetos | Constituir e interpretar pertinência e seleção. |
| Representações de conjuntos como objetos | Controlar níveis, singleton, vazio e pertinência de conjuntos. |
| Diagramas de Euler | Representar relações específicas sob convenções explícitas. |
| Diagramas de Venn | Investigar operações, regiões e perfis possíveis. |
| Tabelas de pertinência | Traduzir lógica em operações, distinguir possibilidades de realizações e trabalhar vários critérios. |
| Diagramas de subconjuntos | Organizar $\mathcal P(A)$ por quantidade e inclusão imediata. |
| Árvores de escolhas | Justificar a contagem de subconjuntos sem duplicação. |
| Tabelas de regiões | Reconstruir distribuições, testar compatibilidade e reconhecer indeterminação. |

Diferenciar representação já fornecida pelo autor, representação especificada para materialização editorial e representação a ser construída pelo estudante. Preservar a cadeia função matemática → representação → fidelidade → implementação.

Nos diagramas de conjuntos como elementos, especificar inequivocamente se um contorno representa um conjunto-objeto ou uma região de inclusão. Nos diagramas de Venn, fixar universo, significado de cada região e indicação de ocupação; não codificar cardinalidades por áreas sem intenção expressa. Nas tabelas, explicitar eixos, marcas, ausências e totalidade dos perfis. Nos diagramas de subconjuntos, conferir rótulos e ligações — a ligação ascendente por adição de um elemento não pode unir subconjuntos incomparáveis.

Para o problema dos três filtros, a especificação matemática é a tabela de oito regiões do §14.2 e as três configurações admissíveis do §14.3, efetivamente desenvolvidas no mestre (linhas 839–906), inclusive a atribuição explícita dos registros às regiões e a conferência das seis cardinalidades. Um diagrama com números ou laboratório interativo poderá ser produzido na edição, se pertinente, a partir dessas informações. A impossibilidade de cardinalidades negativas não deve ser representada como distribuição efetiva de objetos.

Não criar seção obrigatória “Visual para HTML”. A autoridade semântica permanece no mestre Markdown/LaTeX. Quando a materialização exigir SVG ou recurso externo, especificar os objetos, relações, dados, rótulos e convenções necessários. Recursos interativos podem enriquecer o HTML, mas a experiência central deve possuir alternativa estática suficiente no PDF. Não homologar componentes nem produzir derivados nesta etapa.

Não fornecer no enunciado, por legenda, cor, preenchimento ou descrição acessível, a resposta que o estudante deverá descobrir.

---

# Parte V — Produção, auditoria e transferência

## 22. Integração da Macroestrutura 1 e transição curricular

O fechamento de 1.3 realiza a integração de três ações: formular afirmações com precisão, justificá-las ou refutá-las e organizar os objetos em estruturas matemáticas. A investigação dos três filtros é a culminância teórica desse percurso; o mestre encerra com a transição para 2.1 (linhas 950–956). As atividades finais deverão mobilizar cumulativamente esses recursos, sem criar uma avaliação adicional obrigatória apenas por se tratar do último Tópico da Macroestrutura.

A saída sustenta os 64 Tópicos seguintes. Em 2.1, números naturais, contagem, sucessão, agrupamentos e representações posicionais passam a constituir objetos de estudo sistemático. Os números empregados até aqui foram exemplos familiares e recursos auxiliares. A transição poderá perguntar o que distingue número de numeral, como organizar representações e por que os procedimentos aritméticos funcionam. Não antecipar a construção formal das operações, dos sistemas numéricos ou dos intervalos.

As ideias de domínio e pertinência serão retomadas em 2.9 e 6.1; inclusão e decomposição em 9.1; contagem em 9.2–9.3; infinitos em 9.6; eventos em 10.3. Não transformar tais retomadas em pré-requisitos retroativos.

## 23. Obrigações de autoria e fluxo

1. Conferir as autoridades vigentes, o escopo de 1.3 e os mestres definitivos de 1.1 e 1.2 — realizado para a autoria teórica.
2. Investigar as fontes pertinentes e construir os conhecimentos auxiliares legítimos — realizado para a teoria, com referências declaradas no mestre; a prática deverá investigar suas próprias fontes.
3. Produzir um único Texto Mestre Teórico integrado, orientado por um Prompt-Mestre do Tópico — concluído.
4. Auditar e submeter o mestre à aprovação; registrar sua revisão exata — concluído em 01/01/2027.
5. Sincronizar este documento com a teoria efetivamente aprovada, mapeando passagens, exemplos realizados, dependências e refinamentos práticos — concluído nesta revisão (§26).
6. Transferir a arquitetura atualizada e o mestre teórico integral ao projeto responsável pela prática; refinar as atividades e elaborar um único Prompt-Mestre prático — etapa seguinte.
7. Produzir, resolver, auditar e submeter à aprovação o mestre prático com Gabarito Comentado.
8. Materializar e validar a edição conforme os mestres e o contrato editorial, em tarefa própria.

As etapas descrevem dependências, não documentos administrativos adicionais. A produção integral é preferencial. Se a densidade justificar autoria por Partes, preservar uma única arquitetura, um único prompt por modalidade e recompor a unidade antes da entrega. Não dividir o Tópico por conveniência de impressão.

## 24. Auditoria arquitetônica e controles matemáticos

| Eixo | Critério de suficiência |
|---|---|
| Currículo | Cobertura do documento-mãe, continuidade de 1.1–1.2 e preparação de 2.1, sem antecipar conteúdos futuros sistemáticos. |
| Dependências | Conhecimentos auxiliares explicitados; lógica e prova recuperadas por função, não repetidas integralmente. |
| Níveis e notação | Pertinência, inclusão, vazio, singleton, conjunto das partes e identidade de objetos corretamente distinguidos. |
| Domínio e universo | Compreensão restrita, quantificação e complementares interpretados no contexto apropriado. |
| Demonstrações | Extensionalidade e objeto arbitrário; duas direções, contraexemplos admissíveis e equivalências justificadas. |
| Operações | Condições, agrupamento, identidades, famílias finitas e decomposições corretas. |
| Cardinalidade | Finitude, cobertura, ausência de repetição, casos vazios e justificação de $2^n$ sem técnica futura. |
| Investigação | As oito regiões derivadas corretamente; exatamente três distribuições realizáveis; suficiência comprovada por construção; quantidades e identidades separadas. |
| Didática | Profundidade seletiva, continuidade, prosa professoral, investigação e economia expositiva. |
| Prática | Resoluções integrais, autonomia, transferência, cobertura e contrato negativo. |
| Representações | Correspondência semântica, ocupação de regiões, rótulos e relações de diagramas, ausência de pistas indevidas. |
| Bibliografia e notação | Acesso real e proveniência; fórmulas e delimitadores, domínios, escopos e hipóteses conferidos. |

A conferência computacional dos três filtros registrada no §14.6 é evidência complementar local. A aprovação do mestre teórico possui registro próprio em VERSOES.md, com verificações adicionais. A sincronização não certifica a correção da prática ainda não produzida, a fidelidade das representações futuras ou a eficácia didática. Auditorias de mestre, edição e aprendizagem são distintas.

## 25. Estado, destino e convenção de transferência

| Objeto | Estado nesta revisão |
|---|---|
| Arquitetura de 1.3 | Consolidada em 01/01/2027; revisão 2 sincronizada. |
| Texto Teórico de 1.3 | Definitivo e congelado em 01/01/2027; commit 79572e4a1a255e102354798a51cd0bd4cbdcb911. |
| Sincronização com o mestre de 1.3 | Concluída (§26). |
| Texto Prático e Gabarito Comentado | A produzir, resolver, auditar e aprovar; arquitetura apta à transferência. |
| Edição integrada | Posterior aos dois mestres autorizados. |
| Macroestrutura 1 | Produção teórica encerrada: três mestres definitivos e arquiteturas sincronizadas; prática e edição de 1.3 ainda pendentes. |

Pasta de fontes: macroestruturas/v5.0/macroestrutura_01/topico_1-3/fontes/.

Arquivos centrais:

- Arquitetura_Matematica_Topico_1.3_Teoria_dos_Conjuntos_V5.0.md — este documento, revisão 2.
- Texto_Teorico_Topico_1.3_Teoria_dos_Conjuntos_V5.0.md — publicado e congelado.
- Texto_Pratico_Topico_1.3_Teoria_dos_Conjuntos_V5.0.md — nome previsto, ainda não publicado.

A arquitetura segue a convenção instituída em 1.1 e praticada em 1.2: um único documento integrado por Tópico, preservado ao lado dos mestres, compartilhado pelos dois projetos. A revisão 2 incorpora no §26 a identificação exata do mestre aprovado, a correspondência entre conteúdos contratados e passagens efetivas, escolhas autorais realizadas, recursos auxiliares, fronteiras, referências e refinamentos práticos. A revisão anterior permanece recuperável pelo commit indicado no §2. Encaminhar o documento e o mestre integral à autoria prática. Não produzir uma arquitetura paralela.

Se a prática revelar lacuna legítima, identificar passagem, impacto e menor intervenção suficiente; devolver à autoria competente antes de alterar silenciosamente um mestre ou contrato aprovado. Alterações substantivas requerem autorização e conferência dos dependentes.

Nesta formalização, preservaram-se as decisões da discussão anterior. As precisões sobre capacidades canônicas, quantificação restrita, vazio, níveis de pertinência, validade dos diagramas, contagem de subconjuntos sem indução e distinção entre distribuições e conjuntos identificados explicitam condições de rigor, sem alterar o percurso. A investigação bibliográfica permanece preliminar. Não se realizou nova auditoria integral dos mestres anteriores, nova validação editorial ou aprovação antecipada de atividades.

## 26. Sincronização com o Texto Teórico definitivo e orientação à autoria prática

### 26.1. Revisão de referência e alcance

**Texto Mestre Teórico:** Texto_Teorico_Topico_1.3_Teoria_dos_Conjuntos_V5.0.md  
**Aprovação e congelamento:** 01/01/2027.  
**Commit de aprovação:** 79572e4a1a255e102354798a51cd0bd4cbdcb911.  
**Blob Git:** 3543be8f4030f43f78b82acd6f1c56b537d03925.  
**Cópia permanente:** [Texto Mestre Teórico aprovado](https://github.com/AlanzitoGameplays/plano_estudo_matematico/blob/79572e4a1a255e102354798a51cd0bd4cbdcb911/macroestruturas/v5.0/macroestrutura_01/topico_1-3/fontes/Texto_Teorico_Topico_1.3_Teoria_dos_Conjuntos_V5.0.md).

A correspondência confirma o cumprimento das quatro Partes e dos resultados contratados. Não se identifica lacuna arquitetônica que exija reabrir a teoria antes da autoria prática. Permanecem o Tópico integrado sem Blocos, os cinco movimentos práticos, os contratos de entrada e saída, as fronteiras e os graus de compromisso. Os aprofundamentos opcionais efetivamente realizados passam a integrar o repertório disponível, sem transformar todos eles em requisitos autônomos de saída. A autoria prática não precisa repetir cada exemplo nem espelhar a subdivisão da teoria.

O aceite do mestre possui registro próprio em VERSOES.md no commit de aprovação, com conferências matemáticas, notacionais e finitas complementares. A presente sincronização identifica correspondências e refina o contrato de transferência; não executa novamente aqueles testes, não certifica reconsulta integral das fontes e não valida conversão MathML, figuras materializadas, edição ou aprendizagem. O mestre congelado permanece protegido.

### 26.2. Mapa de correspondência com a teoria efetiva

Os intervalos abaixo referem-se ao blob indicado no §26.1, com numeração de linhas do Markdown, não do PDF. O título ou a descrição do desenvolvimento permite localizá-lo independentemente da renderização. Cada linha indica recursos efetivamente disponíveis, não uma quota de atividades.

| Compromisso arquitetônico | Passagem no mestre aprovado | Conhecimento efetivamente construído |
|---|---|---|
| §10.1 — constituição | I, “O que sobra depois de uma pergunta”, 10–36 | Seleções sucessivas, cartões versus valores, conjunto versus lista ou sequência, ordem e repetição. |
| §10.2 — compreensão | I, “Três maneiras de apresentar uma seleção”, 38–66 | Extensão, compreensão restrita, condição versus afirmação universal, mudança de domínio, reticências e universo local. |
| §10.3 — vazio | I, “Uma seleção sem testemunhas”, 68–85 | Ausência de elementos versus desconhecimento; quantificação restrita e vacuidade em domínio ambiente não vazio. |
| §10.3 — níveis | I, “Quando a seleção inteira ocupa um lugar”, 87–113 | Conjunto de escolhas, elementos diretos, singleton e três níveis envolvendo o vazio. |
| §11.1 — inclusão e refutação | II, “A procura de uma exceção”, 117–155 | Objeto arbitrário, pertinência hipotética, testemunha de não inclusão, inclusão do vazio. |
| §11.2 — pertinência versus inclusão | II, 157–174 | As quatro combinações entre pertinência e inclusão de um conjunto; critério do singleton e mudança de nível. |
| §11.3 — propriedades | II, 176–188 e 210–218 | Reflexividade, transitividade, informação insuficiente, inclusão própria, testemunha exclusiva e convenções notacionais. |
| §11.4 — igualdade | II, 190–208 | Extensionalidade, unicidade do vazio, dupla inclusão e testemunha de desigualdade. |
| §§11.4–11.5 — demonstração | II, “Descobrir a prova que falta”, 220–248 | Igualdade entre ímpares e somas de consecutivos, construção da volta e cadeia de equivalências para inteiros. |
| §11.5 — condições | II, 250–263 | Inclusão como implicação no domínio, igualdade como bicondicional, necessidade e suficiência, equivalência não necessariamente tautológica. |
| §12.1 — operações | III, 267–304 | União, interseção, diferença, diferença simétrica e complementar; mudar o universo mantendo o conjunto versus aplicar novamente uma condição. |
| §12.2 — tabela de pertinência | III, 306–325 | Quatro perfis, prova exaustiva de identidade para diferença simétrica, perfis possíveis versus realizados. |
| §12.2 — diagramas | III, 327–346 | Venn, Euler, localização dos objetos, ocupação, inclusão própria, conjunto como elemento e disjunção. |
| §§12.1 e 12.3 — composição | III, 348–368 e 459–470 | Não associatividade da diferença; identidade de cortes sucessivos; transformação da diferença composta. |
| §12.3 — identidades | III, 370–457 | Comutatividade, associatividade, idempotência, absorção, duas distributividades, leis do vazio/universo, complementação e De Morgan; pertinência arbitrária e casos. |
| §12.4 — caracterizações | III, 472–505 | Complementação inverte inclusão; inclusão por interseção, união ou diferença; igualdade por diferença simétrica vazia. |
| §12.5 — decomposição | III, 507–535 | Cobertura, disjunção duas a duas versus interseção total vazia; três regiões da união; quatro e oito perfis. |
| §12.6 — famílias finitas | III, 537–556 | União existencial e interseção universal, índices, família não vazia com conjuntos repetidos ou vazios, caso de um índice. |
| §13.1 — conjunto das partes | IV, 560–601 | Todos os subconjuntos, oito escolhas organizadas por inclusão, vazio como elemento, iteração do conjunto das partes. |
| §13.2 — propriedades | IV, 603–634 | Inclusão preservada e refletida pelo conjunto das partes; identidade da interseção, inclusive caso disjunto. |
| §13.2 — conjectura da união | IV, 636–664 | Contraexemplo, inclusão sempre válida e igualdade exatamente quando os conjuntos são comparáveis por inclusão; duas provas da necessidade. |
| §§13.3 e 13.6 — cardinalidade | IV, 666–681 | Contagem sem repetição, inclusão própria finita, conjuntos finitos e infinitos, argumento do sucessor para inteiros positivos. |
| §13.4 — quantidade de subconjuntos | IV, 683–704 | Decisões binárias, recuperação do registro de escolhas, duplicação, cobertura e injetividade informal da correspondência; caso zero. |
| §13.5 — contagem por decomposição | IV, 706–734 | Aditividade disjunta, cardinalidade de união, limites e realização de todas as sobreposições de 1 a 6 para tamanhos 6 e 7 em universo de 12. |
| §13.5 — aplicação externa | IV, “Escolher o que retirar”, 736–758 | Etiquetas de duas casas sobre quatro símbolos, exclusão do 3 e exigência de 2; duas contagens de cinco etiquetas, identidade de diferença relativa; adaptação OBMEP. |
| §§14.1–14.2 — reconstrução | IV, 760–854 | Relatório dos três filtros; derivação de todas as regiões, união e exterior; exatamente dez registros passam em um ou dois filtros. |
| §14.3 — necessidade e suficiência | IV, 856–906 | Três distribuições admissíveis, construção por atribuição de registros numerados e verificação de todas as restrições. |
| §14.4 — informação | IV, 908–924 | Quantidades suficientes ou redundantes, pergunta binária parcialmente informativa, distribuição versus identidade dos registros. |
| §14.5 — perfis | IV, 926–948 | Perfis como subconjuntos dos nomes dos testes, perfis ocupados, impossibilidade de separar por operações e recíproca. |
| §22 — fechamento | IV, 950–956 | Integração das três capacidades, independência da quantidade em relação aos objetos e transição de número a numeral em 2.1. |

A correspondência é de conteúdo e função, não de semelhança verbal. Por exemplo, a aditividade de coleções disjuntas é construída na Parte IV, enquanto a cobertura e a disjunção que a fundamentam estão na Parte III. A resolução de um problema de contagem pode mobilizar ambas as Partes.

### 26.3. Escolhas autorais e resultados adicionais disponíveis

| Desenvolvimento efetivo | Consequência para a prática |
|---|---|
| Cartões físicos e valores escritos; mudança de universo mantendo o conjunto (28–36, 296–304) | Investigar identidade dos objetos, contagem de distintos e diferença entre redefinir um conjunto e mudar somente o universo; não repetir apenas a mesa de doze cartões. |
| Quatro combinações de pertinência e inclusão; singleton (157–174) | Construir ou refutar relações com níveis diversos; não usar as chaves como heurística mecânica de classificação. |
| Informação incompleta sobre inclusão (188) e dupla inclusão por consecutivos (220–232) | Distinguir uma relação garantida de uma relação apenas compatível; mobilizar prova e construção em objetos novos, sem reapresentar a soma de consecutivos como descoberta inédita. |
| Diferença simétrica como união menos interseção (317–323); cortes compostos (348–368, 459–470) | Trabalhar agrupamentos e equivalência de expressões por pertinência, tabelas ou testemunhas; variar estrutura, não só os elementos das listas. |
| Inclusão pela inversão dos complementares (472–478) | Selecionar o critério adequado de comparação, com universo comum explicitado; pode ser mobilizado sem redemonstrar a teoria inteira. |
| Disjunção duas a duas versus interseção total vazia (523–525) | Diagnosticar decomposições que não autorizam soma direta; exigir contraexemplos que respeitem todas as hipóteses. |
| Família indexada com resultados repetidos (537–554) | Separar o número de índices que satisfazem um critério do número de conjuntos distintos; controlar quantificação sobre índices sem antecipar teoria de funções. |
| Conjunto das partes: igualdade na união exatamente para conjuntos comparáveis (636–664) | Resultado já demonstrado, inclusive duas vias de necessidade. Utilizá-lo em novas caracterizações, diagnósticos ou construções; não tratá-lo como conjectura inédita. |
| Sobreposições admissíveis de 1 a 6 em universo de 12 (734) | Disponibiliza o mecanismo de limite e realização para dois conjuntos. Novas tarefas podem variar hipóteses, investigar suficiência ou exigir construção; simples troca numérica é fluência, não transferência. |
| Etiquetas de duas casas, cinco admissíveis (736–758) | Explorar contagem por complemento e sobreposição em outras seleções; o problema original adaptado e sua solução já estão na teoria. |
| Três filtros: dez registros em exatamente um ou dois; pergunta binária desigual (854, 922) | Investigar invariância de quantidades e poder informativo de perguntas sem antecipar teoria da informação; separar dado redundante, informação parcial e determinação completa. |
| Perfis iguais e impossibilidade de separação por operações, com recíproca (926–948) | A impossibilidade já é conhecimento disponível. Uma transferência pode exigir caracterizar seleções realizáveis, construir expressões ou escolher informação nova; não reproduzir a prova da primeira operação que separaria. |

Em particular, o mestre demonstrou, além das propriedades centrais de conjunto das partes, a caracterização

$
\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B)
\iff A\subseteq B\lor B\subseteq A.
$

Esse aprofundamento, originalmente opcional, está disponível para mobilização. A inclusão sempre válida e a condição necessária e suficiente não devem ser confundidas. A prática pode requerer reconstrução ou aplicação dessa prova, mas não precisa transformar todos os resultados adicionais em exercícios independentes.

Os dois cortes compostos ilustram outra decisão autoral:

$
(A\setminus B)\setminus C=A\setminus(B\cup C),
\qquad
A\setminus(B\setminus C)=(A\setminus B)\cup(A\cap C).
$

Ambas as identidades estão estabelecidas. A prova de equivalência de pertinência e o controle de agrupamento são as competências transferíveis, não a memorização dessas expressões.

### 26.4. Refinamento dos cinco movimentos práticos

| Movimento aprovado | Trabalho à luz do mestre efetivo | Evidência de aprendizagem |
|---|---|---|
| I — Constituir, interpretar e representar conjuntos | Variação de domínio, representação e identidade de objetos; construção de descrições precisas; contraste de níveis, vazio e singleton. | Produzir conjuntos sob condições e interpretar cada símbolo no nível correto; distinguir ausência, desconhecimento e descrição insuficiente. |
| II — Comparar, caracterizar e demonstrar relações | Inclusão e igualdade sob hipóteses diversas; contraexemplo admissível, condições suficientes, dupla inclusão e inclusão própria. Variar exemplos em relação à mesa e aos consecutivos. | Demonstrar o que é garantido e construir configurações que refutam o que não é; não pressupor existência de elemento arbitrário. |
| III — Operar, transformar e justificar | Fluência com agrupamento e universo; tabelas e diagramas quando pertinentes; identidades válidas ou falsas, equivalências e reparação; famílias indexadas e decomposições. | Escolher a via de prova, demonstrar generalidade ou produzir contraexemplo; justificar cobertura e disjunção, não só colorir uma região. |
| IV — Construir subconjuntos e investigar cardinalidades | Seleções restritas, propriedades do conjunto das partes, contagem por decisões e regiões, limites finitos e construções. Explorar resultados adicionais sem importar combinatória formal. | Contar sem omissão/repetição, distinguir níveis, demonstrar condições de existência e realizar limites anunciados. |
| V — Reconstruir, investigar e generalizar | Problemas com relações, operações ou dados parciais; caracterização, existência, unicidade, indeterminação, limites de informação e construção em estruturas novas. | Decidir representação e método, demonstrar necessidade e suficiência, fornecer testemunhas ou configurações e justificar o alcance exato da informação. |

Preservar maior concentração qualitativa nos movimentos II–IV e maior autonomia no V. Não impor as 50 e 43 questões anteriores, quotas por movimento ou quantidade de diagramas. Distinguir fluência, integração e transferência pelo trabalho efetivamente exigido, não por dificuldade aritmética ou mudança superficial de contexto. A retirada de apoio reduz passos, pistas e representações prontas, nunca dados necessários.

No gabarito, aceitar vias alternativas válidas; distinguir uma enumeração particular de uma prova geral, uma condição necessária de uma suficiente e uma construção de uma caracterização completa. Uma conclusão universal exige cobertura de todos os perfis admissíveis ou argumento por objeto arbitrário. Uma afirmação de indeterminação exige configurações distintas que satisfaçam todos os dados e discordem precisamente na grandeza ou relação perguntada.

### 26.5. Investigação integradora, transferência e contrato negativo

A teoria estabeleceu e construiu explicitamente as três distribuições do §14.3. Para os dados de 14 registros, tamanhos 10, 8 e 7 e interseções binárias 6, 5 e 4, estão disponíveis:

- as oito cardinalidades regionais como funções de $t=|A\cap B\cap C|$;
- possibilidade exatamente para $t\in\{2,3,4\}$, com atribuição explícita de registros distintos e conferência das seis restrições;
- união de cardinalidade $10+t$, exterior de cardinalidade $4-t$ e exatamente dez registros em um ou dois filtros;
- determinação de todas as cardinalidades conhecendo $t$, a cardinalidade da união ou a do exterior; a quantidade constante de dez registros em um ou dois filtros é redundante;
- uma resposta à pergunta sobre existência de registro exterior: “não” determina $t=4$, “sim” mantém $t=2$ ou $t=3$;
- a troca de dois registros em regiões distintas como demonstração de que a distribuição não identifica os elementos;
- correspondência entre os oito perfis possíveis e $\mathcal P(\{\alpha,\beta,\gamma\})$, com nomes distintos dos critérios, mesmo quando seus conjuntos coincidam;
- impossibilidade de distinguir registros com o mesmo perfil usando expressões finitas construídas apenas dos filtros e operações no universo fixo; perfis distintos são distinguidos por algum filtro.

Esses resultados são conhecimentos disponíveis, não problemas novos a ocultar. Uma retomada próxima pode servir para consolidar a reconstrução e a prova de suficiência. No movimento V, preservar pelo menos uma investigação estruturalmente diferente da reconstrução dos três filtros e das consultas fixas já desenvolvidas em 1.1–1.2.

Possibilidades de autoria, não atividades aprovadas:

- Reconstruir pares de conjuntos a partir de resultados de operações (por exemplo, união, interseção e diferença), investigar condições de compatibilidade e se a reconstrução é única. O autor deve demonstrar necessidade, construção e unicidade ou fornecer duas realizações quando não houver determinação.
- Investigar seleções que podem ser expressas a partir de critérios já fornecidos. Para uma família finita não vazia de critérios num universo fixo, a união das regiões completas correspondentes a perfis escolhidos fornece uma construção quando cada perfil realizado é aceito por inteiro ou rejeitado por inteiro. A impossibilidade de separar perfis iguais vem da teoria; a construção de uma expressão para uma seleção admissível pode ser trabalho novo. Caso nenhuma região seja escolhida, o vazio pode ser obtido como $A\setminus A$ de um critério disponível. Essa via é uma orientação de autoria/gabarito, não uma fórmula a antecipar no enunciado. Não exigir classificação sistemática de álgebras booleanas, funções booleanas, relações de equivalência ou contagem de todas as expressões.
- Investigar famílias de subconjuntos com exigências sobre elementos, comparabilidade ou operações, escolhendo representações e demonstrando que nenhuma seleção admissível foi omitida. Evitar exigir coeficientes binomiais ou técnicas combinatórias futuras.

As escolhas definitivas dependerão da investigação do corpus e da resolução independente. Não converter sugestões em exercícios obrigatórios. O foco é a autonomia matemática, e não antecipar o currículo de 9.1–9.6.

Recursos auxiliares legítimos: paridade e múltiplos de 4 com justificativa local (127–129, 220–248); propriedades elementares da ordem de inteiros (248, 679); contagem de objetos distintos, concatenação disjunta e duplicação de escolhas em lista finita (668–734); aritmética inteira e transformações literais simples (797–834). A teoria admite a formação do conjunto das partes (564–570); não demonstra axiomas de existência conjuntista. As famílias são finitas, com pelo menos um índice. Não pressupor indução formal, produto cartesiano, função, bijeção formal, intervalos reais, estruturas de ordem, partições gerais, inclusão-exclusão sistemática ou cardinalidade infinita.

### 26.6. Representações efetivas e controle da fidelidade

O mestre utiliza tabelas e especificações textuais suficientemente determinadas. As seguintes passagens são referências concretas para a autoria prática e posterior edição, não um catálogo de componentes homologados:

| Passagem | Representação e função |
|---|---|
| 95–113 | Coleção de escolhas e tabela de elementos diretos; distinção de níveis e vazio. |
| 161–166 | Quatro combinações entre pertinência e inclusão. |
| 310–315 | Tabela completa de perfis de dois conjuntos e operações. |
| 329–346 | Especificações de Venn e Euler para a mesa; ocupação e inclusão própria; conjunto como objeto versus região. |
| 574–587 | Oito subconjuntos em quatro andares, 12 ligações por adição de uma peça; tabela suficiente para materialização. |
| 687–704 | Duplicação de escolhas por presença/ausência do novo elemento. |
| 712–718 | Regiões disjuntas da união e contagem. |
| 744–756 | Grade de etiquetas de duas casas e duas decomposições de contagem. |
| 841–866 | Tabela das oito regiões, instrução de diagrama triplo e três distribuições. |
| 876–898 | Atribuição de registros às regiões e conferência das cardinalidades. |
| 912–916, 930–948 | Informação determinada, perfis e ocupação; limite de distinção. |

Distinguir rótulo de região vazia, como $\varnothing$ sob convenção explícita, de objeto rotulado $\varnothing$ pertencente a uma coleção. A ausência de rótulo num diagrama de dados incompletos não implica cardinalidade zero. No diagrama de subconjuntos, cada uma das 12 ligações une escolhas que diferem por uma adição; cruzamentos não são novos vértices. Para o diagrama dos três filtros, o mestre especifica $A$ acima, $B$ abaixo à esquerda e $C$ abaixo à direita (852); preservar a correspondência entre rótulo, perfil e região, independentemente do arranjo gráfico autorizado.

Na prática, oferecer tabela ou figura quando a leitura for a competência avaliada e solicitar construção ou escolha quando a representação constituir o trabalho matemático. Não antecipar por marca, legenda, ordenação, destaque ou descrição acessível a região, a testemunha ou a decomposição que o estudante deverá descobrir. O conteúdo matemático deve ser recuperável no PDF estático; recursos interativos são opções posteriores. Não criar “Visual para HTML” obrigatório, nem promover componentes ou editar derivados nesta sincronização.

### 26.7. Bibliografia efetiva e pacote de transferência

O mestre declara onze referências (958–975). As cinco do núcleo de conjuntos e demonstrações são Hammack (cap. 1 e cap. 8), Rosen (§§2.1–2.2), Iezzi e Murakami (cap. II), Levin (§1.5) e OpenStax Contemporary Mathematics (§1.3). As demais são Baldin e Silva (resolução de problemas da OBMEP), Fomin/Genkin/Itenberg (separação de escolhas), Zeitz (contagem de subconjuntos), Pólya (reexame de solução), Lakatos (refutação) e Nelsen (pensamento visual).

A adaptação declarada em 736–758 e 970 provém da questão 16 da primeira fase da OBMEP 2012, nível 2, por meio de Baldin e Silva, Resolução de problemas na sala de aula, vol. 1, §2.6, pp. 42–43. O mestre altera o universo para etiquetas de duas casas com quatro símbolos, permitindo zero inicial, e pede identificação e contagem. A prática deverá investigar fontes próprias, resolver novamente toda adaptação e registrar mudanças e proveniência. Não atribuir ao corpus o problema dos três filtros sem fonte específica estabelecida. A presença das onze referências é evidência textual de contribuições declaradas, não certificação independente de acesso às cópias ou fidelidade de cada recorte. Manter as vias de acesso do §20, inclusive Drive quando o GitHub oferecer apenas apontadores LFS. Não impor quotas de fontes.

**Pacote de transferência:** esta revisão 2 da arquitetura e o Texto Mestre Teórico integral na revisão do §26.1, juntamente com as autoridades comuns vigentes. Não se necessita de documento paralelo. O projeto prático pode refinar atividades e elaborar o Prompt-Mestre prático único. Nenhuma questão, quantidade, resolução ou edição é aprovada antecipadamente. Eventual lacuna real deve retornar à autoria competente com passagem, impacto e intervenção mínima identificados, preservando o mestre congelado até decisão autorizada.

### 26.8. Encerramento da produção teórica da Macroestrutura 1

A Macroestrutura 1 possui os três mestres teóricos definitivos e as respectivas arquiteturas de transferência preservadas. As revisões dos dois primeiros Tópicos estão identificadas no §2; a de 1.3, no §26.1. A continuidade está efetivamente construída: afirmações e condições (1.1), razões e caracterizações (1.2), coleções, operações e estruturas (1.3). O último desenvolvimento teórico prepara a distinção entre quantidade, objeto contado e numeral, sem antecipar o estudo de sistemas de numeração de 2.1.

**Parecer:** correspondência matemática estabelecida, escolhas autorais registradas, contratos preservados e refinamentos práticos identificados. A arquitetura de 1.3 está apta à transferência, e a produção teórica da Macroestrutura 1 encontra-se encerrada no escopo dos mestres aprovados e sincronizações arquitetônicas. Esse marco não aprova a prática ainda inexistente de 1.3, não congela sua edição e não certifica aprendizagem efetiva. Não criar avaliação independente ou nova etapa administrativa obrigatória para encerrar a Macroestrutura.

---

**Princípio de unidade:** a linguagem construída em 1.1 permite formular condições; a demonstração construída em 1.2 permite estabelecer relações legítimas; a Teoria dos Conjuntos em 1.3 permite transformar essas condições e relações em estruturas matemáticas investigáveis. O encerramento da Macroestrutura 1 deverá disponibilizar essas capacidades como instrumentos permanentes para a formação matemática posterior.
