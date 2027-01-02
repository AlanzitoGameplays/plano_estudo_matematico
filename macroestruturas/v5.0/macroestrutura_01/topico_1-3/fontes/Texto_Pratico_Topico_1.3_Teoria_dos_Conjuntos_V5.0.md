# 1.3 — Teoria dos Conjuntos

*Plano de Estudo Matemático V5.0 — Programa de Formação Matemática Fundamental*  
*Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático*

**Texto Mestre Prático · Definitivo e congelado · Aprovado em 1 de janeiro de 2027**

## Exercícios

Antes de consultar uma resolução, registre sua tentativa. Se um exemplo contrariar sua previsão, indique exatamente o que ele derruba. Ao retomar a questão, procure reconstruir a passagem decisiva sem olhar o gabarito.

Use a lógica clássica e domínios gerais não vazios. Uma seleção pode ser vazia. Os conjuntos de uma mesma operação estão em um universo comum, salvo indicação explícita. O complementar $A^c$ é tomado no universo em uso. Em listas de peças ou de registros identificados por letras, letras diferentes designam objetos distintos. Números e conjuntos de números são tratados como objetos distintos.

Leia “ou” no sentido inclusivo, salvo indicação contrária. Nas enumerações de inteiros consecutivos inclua os extremos. V e F indicam verdadeiro e falso. Justifique suas decisões. Quando não se pede um método específico, escolha o caminho e a representação que melhor sustentem a resposta.

### I — Constituir, interpretar e representar conjuntos

#### 1. Quatro visitas

Uma câmera registrou, em ordem, as aves $p,q,p,r$. As letras identificam indivíduos. As aves $p$ e $r$ têm anilha azul e $q$ tem anilha branca.

**a)** Escreva a sequência de cores, o conjunto de aves visitantes, o conjunto de cores observadas e o conjunto das posições em que apareceu azul.

**b)** Uma segunda sequência de quatro visitas conserva esses três conjuntos. A primeira ave e o número de visitas de $p$ ficam determinados pelos três conjuntos? Justifique. O que se perderia se a câmera guardasse apenas o conjunto de cores?

#### 2. Uma condição em três registros

Seja $D$ o conjunto dos inteiros de $-5$ a $6$, inclusive. Apresente por compreensão e por extensão os inteiros de $D$ que são ímpares e cujo dobro é menor que $5$.

Traduza $\{x\in D:x+2\ge 0\text{ e }x<3\}$ em palavras e enumere seus elementos. Um leitor diz que a segunda escrita afirma que todo inteiro de $D$ satisfaz as duas exigências. Examine a leitura.

#### 3. Dois modos de obter a mesma seleção

Em $D=\{0,1,2,3,4,5,6\}$, descreva $\{2,4,6\}$ por compreensão de dois modos, sem listar os valores na condição. Use em um deles a paridade e, no outro, a possibilidade de escrever o número como soma de dois inteiros positivos iguais.

As descrições que você escolheu continuam equivalentes em todos os inteiros? Se continuam, altere uma delas para que coincidam em $D$ e divirjam fora dele.

#### 4. Ampliação do acervo

Um arquivo começou com as peças numeradas de 1 a 6. O catálogo $A$ reuniu os números de identificação que eram múltiplos de 3. Foram incorporadas as peças 7, 8 e 9.

**a)** Registre o conteúdo do catálogo se ele for conservado e se for refeito segundo a regra. Em cada caso, liste os números de peças do acervo ampliado que ficam de fora.

**b)** Dê uma condição necessária e suficiente para que, em qualquer ampliação desse tipo, refazer o catálogo preserve seu conteúdo.

#### 5. O campo sem resposta

Cada uma de cinco amostras numeradas de 1 a 5 tem uma massa inteira positiva em gramas. A tabela registra o que se sabe. O sinal $?$ indica uma leitura perdida.

| Amostra | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Massa | 6 | 8 | 6 | $?$ | 9 |

**a)** Determine todos os conjuntos possíveis de números de amostras com massa 7. E com massa zero? As duas seleções podem coincidir?

**b)** Seja $Z$ a seleção por massa zero. Avalie “toda amostra de $Z$ tem número par” e “alguma amostra de $Z$ tem número par”. Explicite em cada caso a condição sobre o domínio das cinco amostras.

#### 6. O que ocupa um lugar

Uma caixa é representada por um retângulo. Cada ponto dentro dele representa um elemento direto da coleção $F$. Há quatro pontos com rótulos

$$
\varnothing,\qquad \{\varnothing\},\qquad \{a\},\qquad \{a,\varnothing\}.
$$

Aqui $a$ é uma peça, distinta dos conjuntos. Escreva $F$ por extensão. Quais dos objetos $a$, $\varnothing$, $\{\varnothing\}$ e $\{\{\varnothing\}\}$ pertencem a $F$? Quais elementos de $F$ contêm $\varnothing$?

Retire o ponto de rótulo $\varnothing$. A coleção fica vazia? O vazio ainda aparece como elemento de algum dos objetos guardados?

#### 7. Uma descrição incompleta

Em $D=\{1,2,\ldots,9\}$, uma pessoa anotou “$S$ contém 1, 3 e 5, e todos os seus elementos são ímpares de $D$”. Outra substituiu a anotação por $S=\{1,3,5,\ldots\}$.

Determine todas as possibilidades autorizadas pela primeira anotação. As reticências, sem uma regra declarada, resolvem a dúvida? Acrescente uma condição que determine $S=\{1,3,5,9\}$ sem enumerar novamente seus elementos.

### II — Comparar, caracterizar e demonstrar relações

#### 8. Um elemento, uma condição

Decida, com justificativa, se cada passagem é válida para quaisquer objetos $a$ e conjuntos $B$.

$$
a\in B\ \Longrightarrow\ \{a\}\subseteq B,\qquad
\{a\}\subseteq B\ \Longrightarrow\ a\in B,\qquad
\{a\}\in B\ \Longrightarrow\ a\in B.
$$

Para as passagens válidas, escreva o resultado correspondente quando $a=\varnothing$. Compare com a afirmação $\varnothing\subseteq B$.

#### 9. Duas perguntas independentes

Fixe $X=\{a,b\}$, com $a,b$ peças distintas. Construa, usando apenas $a,b,X$ como possíveis elementos de $Y$, um $Y$ para cada combinação de respostas a “$X\in Y$?” e “$X\subseteq Y$?”. Em cada combinação, use o menor número possível de elementos. Justifique os mínimos.

#### 10. Uma prova a completar

No domínio dos inteiros, $A$ reúne os múltiplos de 6 e $B$ os múltiplos de 3. Complete o argumento e explique a função de cada lacuna.

> Seja $x$ um inteiro arbitrário. Suponha que $\square$. Existe um inteiro $k$ tal que $\square$. Logo $x=3(\square)$. Como $\square$, segue que $x\in B$.

Qual relação foi provada? Decida se é própria. Formule a negação de $B\subseteq A$ com um quantificador e verifique-a. Expresse a conclusão em termos de necessidade e suficiência.

#### 11. Um encadeamento

Sabe-se que $A\subseteq B$, $B\subsetneq C$ e $C\subseteq D$.

**a)** Mostre, seguindo o percurso de um elemento arbitrário, que $A\subseteq D$. Encontre nas hipóteses uma garantia de que a inclusão é própria. A prova depende de $A$ ser não vazio?

**b)** Se acrescentarmos $D\subseteq A$, haverá configuração compatível? E se substituirmos, nas hipóteses iniciais, $B\subsetneq C$ por $B\subseteq C$ e mantivermos $D\subseteq A$? Descreva todas as soluções neste último caso.

#### 12. O domínio decide

Em $D=\{-3,-2,-1,0,1,2,3\}$, considere $P(x)$ dado por $x^2=4$ e $Q(x)$ dado por “$x$ é par e não nulo”. Compare os conjuntos definidos pelas duas condições. Repita após acrescentar 4 a $D$. Em cada domínio, indique quais implicações valem para todo elemento.

A conclusão no primeiro domínio permite afirmar que $p\leftrightarrow q$ é tautologia para letras proposicionais independentes? Justifique.

#### 13. Qual é o conjunto das diferenças?

Seja $D$ o domínio dos inteiros. Defina

$$
A=\{x\in D:\text{existem inteiros positivos }u,v\text{ com }x=3u-3v\},
\qquad B=\{x\in D:x\text{ é múltiplo de }3\}.
$$

Uma solução termina assim.

> Se $x\in A$, então $x=3(u-v)$, portanto $x\in B$. Logo $A=B$.

Avalie a solução. Resolva a questão da igualdade por dupla inclusão ou apresente uma testemunha de desigualdade. Verifique o papel da exigência de positividade.

#### 14. O desenho e as testemunhas

Um diagrama de Euler tem um retângulo $U$, dois círculos $B,C$ que se cruzam em dois pontos e um contorno $A$ inteiramente na parte comum. O interior de cada contorno indica pertinência ao conjunto correspondente. Não há elementos nas linhas. Dois pontos estão marcados, $p$ dentro de $A$ e $q$ dentro de $B$ e fora de $C$. Pode haver outros pontos. Área e espaço livre nada dizem sobre ocupação.

Decida, para cada relação, se é obrigatória, impossível ou apenas possível.

$$
A\subsetneq B,\quad B\subseteq C,\quad C\subseteq B,\quad A=C.
$$

Desenhe duas realizações completas com os mesmos três objetos $p,q,r$ de modo que cada relação apenas possível valha numa delas e falhe na outra. Marque todos os objetos em cada desenho.

#### 15. O que dois relatórios permitem concluir

Dois relatórios garantem $A\subsetneq B$ e $A\subsetneq C$, com $A$ não vazio. Investigue quais das quatro situações são possíveis entre $B$ e $C$ — igualdade, inclusão própria em um sentido, inclusão própria no outro ou nenhuma inclusão. Para cada situação possível, construa um exemplo e determine o menor tamanho de um universo que a realize.

#### 16. Uma inferência sob exame

Admitindo $A\subseteq B$ e $C\nsubseteq B$, examine os dois argumentos.

**a)** “Como $C$ não está contido em $B$, nenhum elemento de $C$ está em $B$. Logo $C\nsubseteq A$.”

**b)** “Se $C\subseteq A$, então $C\subseteq B$. Logo $C\nsubseteq A$.”

Localize a primeira passagem injustificada, se houver. Apresente uma prova por testemunha da conclusão comum e investigue se as hipóteses também decidem $A\subseteq C$.

### III — Operar, transformar e justificar

#### 17. Três seleções no mesmo universo

Em $U=\{0,1,\ldots,9\}$, seja $A$ o conjunto dos pares, $B$ o dos múltiplos de 3 e $C$ o dos números maiores que 4.

**a)** Liste $A,B,C$ e determine $A\cup B$, $A\cap B$, $A\setminus B$, $B\setminus A$, $A\triangle B$ e $C^c$.

**b)** Calcule $(A\cup B)\cap C$, $A\cup(B\cap C)$ e $(A\triangle B)\setminus C$. Descreva cada resultado por uma condição verbal e indique uma testemunha da diferença entre os dois primeiros, se existir.

#### 18. Qual universo?

Sejam $U=\{a,b,c,d\}$, $V=\{b,c,d,e\}$, $A=\{b,c\}$ e $B=\{b,c,d\}$.

**a)** Calcule $U\setminus A$, $U\setminus B$ e $V\setminus B$. O que acontece ao tentar concluir $V\setminus B\subseteq U\setminus A$ a partir de $A\subseteq B$?

**b)** Para $A\subseteq U$ e $B\subseteq V$ quaisquer com $A\subseteq B$, determine a condição exata sobre os elementos de $V$ exteriores a $U$ que torna válida a inclusão proposta. Prove.

#### 19. Uma tabela para dois cálculos

Para conjuntos $A,B,C$ de um mesmo universo, defina

$$
L=A\cap(B\triangle C),\qquad R=(A\cap B)\triangle(A\cap C).
$$

Complete a tabela com V para pertinência e F para não pertinência de um elemento $x$. Acrescente todas as linhas que faltam e decida se $L=R$ sempre.

| $A$ | $B$ | $C$ | $B\triangle C$ | $L$ | $A\cap B$ | $A\cap C$ | $R$ |
|---|---|---|---|---|---|---|---|
| V | V | V | F | ? | ? | ? | ? |
| V | V | F | ? | ? | ? | ? | ? |

Se $A=B$ e $C\subseteq B$, quais perfis iniciais ainda podem ocorrer? Dê uma única realização em que todos esses perfis ocorram.

#### 20. Ler uma região sem inventar dados

Um diagrama de Venn tem retângulo $U$, três contornos $A,B,C$ e as oito regiões usuais. Um perfil como VFV significa pertencer a $A$, não pertencer a $B$ e pertencer a $C$. Há marcas de objetos distintos $p$ em VVF, $q$ em FVV e $r$ em FFF. A região VVV está declarada vazia. Nos demais lugares a ausência de marca significa falta de informação. As áreas não indicam quantidades.

**a)** Desenhe o diagrama com os dados e assinale a parte correspondente a $(A\cup C)\setminus B$. Alguma marca garante que essa seleção seja não vazia? Dê duas realizações em $U=\{p,q,r,s\}$ que decidam a questão de modos diferentes.

**b)** Escreva uma expressão para a condição “se pertence a $B$, então pertence a $A$ ou a $C$”. Localize os perfis excluídos e decida se os dados iniciais garantem que a condição vale para todo elemento do universo.

#### 21. Duas ordens de corte

Compare $(A\setminus B)\setminus C$ e $A\setminus(B\setminus C)$ primeiro com $A=\{1,2,3\}$, $B=\{2,3\}$ e $C=\{1,3\}$. Depois determine, para conjuntos quaisquer, que elementos se ganham ou perdem ao passar da primeira escrita à segunda. Caracterize a igualdade.

#### 22. Reduzir sem mudar o teste

Simplifique as expressões no mesmo universo $U$, registrando as leis usadas. Dê uma leitura verbal do teste final de **c**.

**a)** $[(A\cup B)\cup A]\cap[A\cup(A\cap C)]$.

**b)** $[(A\cup B)^c\cup(A^c\cap B)]^c$.

**c)** $(A\cup B)\cap(A\cup C)\cap(A^c\cup\varnothing)$.

#### 23. Conjecturas sobre operações

Demonstre ou refute cada igualdade proposta para conjuntos quaisquer. Se uma igualdade falhar, apresente um contraexemplo com um elemento que distinga os lados. Depois troque apenas a operação mais externa do lado direito e demonstre a identidade corrigida.

**a)** $A\setminus(B\cap C)=(A\setminus B)\cap(A\setminus C)$.

**b)** $(A\triangle B)\triangle C=A\triangle(B\triangle C)$.

**c)** $(A\cup B)\setminus C=(A\setminus C)\triangle(B\setminus C)$.

#### 24. O que uma igualdade revela

Determine, em cada linha, uma condição necessária e suficiente que use apenas igualdade ou inclusão entre $A$ e $B$. Prove as duas direções.

**a)** $A\setminus B=B\setminus A$.

**b)** $A\triangle B=A\setminus B$.

**c)** $A\cup B=A\cap B$.

#### 25. Resultados que coincidem

Em cada linha, decida se os dados garantem $A=B$. Se faltarem razões, apresente um exemplo compatível com $A\ne B$ e identifique um elemento que os distinga.

**a)** $A\cup C=B\cup C$.

**b)** $A\cap C=B\cap C$.

**c)** As duas igualdades anteriores, para o mesmo $C$.

**d)** $A\triangle C=B\triangle C$.

#### 26. Uma fila de atendimento

Os pedidos de um dia podem ser urgentes ($A$), exigir tradução ($B$) ou exigir conferência ($C$). Um pedido pode atender a várias condições. Os urgentes vão à primeira equipe. Dos restantes, os que exigem tradução vão à segunda. A terceira recebe os demais que exigem conferência.

Escreva os conjuntos recebidos pelas equipes e prove que cada pedido de $A\cup B\cup C$ vai a exatamente uma delas. Se a prioridade das duas primeiras condições for trocada, mantendo cada equipe responsável pela mesma condição, determine exatamente quais pedidos mudam de equipe.

#### 27. Três arquivos sem registro comum

Uma equipe somou os tamanhos de três arquivos finitos $A,B,C$ para contar registros distintos. Justificou o procedimento por $A\cap B\cap C=\varnothing$.

Examine a justificativa. Construa um caso com essa interseção vazia em que $A,B$ compartilhem exatamente dois registros e cada um dos arquivos $A$ e $B$ compartilhe exatamente um registro com $C$. Qual é o menor tamanho possível da união sob essas exigências? Demonstre em que condição a soma simples dá o total correto para três arquivos finitos.

#### 28. As cinco leituras

Em $U=\{a,b,c,d\}$, cinco leituras deram, nessa ordem,

$$
A_1=\{a,c\},\quad A_2=\varnothing,\quad A_3=\{b,c\},\quad
A_4=\{c,a\},\quad A_5=\{c\}.
$$

Quantos índices existem, quantos conjuntos distintos aparecem e quantos elementos foram vistos ao menos uma vez? Liste os índices em que $c$ apareceu. Calcule a união e a interseção da família.

Se apenas $A_2$ puder ser substituído por um subconjunto de $U$, descreva todas as substituições que preservam a união e tornam a interseção igual a $\{c\}$.

#### 29. Uma regra com muitos índices

Sejam $A_1,\ldots,A_n$ subconjuntos de $U$, com $n\ge1$. Escreva com operações e índices a seleção dos elementos de $U$ que faltam em pelo menos um dos conjuntos, de duas maneiras, uma delas com um único complementar externo. Demonstre a equivalência traduzindo a pertinência por quantificadores. Faça o mesmo para os que faltam em todos. Quando $n=1$, o que ocorre? E quando $n>1$ e algum conjunto da família é vazio?

#### 30. Um conjunto a descobrir

Em $U=\{1,2,3,4,5,6\}$ procura-se $X\subseteq U$ tal que

$$
X\cap\{1,2,3\}=\{2\},\qquad X\cup\{3,4,5\}=\{2,3,4,5,6\}.
$$

Encontre todas as respostas. Uma anotação adicional diz que $X\triangle\{2,4\}$ tem exatamente dois elementos. O conjunto ficou determinado? O que ocorreria se acrescentássemos 1 ao lado direito da segunda igualdade inicial, mantendo os demais dados?

### IV — Construir subconjuntos e investigar cardinalidades

#### 31. Um vazio disponível para escolha

Seja $a$ uma peça e $E=\{a,\varnothing\}$. Escreva $\mathcal P(E)$ por extensão. Para cada objeto abaixo, diga se pertence a $E$, se pertence a $\mathcal P(E)$ e se é subconjunto de $\mathcal P(E)$.

$$
\varnothing,\quad \{a\},\quad\{\varnothing\},\quad\{\{a\}\},\quad E.
$$

Justifique as respostas reconstruindo o teste feito em cada coluna.

#### 32. Repetir a operação

Comece com $E_0=\varnothing$ e passe de cada conjunto ao seu conjunto das partes. Escreva $E_1,E_2,E_3$ por extensão, sem abreviar os elementos. Procure a primeira etapa em que $\{\{\varnothing\}\}$ aparece como elemento e a primeira em que aparece como subconjunto. Explique a diferença.

#### 33. Escolhas em andares

Para $T=\{a,b,c\}$, construa um diagrama com todos os subconjuntos de $T$. Ponha no andar $k$ as escolhas de tamanho $k$. Ligue uma escolha à do andar seguinte precisamente quando a segunda resulta de acrescentar uma peça. Cruzamentos não criam objetos.

Justifique que nada faltou e nada foi repetido. Registre todas as ligações. Quantos caminhos ascendentes do vazio até $T$ passam por $\{a\}$ ou por $\{b,c\}$, admitindo também a passagem pelos dois se possível?

#### 34. Uma mudança no regulamento

Um kit pode reunir qualquer subconjunto de $\{a,b,c,d,e,f\}$, desde que contenha $a$, exclua $f$, inclua exatamente um dos itens $b,c$ e, se contiver $d$, contenha $e$.

**a)** Liste todos os kits admitidos e explique como verificar a lista.

**b)** Qual passa a ser o total de kits permitidos se “exatamente um” for trocado por “pelo menos um”? Dentre todos os kits permitidos pela regra modificada, quantos também satisfazem a regra inversa “se contiver $e$, contenha $d$”?

#### 35. Escolhas entre dois limites

Dados $L,H\subseteq U$, com $H$ finito, considere todos os $X$ que satisfazem $L\subseteq X\subseteq H$.

Determine quando existe solução e quantas há em cada caso. Justifique a contagem explicando o efeito de tornar disponível um novo elemento opcional. Trate $L=H$ e $H=\varnothing$. Se houver oito soluções, fica determinado o conjunto dos elementos opcionais?

#### 36. Dois catálogos de escolhas

Um catálogo contém todas as escolhas de $A$ e outro todas as escolhas de $B$.

**a)** Se cada entrada do primeiro está no segundo e pelo menos uma entrada do segundo falta no primeiro, o que se conclui sobre $A,B$? Demonstre também a recíproca.

**b)** Se os catálogos têm só uma entrada comum, identifique-a e caracterize os pares $A,B$ possíveis. Justifique mesmo se um dos conjuntos for vazio.

**c)** Um terceiro catálogo reúne as entradas dos dois sem repetições. Se há uma escolha de $A\cup B$ que não aparece nele, sempre há uma com exatamente dois elementos que também falta? Demonstre ou refute.

#### 37. Quantidades iguais

No universo $U=\{1,2,3,4\}$, construa $A,B$ distintos com $|\mathcal P(A)|=|\mathcal P(B)|$. É possível, além disso, que $A\subseteq B$? Justifique para qualquer universo finito.

Um colega quer aplicar a mesma prova a todos os subconjuntos dos inteiros positivos. Sua razão é que cada inteiro positivo pode ser escrito com um número finito de algarismos. Localize a hipótese que precisa ser verificada. Mostre que os inteiros positivos não se esgotam numa lista finita, sem comparar tamanhos de infinitos.

#### 38. Uma contagem sob duas condições

Entre os subconjuntos de $E=\{a,b,c,d,e\}$, quantos contêm $a$ ou contêm simultaneamente $b,c$? O “ou” é inclusivo. Conte uma vez corrigindo uma sobreposição e outra vez por grupos disjuntos. Explique por que as contagens concordam.

Quantos subconjuntos não satisfazem nenhuma das condições?

#### 39. Um arquivo com reservas

Um arquivo $U$ contém 11 documentos distintos. Dois setores recebem acesso a conjuntos $A,B$ de tamanhos 6 e 5. Pelo menos dois documentos devem ficar fora dos dois setores, e pelo menos três devem ser acessíveis só ao primeiro.

Determine todos os valores possíveis de $|A\cap B|$, $|A\cup B|$ e $|A\triangle B|$, indicando quais ocorrem juntos. Prove que cada linha de sua resposta é realizável. Conhecer o tamanho da união identifica os documentos compartilhados?

#### 40. Uma soma de cada vez

Para cada subconjunto de cinco elementos de $\{1,2,\ldots,10\}$, registre a soma dos elementos. Determine o conjunto de valores registrados e sua cardinalidade. Exiba dois subconjuntos diferentes com o mesmo registro.

Agora escolha $k$ elementos distintos de $\{1,2,\ldots,n\}$, com $1\le k\le n$. Formule e prove uma regra que determine todas as somas possíveis. Você pode deixar os extremos como somas indicadas.

#### 41. Os nove números

Em $U=\{1,2,\ldots,9\}$ associe a cada número $d$ o conjunto $M_d$ dos seus múltiplos em $U$.

**a)** Liste os nove conjuntos. Investigue como decidir $M_d\subseteq M_e$ olhando apenas para $d,e$. Prove seu critério.

**b)** Qual é o maior número de conjuntos distintos dessa lista que se pode escolher de modo que, dados dois deles, um esteja contido no outro? E se a exigência for que, dados dois distintos, nenhum esteja contido no outro? Justifique os máximos.

### V — Reconstruir, investigar e generalizar

#### 42. O conteúdo de uma pasta

As entradas de uma pasta deveriam ser todos os subconjuntos de um conjunto desconhecido, sem omissões ou repetições. Um revisor verifica se a pasta contém o vazio e se o número de entradas distintas é uma potência de 2.

Examine estas duas pastas, com $a,b,c$ objetos distintos.

$$
F=\{\varnothing,\{a\},\{b\},\{a,b\}\},\qquad
G=\{\varnothing,\{a\},\{b\},\{c\}\}.
$$

O teste do revisor é suficiente? Substitua-o por um critério necessário e suficiente aplicável a qualquer coleção finita não vazia de conjuntos finitos. Aplique seu critério também à pasta $\{\varnothing\}$. Uma pasta correta pode ter duas origens diferentes?

#### 43. Dois vestígios

De dois conjuntos $A,B\subseteq U$ restam apenas os registros

$$
A\cup B=S,\qquad A\setminus B=D.
$$

Quando $S=\{a,b,c,d\}$ e $D=\{b,d\}$, recupere todas as possibilidades para o primeiro e o segundo conjuntos, distinguindo seus papéis.

Para dados $S,D\subseteq U$ quaisquer, caracterize a compatibilidade e descreva todas as soluções. Quais dos dois conjuntos ficam determinados? Quando a solução é única? Se $S$ é finito, conte as soluções. Proponha um único registro adicional, resultado de uma operação entre $A$ e $B$, que permita sempre concluir a reconstrução. Como reconhecer um registro adicional incompatível?

#### 44. Uma exposição com espaços reservados

Uma exposição deve apresentar subconjuntos distintos de um conjunto finito $E$ de $n$ peças. Cada par de escolhas expostas deve ser comparável por inclusão. Determine a maior quantidade de escolhas que podem ser expostas e descreva como reconhecer todas as exposições que atingem o máximo, sem levar em conta a ordem física das vitrines.

Agora uma lista não vazia de escolhas de $E$ vem pronta e deve ser integralmente representada. Repetições na lista podem usar a mesma vitrine. Determine quando ainda se pode atingir o máximo e quando a lista determina uma única exposição máxima. Inclua o caso $n=0$.

#### 45. Um catálogo único

O catálogo de um depósito reúne todas as seleções possíveis de seus itens, inclusive a vazia. Há $n\ge1$ depósitos com estoques $A_1,\ldots,A_n$, que podem coincidir ou estar vazios. Uma equipe reúne os catálogos, eliminando repetições. Outra primeiro reúne os estoques e só então organiza o catálogo.

Formule em símbolos e demonstre um critério exato para que os catálogos finais coincidam. Um supervisor propõe que os estoques devam ser comparáveis dois a dois. Avalie separadamente necessidade e suficiência dessa proposta. Se ela falhar em alguma direção, determine o menor número de depósitos capaz de mostrar a falha.

#### 46. Quais seleções podem ser escritas?

Em $U=\{a,b,c,d,e,f,g\}$ estão disponíveis apenas os critérios

$$
A=\{a,b,c,d\},\qquad B=\{c,d,e\},\qquad C=\{a,b,e\}.
$$

Uma instrução é uma expressão finita que parte de um ou mais critérios disponíveis, admite repetições e usa apenas união, interseção, diferença, diferença simétrica e complementar em $U$. Não se podem introduzir nomes de objetos ou conjuntos adicionais na expressão.

**a)** Tente produzir $\{a,b,f,g\}$ e $\{a,c,d\}$. Para cada alvo, dê uma instrução ou prove que nenhuma existe. Quantas seleções distintas se podem produzir?

**b)** Para qualquer universo $U$ e uma família finita não vazia de critérios, caracterize todos os alvos realizáveis. Dê um procedimento que construa a instrução quando ela existir e uma maneira de calcular o número de seleções distintas.

**c)** No arquivo inicial você pode introduzir um único critério novo, escolhido livremente. Qual é o maior número possível de seleções após o acréscimo? Prove o limite e dê uma escolha que o atinja.

#### 47. Um arquivo de cópias

Uma máquina recebe um conjunto finito não vazio $E\subseteq U$. Para cada elemento de $E$, produz uma cópia de $E$ sem aquele elemento, sempre a partir do original intacto. O arquivo guarda o conjunto de todas as cópias, sem os nomes dos elementos retirados. O universo $U$ é conhecido.

**a)** Examine os arquivos

$$
\begin{aligned}
F&=\{\{a,b\},\{a,c\},\{b,c\}\},\\
G&=\{\{a,b\},\{b,c\},\{c,d\}\},\\
H&=\{\varnothing\},
\end{aligned}
$$

em $U=\{a,b,c,d\}$. Determine todas as entradas possíveis em cada caso.

**b)** Dada qualquer coleção finita não vazia de subconjuntos de um universo não vazio, estabeleça um teste de compatibilidade que dispense experimentar todos os candidatos a $E$. Determine quando a entrada fica identificada. Examine a alegação de que basta conferir se um arquivo de $m$ cópias distintas contém apenas conjuntos com $m-1$ elementos.

#### 48. Coleções que se encontram

Um laboratório dispõe de um conjunto $E$ com $n\ge1$ amostras distintas. Uma proposta é um subconjunto não vazio de $E$. O laboratório quer reunir em uma coleção não vazia o maior número possível de propostas distintas sob a seguinte regra.

> Quaisquer duas propostas distintas da coleção devem ter ao menos uma amostra em comum.

Investigue os primeiros tamanhos, formule uma conjectura para o máximo e demonstre-a para todo $n$. É verdade que toda coleção que atinge o máximo tem uma amostra presente em todas as propostas? Determine exatamente para quais tamanhos isso é obrigatório.

Por fim, substitua cada amostra por uma etiqueta distinta e transporte as propostas para as etiquetas. Explique o que muda nos conjuntos e na contagem. Para $n=5$, registre a quantidade máxima por um numeral decimal e por marcas reunidas em grupos de quatro. O que essas escritas identificam e o que deixam indeterminado?

## Gabarito comentado

Nos problemas de construção, compare as condições satisfeitas por sua resposta com as da solução apresentada. Uma construção diferente também serve se cumprir todas as exigências. Quando se pedem todas as possibilidades, explique ainda por que nenhuma ficou de fora.

### I — Constituir, interpretar e representar conjuntos

#### 1. Quatro visitas

**a)** A sequência é (azul, branca, azul, azul). Os conjuntos são $\{p,q,r\}$, $\{\text{azul},\text{branca}\}$ e $\{1,3,4\}$, respectivamente. As duas visitas de $p$ são ocorrências distintas do mesmo indivíduo.

**b)** A sequência $r,q,p,r$ conserva os três conjuntos e muda tanto a primeira ave como a frequência de $p$, que cai de duas para uma visita. Só as cores distintas deixam em aberto até se as duas aves azuis apareceram. Por exemplo, $p,q,p,p$ produz o mesmo conjunto de cores.

#### 2. Uma condição em três registros

O primeiro conjunto é $\{x\in D:x\text{ é ímpar e }2x<5\}=\{-5,-3,-1,1\}$. O próximo ímpar, $3$, já tem dobro maior que $5$.

A segunda seleção reúne os inteiros de $D$ desde $-2$, inclusive, até antes de $3$. São $\{-2,-1,0,1,2\}$. A condição decide quem entra. A afirmação universal seria falsa, pois $3\in D$ e $3<3$ é falsa.

#### 3. Dois modos de obter a mesma seleção

Seja $I$ o domínio dos inteiros. Servem as escritas

$$
\{x\in D:x\text{ é par e }x\ne0\},\qquad
\{x\in D:\exists k\in I\,(k>0\land x=k+k)\}.
$$

Em $D$, os pares não nulos são precisamente os dobros de $1,2,3$. Fora dele, $-2$ passa no primeiro teste e falha no segundo. Se a primeira condição fosse “ser par positivo”, coincidiria com a segunda em todos os inteiros pela definição de par e pelo sinal do dobro. Trocar “positivo” por “diferente de zero” produz a divergência pedida. Outras descrições precisam selecionar exatamente os três valores em $D$ e exibir a divergência após eventual ajuste.

#### 4. Ampliação do acervo

**a)** O catálogo conservado contém $\{3,6\}$ e deixa de fora $\{1,2,4,5,7,8,9\}$. O refeito contém $\{3,6,9\}$ e deixa de fora $\{1,2,4,5,7,8\}$.

**b)** Nenhum número novo pode ser múltiplo de 3. Bastaria um para acrescentar uma entrada. Se nenhum passa no teste, e os antigos mantêm seus números, entram exatamente os mesmos de antes.

#### 5. O campo sem resposta

**a)** Para 7, só são possíveis $\{4\}$ e $\varnothing$, realizados, respectivamente, com leitura 7 ou 6 na quarta posição. Para zero, a positividade obriga $\varnothing$. As seleções coincidem quando a leitura perdida difere de 7.

**b)** Com $D=\{1,2,3,4,5\}$, a primeira é $\forall x\in D\,(x\in Z\to x\text{ é par})$. É verdadeira por vacuidade, pois inexiste amostra de $Z$ com número ímpar. A segunda é $\exists x\in D\,(x\in Z\land x\text{ é par})$. É falsa por falta de testemunha. O domínio tem cinco elementos.

#### 6. O que ocupa um lugar

Temos $F=\{\varnothing,\{\varnothing\},\{a\},\{a,\varnothing\}\}$. Dos quatro objetos consultados, apenas $\varnothing$ e $\{\varnothing\}$ aparecem diretamente. A peça $a$ aparece dentro de duas escolhas. O único elemento de $\{\{\varnothing\}\}$ é $\{\varnothing\}$, e nenhum rótulo designa um conjunto com esse único elemento.

Os objetos $\{\varnothing\}$ e $\{a,\varnothing\}$ contêm o vazio. Retirado o ponto, sobram três elementos diretos, inclusive esses dois. Retirar um rótulo da coleção externa preserva o conteúdo dos demais.

#### 7. Uma descrição incompleta

O núcleo obrigatório é $\{1,3,5\}$. Pode-se acrescentar nada, apenas 7, apenas 9 ou ambos. Cada decisão é permitida e os únicos outros ímpares de $D$ são esses dois. As reticências sugerem uma continuação, mas o registro não certifica que se tomaram todos os ímpares até 9. Uma condição suficiente é “$S$ reúne exatamente os ímpares de $D$ diferentes de 7”. A palavra “exatamente” exige a presença de 9. Só proibir 7 deixaria duas possibilidades.

### II — Comparar, caracterizar e demonstrar relações

#### 8. Um elemento, uma condição

Se $a\in B$, todo elemento de $\{a\}$ pertence a $B$, pois só há $a$. Reciprocamente, da inclusão e de $a\in\{a\}$ segue $a\in B$. A terceira passagem falha para $a=2$ e $B=\{\{2\}\}$, que contém o singleton e não contém 2.

Assim $\varnothing\in B\iff\{\varnothing\}\subseteq B$. Ambas falham se $B=\varnothing$. Já $\varnothing\subseteq B$ sempre vale, pois não há elemento do vazio que possa faltar em $B$.

#### 9. Duas perguntas independentes

| $X\in Y$ | $X\subseteq Y$ | Um $Y$ de tamanho mínimo |
|---|---|---|
| Sim | Sim | $\{X,a,b\}$ |
| Sim | Não | $\{X\}$ |
| Não | Sim | $\{a,b\}$ |
| Não | Não | $\varnothing$ |

O primeiro sim exige o objeto $X$. O segundo exige as duas peças, distintas entre si e de $X$. Cada linha contém apenas os objetos obrigatórios. Nas linhas em que falta inclusão, falta, por exemplo, $a$.

#### 10. Uma prova a completar

Supõe-se $x\in A$. Pela definição, $x=6k$ para algum inteiro $k$. Então $x=3(2k)$. Como $2k$ é inteiro, temos uma testemunha para a condição de múltiplo de 3. A primeira lacuna delimita a hipótese, a segunda a traduz e as duas últimas constroem e validam a nova testemunha.

Concluímos $A\subseteq B$. A negação da volta é $\exists x\,(x\in B\land x\notin A)$, nos inteiros. Serve 3, pois $3=3\cdot1$ e nenhum múltiplo de 6 fica estritamente entre 0 e 6. Logo $A\subsetneq B$. Ser múltiplo de 6 é suficiente, mas não necessário, para ser múltiplo de 3. Ser múltiplo de 3 é necessário, mas insuficiente, para ser múltiplo de 6.

#### 11. Um encadeamento

**a)** Se $x\in A$, então $x\in B$, logo $x\in C$ e daí $x\in D$. Por outro lado, existe $y\in C$ fora de $B$. Ele está em $D$ e não pode estar em $A$, pois isso o colocaria em $B$. Assim $A\subsetneq D$. Apenas a segunda parte exige uma testemunha, fornecida pela inclusão própria intermediária.

**b)** O mesmo $y$ contradiz $D\subseteq A$. Com todas as inclusões não estritas, pode-se partir de qualquer conjunto e seguir as inclusões até qualquer outro, nos dois sentidos. Segue $A=B=C=D$. Qualquer conjunto comum, inclusive o vazio, serve por reflexividade.

#### 12. O domínio decide

Em $D$, os quadrados possíveis são $0,1,4,9$ e apenas $-2,2$ dão 4. São também os únicos pares não nulos. Ambos os conjuntos são $\{-2,2\}$, de modo que valem as duas implicações. Acrescentar 4 amplia só a seleção de $Q$, pois $4^2=16$. Resta $P(x)\to Q(x)$ em todo o domínio ampliado. A volta falha em 4. Para letras independentes, a valoração F, V já refuta a tautologia. A igualdade original excluía tal valoração apenas entre os casos realizados em $D$.

#### 13. Qual é o conjunto das diferenças?

A passagem até $x\in B$ vale porque $u-v$ é inteiro. Concluiu-se apenas $A\subseteq B$. Para a volta, seja $x=3k$ com $k$ inteiro. Precisamos realizar $u-v=k$. Tomar $u=k$ e $v=0$ violaria uma hipótese.

Se $k\ge0$, escolha $u=k+1$ e $v=1$. Se $k<0$, escolha $u=1$ e $v=1-k$. Em ambos os casos os dois números são positivos e $3u-3v=3k$. Inclusive $k=0$ admite $u=v=1$. Assim $B\subseteq A$ e a igualdade é verdadeira. Permitir inteiros quaisquer facilitaria a construção sem alterar o resultado.

#### 14. O desenho e as testemunhas

A posição de $A$ garante $A\subseteq B$ e $A\subseteq C$. O ponto $q$ testemunha $A\subsetneq B$ e impede $B\subseteq C$. Já $C\subseteq B$ e $A=C$ são apenas possíveis.

Mantenha os contornos e as duas marcas. No primeiro desenho, coloque $r$ fora de ambos os contornos maiores. Resultam $A=C=\{p\}$ e $B=\{p,q\}$. No segundo, ponha $r$ em $C$ fora de $B$. Agora $A=\{p\}$, $B=\{p,q\}$ e $C=\{p,r\}$. O primeiro desenho torna verdadeiras as duas relações variáveis e o segundo torna ambas falsas. Uma região desenhada entre contornos pode ficar desocupada.

#### 15. O que dois relatórios permitem concluir

Use $A=\{1\}$ em todos os exemplos. A igualdade ocorre com $B=C=\{1,2\}$. Dois objetos são necessários, um de $A$ e um de fora dele.

Para $B\subsetneq C$, tome $B=\{1,2\}$ e $C=\{1,2,3\}$. São necessários três objetos distintos, um em $A$, um em $B$ fora de $A$ e um em $C$ fora de $B$. A troca de $B$ e $C$ realiza a outra direção com o mesmo mínimo.

Para nenhuma inclusão, use $B=\{1,2\}$ e $C=\{1,3\}$. As duas testemunhas exclusivas são distintas e ambas externas a $A$. Com o elemento comum são necessários pelo menos três objetos. Os quatro casos esgotam as respostas às duas perguntas de inclusão.

#### 16. Uma inferência sob exame

**a)** A primeira passagem troca “algum está fora” por “todos estão fora”. Com $A=B=\{1\}$ e $C=\{1,2\}$, o 1 pertence a ambos. Isso refuta a passagem, preservando a conclusão.

**b)** A transitividade, seguida do descarte da suposição incompatível com $C\nsubseteq B$, resolve a questão. Diretamente, existe $x\in C$ fora de $B$. Estar em $A$ o obrigaria a estar em $B$. Logo $x\notin A$.

No exemplo de **a**, $A\subseteq C$. Mantenha $A,B$ e troque $C$ por $\{2\}$. A hipótese continua válida e agora $1$ testemunha $A\nsubseteq C$.

### III — Operar, transformar e justificar

#### 17. Três seleções no mesmo universo

**a)** $A=\{0,2,4,6,8\}$, $B=\{0,3,6,9\}$ e $C=\{5,6,7,8,9\}$. Zero é tanto $2\cdot0$ quanto $3\cdot0$.

| Operação | Elementos |
|---|---|
| $A\cup B$ | $\{0,2,3,4,6,8,9\}$ |
| $A\cap B$ | $\{0,6\}$ |
| $A\setminus B$ | $\{2,4,8\}$ |
| $B\setminus A$ | $\{3,9\}$ |
| $A\triangle B$ | $\{2,3,4,8,9\}$ |
| $C^c$ | $\{0,1,2,3,4\}$ |

**b)** Exigindo número maior que 4 e pelo menos uma das duas propriedades, obtemos $\{6,8,9\}$. Aceitando qualquer par ou um múltiplo de 3 maior que 4, obtemos $\{0,2,4,6,8,9\}$. O 2 só entra no segundo. Exigindo exatamente uma das duas propriedades e número no máximo 4, obtemos $\{2,3,4\}$.

#### 18. Qual universo?

**a)** Obtemos $\{a,d\}$, $\{a\}$ e $\{e\}$. No universo comum $U$ a inclusão se inverte. Usar $V$ à esquerda introduz $e$, que não está no lado direito.

**b)** É preciso e basta que $V\setminus U\subseteq B$. De fato, um elemento de $V$ fora de $U$ e de $B$ violaria a inclusão proposta. Reciprocamente, se a condição vale, todo $x\in V\setminus B$ deve estar em $U$. Como está fora de $B$, também está fora de $A$, por contraposição. Logo $x\in U\setminus A$.

#### 19. Uma tabela para dois cálculos

| $A$ | $B$ | $C$ | $B\triangle C$ | $L$ | $A\cap B$ | $A\cap C$ | $R$ |
|---|---|---|---|---|---|---|---|
| V | V | V | F | F | V | V | F |
| V | V | F | V | V | V | F | V |
| V | F | V | V | V | F | V | V |
| V | F | F | F | F | F | F | F |
| F | V | V | F | F | F | F | F |
| F | V | F | V | F | F | F | F |
| F | F | V | V | F | F | F | F |
| F | F | F | F | F | F | F | F |

Cada resposta para $A$ admite os quatro pares de respostas para $B,C$. Em todas as linhas coincidem $L$ e $R$. Se $x$ está fora de $A$, os dois testes da direita falham juntos. Dentro de $A$, eles reproduzem exatamente os testes de $B,C$. Isso explica a igualdade para qualquer $x$.

Com as restrições, as duas primeiras respostas coincidem e a terceira só pode ser V se a segunda for V. Sobram VVV, VVF e FFF. Em $U=\{1,2,3\}$ tome $A=B=\{1,2\}$ e $C=\{1\}$. Os três elementos dão esses perfis na ordem indicada.

#### 20. Ler uma região sem inventar dados

**a)** No retângulo, faça cada par de contornos cruzar-se, reservando uma parte comum aos três e uma exclusiva de cada par. Ponha $p$ na parte comum só a $A,B$, $q$ na comum só a $B,C$ e $r$ no exterior. Escreva “vazia” no centro triplo. Assinale VFF, VFV e FFV, exatamente as regiões fora de $B$ com pelo menos uma das outras respostas afirmativa. Nenhuma marca as ocupa. Com $s$ em FFF a seleção é vazia e com $s$ em VFV é $\{s\}$.

**b)** A seleção é $B^c\cup A\cup C$. A única violação é FVF, ocupação exclusiva de $B$. Todas as marcas conhecidas passam. Colocar $s$ em FVF produz uma falha e colocá-lo em FFF produz validade universal. Logo falta informação.

#### 21. Duas ordens de corte

Na primeira escrita, o primeiro corte deixa $\{1\}$ e depois nada. Na segunda escrita, $B\setminus C=\{2\}$, logo restam $\{1,3\}$.

Em geral, fora de $C$ as duas expressões conservam exatamente quem pertence a $A$ e não a $B$. Dentro de $C$, a primeira nada conserva, enquanto a segunda conserva todo elemento de $A$, pois ninguém de $C$ está em $B\setminus C$. Nada se perde e ganha-se exatamente $A\cap C$. A igualdade equivale a $A\cap C=\varnothing$, qualquer que seja $B$.

#### 22. Reduzir sem mudar o teste

**a)** Por associatividade, comutatividade e idempotência, o primeiro colchete é $(A\cup A)\cup B=A\cup B$. Por absorção o segundo é $A$. A absorção em $(A\cup B)\cap A$ dá $A$.

**b)** De Morgan dá $A^c\cap B^c$ no primeiro termo interno. Distribuindo, o interior é $A^c\cap(B^c\cup B)=A^c\cap U=A^c$. A dupla complementação dá $A$.

**c)** Os dois primeiros fatores dão $A\cup(B\cap C)$ por distributividade e o último é $A^c$. Distribuir a interseção dá $(A\cap A^c)\cup(B\cap C\cap A^c)=B\cap C\cap A^c$. Exige-se pertencer a $B$ e a $C$ e ficar fora de $A$.

#### 23. Conjecturas sobre operações

**a)** Para $A=B=\{1\}$ e $C=\varnothing$, o 1 está à esquerda e falta à direita. Troque a interseção externa por união. Um elemento de $A$ escapa da interseção exatamente quando falta em pelo menos um dos conjuntos $B,C$. Isso equivale a estar em uma ou nas duas diferenças.

**b)** Fixe $x$. Se ele está em zero ou três conjuntos, as duas respostas combinadas primeiro são iguais e sua diferença simétrica dá F. Ao combinar esse F com a resposta restante, obtemos F no caso de zero pertinências e V no caso de três. Se há só um V, ele fica isolado ou se combina primeiro com F. Em ambos os casos o resultado é V. Se há dois V, eles se anulam quando combinados primeiro, ou um deles se combina com F e produz V, que se anula com o outro V. O resultado é F em qualquer ordem. Os quatro totais esgotam as possibilidades e os dois lados coincidem.

**c)** Com $A=B=\{1\}$ e $C=\varnothing$, o 1 passa à esquerda, mas as duas diferenças coincidem e sua diferença simétrica é vazia. Substitua $\triangle$ por $\cup$. Estar fora de $C$ e em pelo menos um de $A,B$ equivale a estar em pelo menos uma das diferenças, inclusive quando se está nas duas.

#### 24. O que uma igualdade revela

**a)** As diferenças são disjuntas, pois pertencer às duas exigiria estar simultaneamente dentro e fora de $A$. Se coincidem, ambas são vazias. Seguem as duas inclusões e $A=B$. Na volta, conjuntos iguais dão duas diferenças vazias.

**b)** A diferença simétrica acrescenta a $A\setminus B$ a parcela disjunta $B\setminus A$. A igualdade ocorre exatamente quando essa parcela é vazia, isto é, $B\subseteq A$.

**c)** Se há igualdade, cada elemento de $A$ pertence à união, logo à interseção e a $B$. O mesmo argumento trocando os conjuntos dá a volta. Assim $A=B$. Se coincidem, união e interseção dão o conjunto comum por idempotência.

#### 25. Resultados que coincidem

**a)** Com $A=\varnothing$ e $B=C=\{1\}$, as uniões são $\{1\}$ e apenas $B$ contém 1 entre $A,B$.

**b)** Mantenha $A,B$ e tome $C=\varnothing$. As interseções são vazias e 1 continua distinguindo $A,B$.

**c)** Para qualquer $x\in C$, a igualdade das interseções dá $x\in A\iff x\in B$. Para $x\notin C$, a igualdade das uniões dá a mesma equivalência. Os casos cobrem todos os objetos e provam $A=B$.

**d)** Fora de $C$ a diferença simétrica preserva a resposta de pertinência, dentro de $C$ ela a inverte. Respostas iguais após a mesma operação eram iguais antes dela. Logo $A=B$.

#### 26. Uma fila de atendimento

Os destinos são $A$, $B\setminus A$ e $C\setminus(A\cup B)$. A segunda equipe exclui os atendidos pela primeira, e a terceira exclui as duas condições anteriores. Assim, as parcelas são disjuntas duas a duas. Todo pedido da união ou é urgente, ou não é urgente e exige tradução, ou não satisfaz nenhuma dessas condições e exige conferência. Isso prova cobertura.

A terceira equipe continua recebendo os mesmos pedidos. Quem atende a apenas uma das duas primeiras condições continua na equipe correspondente. Quem atende a ambas passa da primeira para a segunda, mesmo que exija conferência. Mudam exatamente os pedidos de $A\cap B$.

#### 27. Três arquivos sem registro comum

Tome $A=\{1,2,3\}$, $B=\{1,2,4\}$ e $C=\{3,4\}$. A soma é 8 e a união tem tamanho 4. Nenhum registro de uma interseção de dois arquivos pode aparecer em outra dessas interseções, pois então estaria nos três. Os tamanhos exigem ao menos $2+1+1=4$ registros distintos. O exemplo atinge esse mínimo.

Na soma, cada registro da união é contado tantas vezes quantos arquivos o contêm. Nenhum entra menos de uma vez. Portanto a soma é exata se e somente se nenhum entra mais de uma vez, isto é, se os arquivos são disjuntos dois a dois.

#### 28. As cinco leituras

Há cinco índices e quatro conjuntos distintos, pois $A_4=A_1$. O elemento $c$ aparece nos índices $1,3,4,5$. A união é $\{a,b,c\}$, com três elementos. A interseção é vazia porque o segundo conjunto é vazio.

As outras quatro leituras têm união $\{a,b,c\}$ e interseção $\{c\}$. A nova leitura deve conter $c$ e excluir $d$. Isso basta, independentemente de $a,b$. Servem $\{c\}$, $\{a,c\}$, $\{b,c\}$ e $\{a,b,c\}$.

#### 29. Uma regra com muitos índices

Para $x\in U$, faltar em pelo menos um significa $\exists i\,(x\notin A_i)$, com os índices de 1 a $n$. Isso equivale a $\neg\forall i\,(x\in A_i)$. Portanto

$$
\bigcup_{i=1}^n A_i^c=\left(\bigcap_{i=1}^n A_i\right)^c.
$$

Faltar em todos significa $\forall i\,(x\notin A_i)$, equivalente a $\neg\exists i\,(x\in A_i)$. Logo

$$
\bigcap_{i=1}^n A_i^c=\left(\bigcup_{i=1}^n A_i\right)^c.
$$

Com um índice, as duas seleções são $A_1^c$. Um termo vazio torna a primeira seleção igual a $U$. A segunda continua formada pelos elementos ausentes de todas as demais leituras, pois a leitura vazia nada acrescenta à união.

#### 30. Um conjunto a descobrir

A interseção impõe 2 e proíbe 1 e 3. A união exige 2 e 6 e exclui 1. A presença de 4 e 5 fica livre, pois a união já os recebe do conjunto fixo. Assim as soluções são

$$
\{2,6\},\quad\{2,4,6\},\quad\{2,5,6\},\quad\{2,4,5,6\}.
$$

As diferenças simétricas com $\{2,4\}$ são, respectivamente, $\{4,6\}$, $\{6\}$, $\{4,5,6\}$ e $\{5,6\}$. A primeira e a última satisfazem a anotação. Se a união exigisse também 1, só $X$ poderia fornecê-lo, contra a primeira igualdade. Não haveria solução.

### IV — Construir subconjuntos e investigar cardinalidades

#### 31. Um vazio disponível para escolha

Decidir sobre a peça e sobre o vazio produz $\mathcal P(E)=\{\varnothing,\{a\},\{\varnothing\},E\}$. Não há outra decisão possível.

| Objeto $X$ | $X\in E$ | $X\in\mathcal P(E)$ | $X\subseteq\mathcal P(E)$ |
|---|---|---|---|
| $\varnothing$ | V | V | V |
| $\{a\}$ | F | V | F |
| $\{\varnothing\}$ | F | V | V |
| $\{\{a\}\}$ | F | F | V |
| $E$ | F | V | F |

A primeira coluna procura um dos dois objetos iniciais. A segunda exige que cada elemento de $X$ seja $a$ ou $\varnothing$. Na terceira, cada elemento deve ser um dos quatro subconjuntos listados. A peça $a$, quando encontrada como elemento de $X$, falha nesse teste e $\{a\}$ passa. O vazio como $X$ não tem elemento que viole a inclusão.

#### 32. Repetir a operação

$$
\begin{aligned}
E_1&=\{\varnothing\},\\
E_2&=\{\varnothing,\{\varnothing\}\},\\
E_3&=\{\varnothing,\{\varnothing\},\{\{\varnothing\}\},\{\varnothing,\{\varnothing\}\}\}.
\end{aligned}
$$

O vazio só admite a escolha vazia. Do singleton escolhemos nada ou tudo. Do par escolhemos nada, um de dois ou ambos. O objeto consultado tem como único elemento $\{\varnothing\}$, presente pela primeira vez em $E_2$. Assim é subconjunto de $E_2$ e só aparece como elemento em $E_3$.

#### 33. Escolhas em andares

| Andar | Escolha | Destinos no andar seguinte |
|---|---|---|
| 0 | $\varnothing$ | $\{a\},\{b\},\{c\}$ |
| 1 | $\{a\}$ | $\{a,b\},\{a,c\}$ |
| 1 | $\{b\}$ | $\{a,b\},\{b,c\}$ |
| 1 | $\{c\}$ | $\{a,c\},\{b,c\}$ |
| 2 | $\{a,b\}$ | $T$ |
| 2 | $\{a,c\}$ | $T$ |
| 2 | $\{b,c\}$ | $T$ |
| 3 | $T$ | Nenhum |

Cada linha fornece um ponto. Para cada destino trace uma ligação ao ponto já rotulado com aquela escolha. Há um vazio, três maneiras de escolher uma peça, três de omitir uma peça e uma escolha total. Andares diferentes separam tamanhos e os rótulos no mesmo andar distinguem as escolhas. As $3+6+3=12$ ligações esgotam as adições de uma peça ausente.

Por $\{a\}$ há duas saídas possíveis, cada uma seguida de uma única subida. Por $\{b,c\}$ há duas entradas possíveis, vindas de $\{b\}$ e $\{c\}$. Quem já incluiu $a$ não pode perdê-lo na subida. Os dois grupos não se cruzam e somam quatro caminhos.

#### 34. Uma mudança no regulamento

**a)** Para $d,e$, as alternativas são nenhum, só $e$ ou os dois. Com $b$ obtemos $\{a,b\}$, $\{a,b,e\}$ e $\{a,b,d,e\}$. Com $c$ obtemos $\{a,c\}$, $\{a,c,e\}$ e $\{a,c,d,e\}$. As duas listas são disjuntas. A parte de cada kit formada por $d,e$ recupera a escolha dentro da lista.

**b)** Surge a lista com $b,c$ juntos, com as mesmas três terminações. São nove kits. Mantendo as duas condicionais, só se pode levar ambos $d,e$ ou nenhum. São dois por lista, seis ao todo.

#### 35. Escolhas entre dois limites

Uma solução implica $L\subseteq H$ por transitividade. Se isso falha, há zero soluções. Se vale, $L$ já serve. Todas as respostas têm a forma $L\cup Y$, com $Y\subseteq H\setminus L$. Recupera-se $Y$ retirando $L$, portanto escolhas distintas não duplicam a resposta.

Sem opcionais há uma escolha. Cada novo opcional conserva a lista anterior e produz uma cópia dela com o elemento acrescentado. As listas são disjuntas e retirar o novo elemento recupera a linha antiga. Com $m=|H\setminus L|$ opcionais são $2^m$ escolhas. Se $L=H$ há uma, inclusive quando ambos são vazios. Para $H=\varnothing$ e $L\ne\varnothing$ não há nenhuma.

Oito soluções exigem três opcionais, pois a cada etapa o número dobra. Com $L=\varnothing$, tanto $H=\{1,2,3\}$ como $H=\{2,3,4\}$ produzem oito. O total não identifica os opcionais em geral.

#### 36. Dois catálogos de escolhas

**a)** Temos $\mathcal P(A)\subsetneq\mathcal P(B)$. Como $A\in\mathcal P(A)$, resulta $A\subseteq B$. Uma escolha de $B$ que não é subconjunto de $A$ fornece um elemento de $B$ fora de $A$. Logo $A\subsetneq B$. Reciprocamente, toda escolha de $A$ então cabe em $B$ e o singleton de um elemento exclusivo de $B$ falta no primeiro catálogo.

**b)** Sempre há $\varnothing$. As entradas comuns são precisamente os subconjuntos de $A\cap B$, pois devem caber nos dois. Para que só reste o vazio, é necessário e suficiente $A\cap B=\varnothing$. Um objeto comum produziria um singleton comum, e do vazio só se escolhe o vazio.

**c)** Sim. Se uma escolha da união escapa dos dois catálogos, contém um $a$ de $A$ fora de $B$ e um $b$ de $B$ fora de $A$. São distintos. A dupla $\{a,b\}$ não cabe em nenhum dos dois catálogos. É o obstáculo à comparabilidade estudado na teoria.

#### 37. Quantidades iguais

Tome $A=\{1,2\}$ e $B=\{2,3\}$. Cada catálogo tem quatro entradas, com singletons diferentes. No caso finito, $2^{|A|}=2^{|B|}$ exige $|A|=|B|$, pois cada duplicação aumenta estritamente o total. Uma inclusão própria teria o tamanho menor do lado contido, já que se poderia listar todos os seus elementos e ainda acrescentar um do outro lado. Assim a inclusão forçaria igualdade.

A prova exige que os conjuntos possam ser esgotados por listas finitas. Uma lista vazia omite 1. Numa lista finita não vazia de inteiros positivos, pode-se reter o maior visto até o fim da leitura. Seu sucessor fica de fora. Uma observação sobre cada inteiro isolado não garante a finitude da coleção.

#### 38. Uma contagem sob duas condições

Há $2^4=16$ escolhas com $a$ e $2^3=8$ com $b,c$, pelas decisões restantes. As que contêm os três deixam $d,e$ livres, logo são quatro. A soma inicial as conta duas vezes e cada uma das demais admitidas uma vez. Resultam $16+8-4=20$.

Separando pela presença de $a$, ficam as 16 que o contêm e, sem ele, as quatro que contêm $b,c$ e deixam $d,e$ livres. O segundo grupo é precisamente o que sobra das oito após retirar a sobreposição. Das $2^5=32$ escolhas, $32-20=12$ não satisfazem nenhuma condição.

#### 39. Um arquivo com reservas

Se $t$ é o tamanho da interseção, os grupos exclusivos têm $6-t$ e $5-t$ elementos. A união tem $11-t$ e o exterior tem $t$. Assim $t\ge2$ e $6-t\ge3$, logo $t\le3$.

| Interseção | União | Diferença simétrica | Só o primeiro | Só o segundo | Exterior |
|---|---|---|---|---|---|
| 2 | 9 | 7 | 4 | 3 | 2 |
| 3 | 8 | 5 | 3 | 2 | 3 |

Numere os documentos de 1 a 11. Use $A=\{1,2,3,4,5,6\}$. Para a primeira linha tome $B=\{1,2,7,8,9\}$ e para a segunda $B=\{1,2,3,7,8\}$. Ambas as escolhas têm cinco objetos e reproduzem todos os grupos indicados. Em cada linha, troque 1 por 4 apenas em $B$. O tamanho da união continua o mesmo e a identidade dos compartilhados muda.

#### 40. Uma soma de cada vez

As menores cinco parcelas dão $1+2+3+4+5=15$ e as maiores dão $6+7+8+9+10=40$. Para verificar se há lacunas, convém mudar a soma de uma unidade por vez. Comece em $\{1,2,3,4,5\}$. Aumente o 5 até 10 em passos unitários, depois o 4 até 9, o 3 até 8, o 2 até 7 e o 1 até 6. Não há colisão e cada passo acrescenta 1. Obtemos $\{15,16,\ldots,40\}$, com $40-15+1=26$ valores. Tanto $\{1,2,3,4,7\}$ quanto $\{1,2,3,5,6\}$ dão 17.

Em geral, escreva a escolha em ordem crescente. O termo na posição $i$ é pelo menos $i$, pois precisa de $i-1$ menores. É no máximo $n-k+i$, pois precisa de $k-i$ maiores. Portanto os extremos são

$$
m=1+\cdots+k,\qquad M=(n-k+1)+\cdots+n,
$$

cada soma com $k$ termos consecutivos. Em particular, o conjunto das somas tem $M-m+1$ elementos se não houver lacunas. Parta da escolha mínima. Da última posição para a primeira, aumente cada termo uma unidade de cada vez até seu máximo. Os anteriores são menores e ainda não se moveram. O próximo, quando existe, já está uma unidade acima do alvo atual. Logo toda etapa é admissível e cada inteiro de $m$ até $M$ aparece. Para $k=n$ nenhum passo é necessário. Para $k=1$ a mesma regra percorre o universo.

#### 41. Os nove números

**a)** As entradas são

$$
\begin{aligned}
M_1&=U,& M_2&=\{2,4,6,8\},&M_3&=\{3,6,9\},\\
M_4&=\{4,8\},& M_5&=\{5\},&M_6&=\{6\},\\
M_7&=\{7\},& M_8&=\{8\},&M_9&=\{9\}.
\end{aligned}
$$

Como $d\in M_d$, a inclusão exige que $d$ seja múltiplo de $e$. Isso basta, pois de $d=ek$ e $x=dh$ segue $x=e(kh)$. O menor elemento de cada conjunto é o próprio índice, logo não há duas entradas iguais.

**b)** Ordene os índices escolhidos do menor para o maior. Para haver comparabilidade, cada próximo índice deve ser múltiplo do anterior e portanto, sendo maior, deve ao menos dobrar. Cinco índices exigiriam chegar no mínimo a $1,2,4,8,16$ nas posições sucessivas. O máximo é quatro, realizado por $1,2,4,8$.

Na exigência oposta, os índices $5,6,7,8,9$ servem, pois dão singletons distintos. Para excluir seis escolhas, agrupe os índices em

$$
\{1,2,4,8\},\quad \{3,6\},\quad \{5\},\quad \{7\},\quad \{9\}.
$$

Cada grupo só tem índices de conjuntos comparáveis entre si. Como os cinco grupos cobrem a lista, só podemos tomar cinco, um por grupo.

### V — Reconstruir, investigar e generalizar

#### 42. O conteúdo de uma pasta

As duas passam no teste. A primeira é $\mathcal P(\{a,b\})$. Para produzir a segunda, o conjunto de origem precisaria conter $a,b,c$, devido aos três singletons. Faltaria pelo menos $\{a,b\}$. O teste é necessário pela presença do vazio e pela contagem das partes, mas insuficiente.

**Recuperar o candidato.** Reúna numa união $S$ todos os conjuntos da pasta. Se ela é $\mathcal P(E)$, nenhum elemento de fora de $E$ aparece na união e todo elemento de $E$ aparece, por exemplo, no seu singleton. Logo $S=E$, o que exclui duas origens.

**Testar o candidato.** Toda entrada já é subconjunto de $S$. Portanto basta e é necessário que a quantidade de entradas distintas seja exatamente $2^{|S|}$. Se atingir esse número, não pode faltar nenhum subconjunto, pois uma parte própria de uma coleção finita tem tamanho menor. Para $F$ são quatro das quatro escolhas possíveis. Para $G$ são quatro de oito. Em $\{\varnothing\}$ a união é vazia e a única entrada dá precisamente $2^0=1$ escolha. Outra prova válida é construir todas as partes do candidato e conferir a igualdade nos dois sentidos.

#### 43. Dois vestígios

No caso dado, $B=\{a,c\}$ e $A$ pode ser $\{b,d\}$, $\{a,b,d\}$, $\{b,c,d\}$ ou $\{a,b,c,d\}$. Para explicar por que a lista termina aí, observe o que pode impedir um elemento de $S$ de estar em $B$. Ele teria de vir de $A$ sozinho, o que o faria aparecer em $D$.

**Necessidade.** Toda solução tem $D\subseteq S$. Os elementos de $B$ estão em $S$ e fora de $D$. Pelo argumento anterior, todos os de $S$ fora de $D$ estão em $B$. Portanto $B=S\setminus D$. A parte exclusiva de $A$ já está dada e o restante é $X=A\cap B$.

**Construção.** Se $D\subseteq S$, tome

$$
B=S\setminus D,\qquad A=D\cup X,\qquad X\subseteq B.
$$

A união recupera $D\cup B=S$ e retirar $B$ de $A$ deixa exatamente $D$. Isso prova suficiência. Toda solução foi descrita, e recuperar $X$ por interseção mostra que não há duplicação.

**Informação.** Nos casos compatíveis $B$ é fixo. Há unicidade precisamente se $B=\varnothing$, isto é, $D=S$, inclusive se ambos são vazios. Caso contrário, $X=\varnothing$ e $X=B$ já distinguem duas respostas. Para $S$ finito há $2^{|S\setminus D|}$ soluções se compatível, zero se incompatível. O registro adicional $I=A\cap B$ é compatível exatamente quando $D\subseteq S$ e $I\subseteq S\setminus D$. Nesse caso, a única solução usa $X=I$. Outro registro serve se permitir recuperar a parte livre e testar sua admissibilidade.

#### 44. Uma exposição com espaços reservados

Duas escolhas comparáveis de mesmo tamanho coincidem, pois a inclusão própria aumentaria o tamanho. Há apenas os tamanhos de 0 a $n$. Logo cabem no máximo $n+1$ escolhas.

Escolher uma ordem das peças dá uma realização. Exponha o vazio e depois as escolhas obtidas ao acrescentar uma peça de cada vez nessa ordem, até $E$. Reciprocamente, atingir $n+1$ exige uma escolha de cada tamanho. Ordenadas por tamanho, a menor de duas consecutivas está contida na maior, e elas diferem por uma única peça. Assim a exposição revela até a ordem das adições. Para $n=0$ há só a vitrine do vazio.

Elimine repetições da lista. Se houver duas escolhas incomparáveis, nenhuma exposição serve. Caso contrário, inclua também $\varnothing$ e $E$ se faltarem e ordene por tamanho. Entre duas escolhas consecutivas $H\subsetneq K$, insira uma a uma as peças de $K\setminus H$ em qualquer ordem. Toda escolha intermediária contém as anteriores e está contida nas posteriores. O procedimento completa todos os tamanhos.

Há unicidade, no caso compatível, se e somente se, depois de acrescentar os extremos, não há salto de tamanho maior que um. Sem salto não há espaço a preencher. Num salto de pelo menos dois, escolher primeiro uma ou outra de duas peças novas muda a vitrine seguinte e permite completar o restante das duas maneiras. Quando só existe o vazio, a condição vale sem pares a examinar.

#### 45. Um catálogo único

Ponha $S=\bigcup_{i=1}^n A_i$. O critério é

$$
\bigcup_{i=1}^n\mathcal P(A_i)=\mathcal P(S)
\iff
\exists j\in\{1,\ldots,n\}\ \forall i\in\{1,\ldots,n\}\ (A_i\subseteq A_j).
$$

Uma seleção que cabe em algum estoque cabe na união. Para testar a volta, a seleção mais exigente é o próprio $S$. Se os catálogos coincidem, $S\in\mathcal P(S)$ implica $S\in\mathcal P(A_j)$ para algum $j$. Portanto $S\subseteq A_j$, e todos os estoques cabem nesse. Inversamente, se tal estoque existe, $A_j=S$ e qualquer seleção de $S$ já figura no catálogo dele.

Comparabilidade dois a dois basta. Percorra a lista, conservando a cada comparação um estoque que contenha o anterior conservado e o recém-lido. Ele continua contendo todos os já examinados e ao fim contém todos. Mas $\{a\},\{b\},\{a,b\}$, com $a\ne b$, funcionam sem essa exigência. Três é o mínimo, pois com um a condição é automática e com dois a existência de um que contenha ambos equivale à comparabilidade. Se todos são vazios, cada catálogo contém exatamente a escolha vazia.

#### 46. Quais seleções podem ser escritas?

**a)** O primeiro alvo é $(A\setminus B)\cup(A\cup B)^c$. O segundo pede que $a$ entre e $b$ fique fora. Ambos respondem igualmente a todos os critérios. Como visto na teoria, nenhuma operação permitida distingue entradas que dão as mesmas respostas.

| Perfil em $A,B,C$ | Objetos |
|---|---|
| VFV | $a,b$ |
| VVF | $c,d$ |
| FVV | $e$ |
| FFF | $f,g$ |

A tabela lista só os perfis ocupados e cobre $U$. Há $2^4=16$ seleções, como mostra o argumento geral.

**b)** Um alvo é realizável se e somente se, para cada perfil ocupado, ele contém todos os objetos desse perfil ou nenhum. A necessidade vem da indistinguibilidade. Se a condição falha, basta apresentar dois objetos de mesmo perfil com destinos distintos.

Para a suficiência, nomeie os critérios $A_1,\ldots,A_n$. Tome um perfil desejado e escreva, para cada critério, o próprio conjunto quando a resposta é V e seu complementar quando é F. A interseção desses termos admite exatamente aquele perfil, pois exige cada resposta prescrita. Reúna por união as expressões dos perfis desejados. Há só um número finito de perfis, pois há uma lista finita de testes com duas respostas cada. Se nada foi escolhido, use $A_1\setminus A_1$, possível porque há um primeiro critério. O procedimento vale mesmo para um universo infinito.

Se existem $r$ perfis ocupados, são $2^r$ decisões conjuntas de aceitar ou rejeitar grupos. Duas decisões diferentes mudam o destino de pelo menos um objeto do grupo em que discordam. Perfis não realizados nada acrescentam.

**c)** O máximo absoluto é $2^7=128$, o tamanho de $\mathcal P(U)$. Para atingi-lo precisamos separar cada dupla ainda indistinguível. O critério $\{a,c,f\}$ separa as três duplas ao mesmo tempo. O objeto $e$ já estava sozinho. Os sete perfis agora são distintos e **b** garante todas as seleções.

#### 47. Um arquivo de cópias

**a)** O arquivo $F$ é produzido por $\{a,b,c\}$, pois retirar sucessivamente, em cópias separadas, $c,b,a$ dá as três entradas. Em $G$ aparecem quatro objetos diferentes em três cópias de tamanho dois. Esse arquivo é impossível. Uma cópia de tamanho dois exige uma entrada de três objetos. Dela não poderiam sair quatro objetos distintos. Em $H$, qualquer um dos quatro singletons produz o arquivo e nenhuma entrada maior produz uma cópia vazia. O argumento a seguir garante que nada mais serve.

**b)** Se $E$ tem $m$ elementos, retirar elementos diferentes dá cópias diferentes. De fato, o elemento retirado de uma permanece na outra. Há então exatamente $m$ cópias, cada uma com $m-1$ elementos. O arquivo $G$ mostra que essa verificação sozinha falha.

Com uma única cópia é necessário e suficiente que ela seja vazia. As entradas possíveis são todos os singletons de $U$, com unicidade exatamente quando $U$ tem um elemento.

Para $m\ge2$, todo objeto original permanece em pelo menos uma cópia, a que omite outro objeto. Nenhum objeto novo aparece. A união $S$ das cópias é, portanto, a única entrada candidata. O teste completo, além dos tamanhos individuais $m-1$, exige $|S|=m$.

Essas verificações bastam. Cada cópia, contida em $S$, omite exatamente um objeto de $S$. Duas cópias distintas não podem omitir o mesmo objeto, pois seriam ambas o restante de $S$. As $m$ omissões distintas esgotam os $m$ objetos. Logo todas as cópias exigidas e só elas estão presentes. Isso também demonstra a unicidade para $F$.

#### 48. Coleções que se encontram

Com uma amostra só existe uma proposta. Com duas, os dois singletons se excluem e é possível tomar um deles e o conjunto inteiro. Com três, os três pares e o conjunto inteiro dão quatro propostas. Para conferir esse terceiro máximo e testar a conjectura $2^{n-1}$, precisamos de uma razão que limite qualquer coleção.

**Um limite.** A regra proíbe tomar ao mesmo tempo um conjunto e seu complementar em $E$, pois eles não têm amostra comum. Essa proibição sugere organizar todas as escolhas de $\mathcal P(E)$ em duplas

$$
X,\quad E\setminus X.
$$

Cada escolha tem exatamente uma parceira e o complementar da parceira devolve a escolha inicial. Os parceiros diferem quanto a qualquer amostra de $E$, e há pelo menos uma. Para listar cada dupla uma única vez, fixe uma amostra $a$ e escreva primeiro o parceiro que contém $a$. Há exatamente $2^{n-1}$ primeiros parceiros, pelas escolhas livres das demais amostras. A dupla que inclui o vazio também fornece no máximo uma proposta. Assim o máximo não ultrapassa $2^{n-1}$.

**Realização.** Tome todas as escolhas que contêm $a$. Elas são não vazias, distintas, encontram-se em $a$ e há exatamente $2^{n-1}$ delas. O limite foi atingido. Escolher um membro qualquer de cada dupla, sem mais controle, não bastaria. Em três amostras seria possível escolher dois singletons distintos de duplas diferentes.

**Uma amostra obrigatória?** Para $n=1$ há apenas a proposta inteira. Para $n=2$, as duas propostas de uma coleção máxima têm necessariamente uma amostra comum pela própria regra. Para $n\ge3$, escolha três amostras $a,b,c$ e admita todas as propostas que contenham pelo menos duas dessas três. Duas delas sempre se encontram, pois duas duplas disjuntas exigiriam quatro amostras entre as três.

Há quatro escolhas na parte destacada, os três pares e a tripla. Cada uma admite $2^{n-3}$ extensões distintas com as demais amostras. Os quatro grupos não se misturam, pois a interseção com $\{a,b,c\}$ recupera a escolha inicial. Resultam $4\cdot2^{n-3}=2^{n-1}$ propostas. Os próprios três pares estão na coleção, sem elemento comum aos três. Portanto só para $n=1,2$ a existência de uma amostra comum é obrigatória.

**Objetos e quantidade.** Substituindo cada amostra por sua etiqueta exclusiva, trocamos os elementos das propostas. A troca pode ser desfeita, preserva encontros e não perde nem funde propostas. O máximo permanece. Para cinco amostras, $2^4=16$, que também se pode registrar por

$$
(\bullet\bullet\bullet\bullet)\quad
(\bullet\bullet\bullet\bullet)\quad
(\bullet\bullet\bullet\bullet)\quad
(\bullet\bullet\bullet\bullet).
$$

Cada marca conta uma proposta. O numeral $16$ e os quatro grupos registram o mesmo número. Nenhuma das escritas informa quais propostas foram reunidas, nem se existe uma amostra comum a todas.

## Referências e proveniência

### Atividades com fontes identificadas

- **40.** [Portal da OBMEP, módulo de Conjuntos, exercício 3, p. 2](https://portaldosaber.obmep.org.br/uploads/material_teorico/lnp9798ygzk0o.pdf#page=3). A adaptação preserva a seleção inicial, elimina as alternativas e acrescenta a colisão de somas e a generalização para $k$ de $n$. A última conta da fonte usa 25 no lugar do mínimo 15. O cálculo e a demonstração foram refeitos.
- **41.** Baseada na [OBMEP 2023, segunda fase, nível 3, questão 1, p. 2](https://www.obmep.org.br/provas.htm). A exigência de vizinhança em uma sequência de cartões deu lugar à comparação de conjuntos de múltiplos para todos os pares escolhidos. Os dois problemas de máximo e suas demonstrações pertencem à reformulação.
- **42.** Baseada em Kenneth H. Rosen, *Discrete Mathematics and Its Applications*, 8ª edição, §2.1, exercício 26. A tarefa de reconhecer conjuntos das partes passa a comparar pastas de mesmo tamanho, testar uma regra e provar um critério geral de reconhecimento e unicidade.

### Continuidade e autoria

O [Plano de Estudo Matemático V5.0, Macroestrutura 1](https://github.com/AlanzitoGameplays/plano_estudo_matematico/tree/67718faa6f8a0fc50d4e489aa046fc300b5d0444/macroestruturas/v5.0/macroestrutura_01) fornece os resultados de partida. As questões 9, 10, 21, 33 e 36 retomam e estendem construções do Texto Teórico de 1.3. As questões 43–46 desenvolvem propostas da arquitetura e do roteiro de produção. A 47 contrasta a reconstrução da questão 42 com outra regra de formação da coleção. A 46 retoma os perfis das questões 50 de 1.1 e 43 de 1.2 e a indistinguibilidade do problema dos três filtros de 1.3. O novo trabalho consiste em construir seleções completas e avaliar a contribuição de um critério adicional.

As demais atividades são de elaboração própria para esta prática, com uso de resultados e problemas clássicos, entre eles o limite para famílias de subconjuntos cujos membros se interceptam dois a dois na questão 48. Essa classificação diz respeito à elaboração dos enunciados e das resoluções. Não reivindica ineditismo dos resultados. Nenhuma questão externa foi transcrita como item autêntico.

### Leituras utilizadas

- Richard Hammack. *Book of Proof*, 3ª edição, versão 3.4, §§1.1, 1.3–1.8 e 8.1–8.3. Pertinência, famílias indexadas e organização das provas de inclusão e igualdade.
- Kenneth H. Rosen. *Discrete Mathematics and Its Applications*, 8ª edição, §§2.1–2.2, em especial o exemplo 13 do §2.2. Cobertura das combinações em tabelas de pertinência.
- Gelson Iezzi e Carlos Murakami. *Fundamentos de Matemática Elementar*, vol. 1, 9ª edição, capítulo II, itens 27–32. Terminologia, leitura da inclusão, conjuntos das partes e união.
- Oscar Levin. *Discrete Mathematics: An Open Introduction*, 4ª edição, §5.1, exemplo 5.1.5. Mudanças de nível ao passar de objetos a subconjuntos e a coleções de escolhas.
- OpenStax. *Contemporary Mathematics*, §1.3, exemplos 1.18 e 1.21. Interpretação e construção de diagramas. A distinção entre Euler e Venn segue o mestre do Plano.
- Yuriko Y. Baldin e Aparecida F. da Silva. *Resolução de problemas na sala de aula*, vol. 1, p. 17. Organização de casos para testar a possibilidade de uma construção.
- Dmitri Fomin, Sergey Genkin e Ilia Itenberg. *Mathematical Circles (Russian Experience)*, p. 108. Separação das escolhas por presença de um objeto distinguido.
- Paul Zeitz. *The Art and Craft of Problem Solving*, 2ª edição, §6.2, “Counting Subsets”. Contagem por grupos sem sobreposição.
- George Pólya. *How to Solve It*, 2ª edição, “Working Backwards”, e *Mathematics and Plausible Reasoning*, vol. I, prefácio e capítulo I, §2. Reconstrução a partir de resultados e passagem da observação à prova.
- Imre Lakatos. *Pruebas y refutaciones*, capítulo 1, discussão dos contraexemplos locais e globais. Exame separado de uma inferência e da conclusão pretendida.
- Roger B. Nelsen. *Proofs Without Words: Exercises in Visual Thinking*, introdução. Uso de uma representação para descobrir e explicar uma relação.
