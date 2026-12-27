# 1.1 — Linguagem e Lógica Matemática

*Plano de Estudo Matemático V5.0 · Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático*

**Texto Mestre Teórico · Definitivo e congelado · Aprovado em 27 de dezembro de 2026**

## Parte I — A linguagem das afirmações matemáticas

Escolha um inteiro de 1 a 9, incluindo os extremos. Posso escolher outro inteiro de 1 a 9 de modo que a soma seja 10? Se você escolheu 7, respondo 3. Se escolheu 2, respondo 8. Se escolheu 5, a única resposta que funciona é 5.

Nesse último caso, a palavra *outro* decide a questão. Se significa uma segunda escolha, com repetição permitida, a resposta 5 serve. Se exige um número diferente do primeiro, você descobriu como me impedir de cumprir a promessa. O cálculo é o mesmo nas duas leituras. O que mudou foi a condição que o cálculo precisava satisfazer.

Há ainda uma dificuldade. Se eu tiver de escrever minha resposta num papel antes que você escolha, nem mesmo a permissão de repetir números me salva. Para sua escolha 7 eu precisaria ter escrito 3, e para 2 precisaria ter escrito 8. Convém guardar essas três versões do problema. Ao final poderemos escrever exatamente o que cada uma exige.

### O que uma expressão designa e o que uma afirmação diz

As escritas $10$, $7+3$ e $2\cdot 5$ representam o mesmo número. A escrita $10$ é um **numeral**, uma maneira de escrever o número. Poderíamos designar esse mesmo número pela palavra *dez*. O ponto entre os fatores indica multiplicação. Embora o objeto seja o mesmo, cada escrita torna visível uma informação diferente. Em $7+3$ reconhecemos uma resposta ao jogo. Em $2\cdot 5$ reconhecemos duas parcelas iguais a 5.

Uma **expressão** como $7+3$ designa um objeto. Ao escrever $7+3=10$, afirmamos que as expressões dos dois lados do sinal de igualdade designam o mesmo objeto. Já faz sentido perguntar se acertamos. E faz igualmente sentido perguntar isso a respeito de $7+3=11$, embora tenhamos errado.

Chamaremos de **proposição** aquilo que se afirma e que, sob uma interpretação determinada, é verdadeiro ou falso. Na lógica clássica que utilizaremos, cada proposição tem exatamente um desses dois **valores lógicos**, indicados por V e F. Uma pergunta pode pedir uma informação e uma ordem pode pedir um cálculo. Nenhuma delas, por si só, afirma o resultado.

Considere agora a afirmação “o produto de 37 por 43 é maior que 1 600”. Se ainda estamos calculando, talvez não saibamos classificá-la. Podemos partir de $40\cdot43=1\,720$ e retirar três parcelas de 43. Restam $1\,720-129=1\,591$. A afirmação era falsa desde o início. A incerteza pertencia a quem fazia a conta.

Há uma diferença importante entre esse caso e a frase “o número escolhido é maior que 5”. Se já há um cartão virado para baixo com o número escolhido, a frase tem um valor lógico, ainda que ninguém tenha visto o cartão. Se a escolha está em aberto, falta determinar de que número se fala. Uma maneira de conservar explicitamente essa abertura é escrever $x>5$.

### Uma letra e seus possíveis valores

Uma **variável** é um símbolo ao qual podemos atribuir valores dentre os objetos admitidos no contexto. No jogo, esses objetos são os números inteiros de 1 a 9, incluindo os extremos. Eles formam o **domínio** da variável. Chamamos de **atribuição** a escolha de um valor permitido para cada variável em uso. Uma **expressão literal** como $10-x$ designa a resposta que completa a soma depois de fixarmos $x$. A escrita $10-x>5$ diz algo a respeito dessa resposta.

Chamamos $10-x>5$ de **sentença aberta**. Atribuindo 3 a $x$, obtemos a proposição verdadeira $10-3>5$. Atribuindo 5, obtemos a proposição falsa $10-5>5$. A igualdade no limite importa. O símbolo $>$ exige que o primeiro número seja estritamente maior que o segundo.

Em $x+x=10$, uma única escolha preenche as duas ocorrências de $x$. Seria incorreto preencher uma com 7 e a outra com 3. Em $x+y=10$ temos duas posições que podem receber valores independentemente. Letras distintas permitem valores distintos, mas também permitem $x=y=5$. Para proibir a repetição, precisamos acrescentar $x\ne y$, em que $\ne$ significa “é diferente de”.

Uma tabela de atribuições permite acompanhar separadamente o valor de uma expressão e a verdade de uma condição. As três linhas abaixo registram rodadas escolhidas entre as possíveis. A coluna $10-x$ depende apenas da primeira escolha.

| $x$ | $y$ | $10-x$ | $x+y$ | $x+y=10$ | $x\ne y$ |
|---:|---:|---:|---:|:---:|:---:|
| 7 | 3 | 3 | 10 | V | V |
| 7 | 2 | 3 | 9 | F | V |
| 5 | 5 | 5 | 10 | V | F |

Nas duas primeiras linhas, conservar $x$ mantém fixa a resposta que completaria a soma. O valor escolhido para $y$ decide se essa resposta foi de fato usada. É nesse sentido que uma sentença aberta funciona como **condição** sobre as escolhas.

Mesmo $x=x$ continua sendo uma sentença aberta enquanto $x$ estiver livre, apesar de toda escolha admissível conduzir a uma igualdade verdadeira. A abertura diz respeito à presença de uma posição livre. A variação do valor lógico de uma escolha para outra é uma questão adicional.

Já sabemos formular separadamente duas exigências do jogo. Para expressar a versão em que a repetição é proibida, precisamos dizer que a mesma dupla satisfaz ambas.

## Parte II — Estrutura lógica das afirmações

### Como combinar condições

Fixemos uma dupla de escolhas e abreviemos por $p$ a afirmação de que a soma é 10 e por $q$ a afirmação de que os números são diferentes. Essas letras ocupam o lugar de proposições inteiras. É outra função da escrita literal, distinta daquela que $x$ e $y$ desempenhavam na soma.

A **conjunção** $p\land q$, lida “$p$ e $q$”, exige o cumprimento das duas condições. A dupla $(7,3)$ serve, enquanto $(5,5)$ e $(7,2)$ fracassam por motivos diferentes. Escrevemos uma dupla entre parênteses, com a primeira escolha à esquerda.

Suponha que uma rodada conceda um ponto a quem cumprir pelo menos uma condição. A **disjunção** $p\lor q$, lida “$p$ ou $q$”, exprime essa regra. Trata-se do *ou inclusivo*. A dupla $(7,3)$ continua valendo um ponto. Cumprir as duas condições conta como sucesso. Quantos pontos esse sucesso vale é uma decisão separada.

A **negação** $\neg p$ é verdadeira precisamente quando $p$ é falsa. Negar que a soma seja 10 admite tanto uma soma menor quanto uma soma maior. De modo análogo, negar $x>5$ produz $x\le 5$, onde $\le$ inclui a igualdade. Trocar $>$ por $<$ deixaria o caso 5 sem classificação em nenhuma das duas condições.

Podemos investigar de uma só vez todas as regras anteriores. Uma **tabela-verdade** dispõe em cada linha uma atribuição de valores lógicos às letras, chamada *valoração*. As outras colunas registram os resultados determinados pelos conectivos. Escolhemos um exemplo do jogo para cada linha.

| Dupla | $p$ | $q$ | $\neg p$ | $p\land q$ | $p\lor q$ |
|---|:---:|:---:|:---:|:---:|:---:|
| $(7,3)$ | V | V | F | V | V |
| $(5,5)$ | V | F | F | F | V |
| $(7,2)$ | F | V | V | F | V |
| $(2,2)$ | F | F | V | F | F |

As quatro linhas esgotam as possibilidades lógicas porque a cada um dos dois valores de $p$ correspondem duas possibilidades para $q$. Com uma terceira letra independente, cada linha se desdobraria em duas. Uma tabela com três letras tem, portanto, oito linhas. Com $n$ letras distintas, repetimos $n$ vezes a duplicação, a partir de uma possibilidade inicial sem letras preenchidas. O resultado é $2^n$ linhas, onde a potência indica o produto de $n$ fatores iguais a 2. Repetir uma letra dentro da fórmula não cria uma nova escolha.

É possível que a tabela de atribuições ao jogo tenha muitas rodadas com os mesmos valores de $p$ e $q$. A tabela-verdade reúne essas rodadas numa só linha lógica. A coluna das duplas serve aqui para mostrar que as quatro linhas têm representantes. Se proibíssemos de saída toda dupla de números iguais, restariam apenas representantes com $q$ verdadeira. A operação lógica continuaria definida nas quatro linhas.

Se a regra exigir **exatamente uma** condição, basta retirar da disjunção a primeira linha. Encontramos assim a seguinte fórmula para o *ou exclusivo*.

$$
(p\lor q)\land\neg(p\land q).
$$

A mesma regra pode ser concebida por outro caminho. Podemos aceitar quem cumpra a primeira condição e falhe na segunda, ou quem falhe na primeira e cumpra a segunda. Obtemos $(p\land\neg q)\lor(\neg p\land q)$. As duas construções selecionam exatamente a segunda e a terceira linhas.

### Ler de fora para dentro, calcular de dentro para fora

Uma **fórmula** registra como as partes foram combinadas. Em $\neg(p\land q)$ o último passo da construção foi negar a conjunção inteira. A negação é o **conectivo principal**, e seu efeito se estende a tudo o que está entre parênteses. Em $(\neg p)\land q$ o último passo foi formar uma conjunção. Só $p$ está sob a negação.

Podemos guardar a construção numa **árvore sintática**. A tabela descreve duas árvores por níveis. Cada letra ou conectivo ocupa uma posição chamada nó. A raiz é a operação final. Cada filho é uma parte que entra diretamente nessa operação. Uma negação tem um filho e uma conjunção tem dois.

| Posição na árvore | $\neg(p\land q)$ | $(\neg p)\land q$ |
|---|:---:|:---:|
| Raiz | $\neg$ | $\land$ |
| Filhos da raiz, em ordem | $\land$ | $\neg$, $q$ |
| Filhos do primeiro nó da linha anterior | $p$, $q$ | $p$ |

Na primeira árvore, o caminho de $q$ até a raiz passa pela conjunção e depois pela negação. Na segunda, $q$ entra diretamente na conjunção final. Isso nos diz onde procurar uma diferença.

Para distinguir as fórmulas, procure um caso em que $q$ seja falsa. A primeira será verdadeira, pois já falhou uma exigência. A segunda será falsa, pois ainda exige $q$. Essa busca por uma linha decisiva costuma ser mais informativa que começar a preencher colunas sem saber o que se procura.

O agrupamento também importa quando se combinam operações diferentes. Imagine que $r$ signifique “foi usado um cartão especial”. Em $(p\land q)\lor r$, o cartão dispensa as duas exigências. Em $p\land(q\lor r)$, continua obrigatório somar 10. Com a dupla $(2,2)$ e o cartão, a primeira fórmula dá V e a segunda dá F.

Identificar as partes e o modo de agrupá-las é examinar a **sintaxe** da fórmula. Determinar o que ela significa e em que condições é verdadeira é examinar sua **semântica**. Para ler, começamos pelo conectivo principal. Para calcular, fazemos o percurso inverso, avaliando primeiro as partes das quais ele depende. Adotaremos a convenção de que $\neg$ atua sobre a fórmula imediatamente seguinte, de modo que $\neg p\land q$ significa $(\neg p)\land q$. Usaremos parênteses para tornar explícitas as combinações que possam gerar dúvida.

### Quando duas escritas podem substituir uma à outra

Duas fórmulas são **logicamente equivalentes** quando têm o mesmo valor lógico em todas as valorações das letras envolvidas. Indicaremos essa relação por $\equiv$. As duas descrições do ou exclusivo forneceram o primeiro exemplo. A exigência de todas as valorações é o que permite substituir uma fórmula pela outra mesmo no interior de uma construção maior. Cada conectivo recebe o mesmo valor de entrada que recebia antes.

A negação de uma regra composta oferece um bom teste. Se alguém diz que uma dupla deixou de cumprir as duas exigências em conjunto, sabemos que pelo menos uma falhou. Seria excessivo afirmar que ambas falharam. A dupla $(5,5)$ basta para mostrar o excesso.

| $p$ | $q$ | $\neg(p\land q)$ | $\neg p\lor\neg q$ | $\neg(p\lor q)$ | $\neg p\land\neg q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| V | V | F | F | F | F |
| V | F | V | V | F | F |
| F | V | V | V | F | F |
| F | F | V | V | V | V |

A comparação por pares dá as duas **leis de De Morgan** abaixo.

$$
\neg(p\land q)\equiv\neg p\lor\neg q,
\qquad
\neg(p\lor q)\equiv\neg p\land\neg q.
$$

A segunda lei descreve a falha do ou inclusivo. Para que seja falso que pelo menos uma condição foi cumprida, é preciso que todas tenham falhado.

Considere a faixa $2<x\le 7$. Essa escrita abrevia $(2<x)\land(x\le 7)$. Ficar fora da faixa significa $x\le 2$ ou $x>7$. O teste nos extremos detecta dois erros de uma vez. O 2 deve ficar fora e o 7 deve ficar dentro.

Negar duas vezes recupera o valor inicial, pois V passa a F e volta a V, e o mesmo ocorre em sentido inverso. Assim, $\neg\neg p\equiv p$. Podemos agora obter a segunda lei a partir da primeira. Aplicando a primeira a $\neg p$ e $\neg q$, obtemos $\neg(\neg p\land\neg q)\equiv p\lor q$. Negando os dois lados e eliminando a dupla negação, recuperamos a segunda. Uma tabela que serviu para descobrir duas regularidades também permite perceber que elas estão ligadas.

### Reorganizar uma condição sem alterar seu sentido

A exigência de cumprir todas as condições independe da ordem em que são lidas e de quais duas são agrupadas primeiro. O mesmo vale para cumprir pelo menos uma. São as propriedades **comutativa** e **associativa** de $\land$ e de $\lor$. Podemos ler as duas linhas abaixo como instruções para trocar a ordem e para mudar o agrupamento, respectivamente.

$$
\begin{aligned}
p\land q&\equiv q\land p, &p\lor q&\equiv q\lor p,\\
(p\land q)\land r&\equiv p\land(q\land r), &(p\lor q)\lor r&\equiv p\lor(q\lor r).
\end{aligned}
$$

Repetir uma condição tampouco muda a seleção. Tanto $p\land p$ quanto $p\lor p$ equivalem a $p$. Essa propriedade se chama **idempotência**.

Voltemos ao cartão especial. Se a soma é obrigatória e há duas maneiras de cumprir o restante, podemos descrever separadamente as duas vias de aceitação.

$$
p\land(q\lor r)\equiv(p\land q)\lor(p\land r).
$$

A propriedade **distributiva** explica por que a condição obrigatória reaparece nas duas vias. Para verificar a equivalência sem escrever as oito linhas, fixe primeiro $p$ falsa. Ambos os lados serão falsos. Fixe depois $p$ verdadeira. Ambos se reduzem a $q\lor r$. Esses dois casos cobrem qualquer valor de $q$ e de $r$.

Há uma segunda distributividade, na qual os conectivos trocam de papel.

$$
p\lor(q\land r)\equiv(p\lor q)\land(p\lor r).
$$

Se $p$ é verdadeira, as duas exigências da direita estão satisfeitas. Se é falsa, sobram $q$ e $r$ como exigências simultâneas. Esse modo de verificar uma transformação começa por perguntar qual escolha simplifica mais a fórmula.

Podemos agora trabalhar no interior de uma fórmula. Suponha que a regra aceite uma rodada quando ela cumpre $p$ e pelo menos uma entre $q$ e $r$. Queremos descrever precisamente as recusas. Uma possibilidade é falhar $p$. A outra é perder conjuntamente as duas alternativas. A mesma leitura aparece no cálculo.

$$
\begin{aligned}
\neg\bigl(p\land(q\lor r)\bigr)
&\equiv \neg p\lor\neg(q\lor r)\\
&\equiv \neg p\lor(\neg q\land\neg r)\\
&\equiv (\neg p\lor\neg q)\land(\neg p\lor\neg r).
\end{aligned}
$$

A primeira passagem usa De Morgan na raiz. Na segunda, apenas a parte $\neg(q\lor r)$ é substituída. A disjunção exterior recebe o mesmo valor em cada linha, por isso a troca é segura. A última passagem distribui $\lor$ sobre $\land$. Lida de baixo para cima, a conta revela o que as duas causas de recusa têm em comum. Podemos substituir uma parte inteira da árvore por outra de igual valor em todas as linhas. Uma coincidência em uma rodada isolada não oferece essa garantia.

### O que se pode saber apenas pela forma

A fórmula $p\lor\neg p$ é verdadeira em toda valoração. É uma **tautologia**. A fórmula $p\land\neg p$ é falsa em toda valoração. É uma **contradição**. Já $p\land q$ admite os dois resultados e é uma **contingência**. Essas classificações dizem respeito ao conjunto das linhas da tabela.

Há uma sutileza quando substituímos letras por afirmações matemáticas. Para um número inteiro fixado, sejam $p$ “o número é maior que 7” e $q$ “o número é maior que 2”. A linha V, F da tabela é perfeitamente legítima para duas letras independentes. Nenhum inteiro, porém, realiza essa linha com os significados escolhidos. Acima de 7 já estamos acima de 2.

Com esses significados, a condição $p\land\neg q$ é impossível entre os inteiros. Como forma proposicional, ela é contingente, pois aceita a linha V, F e rejeita, por exemplo, V, V. Há ainda impossibilidades que desaparecem ao ampliar o domínio. A condição $x>9$ não tem solução entre os cartões de 1 a 9 e passa a ter solução se acrescentarmos o 10.

Assim, há duas razões distintas pelas quais nunca encontramos certa combinação. Às vezes a própria forma lógica a exclui. Outras vezes precisamos conhecer os objetos e as relações matemáticas em questão. É justamente a exclusão de uma combinação que está por trás de grande parte dos enunciados que começam com *se*.

## Parte III — Condições e relações matemáticas

### Que caso desmente uma condicional?

Sobre um cartão com um inteiro escrito, alguém afirma “se o número é maior que 7, então é maior que 2”. Para contestar a afirmação, precisaríamos mostrar um cartão que atendesse à primeira condição e falhasse na segunda. Mostrar um cartão com 1 seria inútil. Embora 1 não seja maior que 2, a afirmação só impõe essa exigência quando o número ultrapassa 7.

Na **condicional** $p\to q$, lemos “se $p$, então $q$”. Chamamos $p$ de **antecedente** e $q$ de **consequente**. A interpretação denominada **implicação material** dá à condicional o valor F exatamente quando $p$ é verdadeira e $q$ é falsa. A condicional exclui, portanto, o caso $p\land\neg q$. Já conhecemos os recursos para obter a seguinte equivalência.

$$
(p\to q)\equiv\neg(p\land\neg q)
\equiv\neg p\lor q.
$$

A última passagem usa uma lei de De Morgan e a dupla negação. Para examinar os quatro casos com números, troquemos a ordem das duas condições do cartão. Agora $p$ diz “o número é maior que 2” e $q$ diz “o número é maior que 7”.

| Número | $p$ | $q$ | $p\to q$ | $\neg p\lor q$ |
|---|:---:|:---:|:---:|:---:|
| 9 | V | V | V | V |
| 5 | V | F | F | F |
| Impossível com essas condições | F | V | V | V |
| 1 | F | F | V | V |

A terceira linha pode ser realizada com outros significados. Por exemplo, para o número 3, “é par” é falsa e “é maior que 2” é verdadeira. A tabela da operação lógica deve servir também para esse par de proposições.

As duas linhas de antecedente falso costumam causar estranheza. A dificuldade diminui quando se pergunta o que se pretende registrar. Se $p$ é falsa, já sabemos que a violação $p\land\neg q$ não ocorreu. Por isso a condicional é verdadeira. Quanto ao valor de $q$, as duas linhas dão respostas opostas. **Conhecer a falsidade do antecedente resolve o valor da condicional e deixa em aberto o valor do consequente.**

Essa convenção permite avaliar a condicional só com os valores das partes. Uma frase cotidiana com *se* pode ainda sugerir causa, previsão ou relevância. Uma afirmação sobre o que acontece depois de um evento ou uma garantia fundada em observações exige informação sobre o tempo ou sobre como os fatos foram investigados. Nada disso está codificado em $\to$. A condicional “se $2+2=5$, então $9=3$” é verdadeira na aritmética usual. As duas igualdades continuam falsas.

Há uma consequência útil para a leitura de negações. Da expressão que exclui a violação, segue por dupla negação que

$$
\neg(p\to q)\equiv p\land\neg q.
$$

Quem afirma “se $p$, então não $q$” ainda permite que $p$ seja falsa. Quem nega “se $p$, então $q$” compromete-se com a verdade de $p$.

### Uma linha, um domínio e todas as valorações

Tomemos novamente “se o número é maior que 2, então é maior que 7”. Para o cartão 9, a condicional é verdadeira. Para o cartão 1, também. Bastaria examinar esses dois cartões para encontrar dois motivos diferentes de verdade e ainda assim perder o único tipo de caso que interessa a quem quer contestar a regra geral.

Em toda essa discussão há três perguntas que convém separar.

**Para o número escolhido, a condicional é verdadeira?** Examina-se a linha correspondente. Com o número 9, temos V, V. Isso resolve apenas essa instância.

**A condicional vale para todo número do domínio?** Entre os inteiros de 1 a 9, o número 5 impede uma resposta afirmativa. Se os únicos cartões disponíveis forem 1, 2, 8 e 9, a resposta passa a ser afirmativa. Os dois primeiros ficam fora da hipótese e os dois últimos satisfazem a conclusão. A validade da regra depende das escolhas permitidas.

**A conclusão decorre da hipótese apenas pela forma lógica?** Dizemos que $B$ é **consequência lógica** de $A$ no cálculo proposicional quando toda valoração que torna $A$ verdadeira também torna $B$ verdadeira. Escrevemos $A\models B$. Aqui $A$ e $B$ podem representar fórmulas compostas. O teste consiste em procurar uma valoração que torne $A$ verdadeira e $B$ falsa. Isso equivale a perguntar se $A\to B$ é uma tautologia, pois precisamente essa valoração a tornaria falsa.

Há uma diferença de linguagem entre os dois sinais. $A\to B$ é uma fórmula que recebe V ou F em cada linha. Ao escrever $A\models B$, fazemos uma afirmação **sobre** as fórmulas, examinando todas as linhas. Por isso se diz que $\models$ expressa uma relação metalinguística. Uma única linha pode desmentir essa relação, mas em geral não basta para estabelecê-la.

Por exemplo, $(p\land q)\models p$. Não há como a conjunção ser verdadeira e sua primeira parte ser falsa. Já $p\models q$ falha para letras independentes. A valoração V, F basta.

Retomemos agora a direção original, de “maior que 7” para “maior que 2”. Ela vale para todos os inteiros porque $7>2$ e a ordem dos números é transitiva. Isso quer dizer que, se um número está acima de 7 e 7 está acima de 2, o primeiro está acima de 2. Ao abreviar as duas comparações por letras independentes, apagamos justamente essa informação. A matemática pode garantir uma relação geral que a tabela das letras, isoladamente, não explica.

Um caso extremo ajuda a precisar o significado de consequência. Vale $(p\land\neg p)\models q$ para qualquer letra $q$. Tente construir a linha que desmentiria a relação. Antes mesmo de decidir o valor de $q$, seria preciso tornar $p$ simultaneamente verdadeira e falsa. Não há tal linha. A garantia é **vazia** nesse caso. Ela não fornece uma razão para afirmar $q$ isoladamente. Ao investigar dados, convém perguntar também se existe uma situação em que todos eles possam valer juntos.

### Direção, recíproca e contraposição

Um inteiro é **múltiplo** de um inteiro positivo $d$ quando pode ser escrito como $d$ vezes um inteiro. Por exemplo, $12=4\cdot3$, $0=4\cdot0$ e $-8=4\cdot(-2)$. Um inteiro é **par** quando é múltiplo de 2. Ao separar unidades em pares, pode sobrar uma unidade. Os inteiros dessa segunda forma, escritos como $2k+1$ com $k$ inteiro, são **ímpares**. Na reta dos inteiros, os números $2k$ e $2k+1$ se alternam, inclusive à esquerda do zero.

Para um inteiro $n$, consideremos as condições $P$ “$n$ é múltiplo de 4” e $Q$ “$n$ é par”. Se $n=4k$ para algum inteiro $k$, então $n=2(2k)$. Como $2k$ também é inteiro, temos exatamente o que a definição de par exige. O raciocínio vale para qualquer inteiro que satisfaça a hipótese. É uma justificação geral, inclusive para zero e múltiplos negativos.

Podemos produzir quatro condicionais a partir dessas duas condições. Cada linha abaixo deve ser lida como uma afirmação sobre todos os inteiros.

| Forma | Leitura | Resultado |
|---|---|---|
| Original $P\to Q$ | Todo múltiplo de 4 é par. | Verdadeira pelo argumento anterior. |
| Recíproca $Q\to P$ | Todo par é múltiplo de 4. | Falsa para 6. |
| Inversa $\neg P\to\neg Q$ | Se um inteiro não é múltiplo de 4, ele não é par. | Falsa para 6. |
| Contrapositiva $\neg Q\to\neg P$ | Se um inteiro não é par, ele não é múltiplo de 4. | Verdadeira. |

O número 6 desmente duas linhas porque, em ambas, a violação consiste em ser par sem ser múltiplo de 4. Pelo mesmo motivo, a primeira e a última linhas sempre concordam. A violação da última exige que $Q$ seja falsa e $P$ verdadeira. É exatamente a violação da primeira.

Podemos verificar a **contraposição** sem recorrer à aritmética,

$$
(\neg q\to\neg p)
\equiv\neg\neg q\lor\neg p
\equiv q\lor\neg p
\equiv\neg p\lor q
\equiv(p\to q).
$$

Trocar as posições e negar as duas partes preserva a condição original. Fazer só uma dessas operações produz a outra família de condicionais. Em particular, chamar a inversa de “negação da original” confundiria $\neg p\to\neg q$ com $p\land\neg q$.

A equivalência permite escolher por onde começar uma investigação. Suponha que dois números inteiros tenham soma maior que 20. Queremos saber se pelo menos um é maior que 10. A conclusão oferece duas possibilidades e não sabemos qual escolher. Sua negação, por De Morgan, informa simultaneamente que o primeiro é no máximo 10 e o segundo também. Somando os limites, obtemos uma soma de no máximo 20. Acabamos de estabelecer a contrapositiva. A vantagem veio da troca de uma alternativa por duas informações utilizáveis em conjunto.

### O que basta e o que é indispensável

Quando $P$ garante $Q$ para todos os objetos de um domínio, dizemos que $P$ é **condição suficiente** para $Q$ e que $Q$ é **condição necessária** para $P$. As duas expressões leem a mesma relação a partir de pontos diferentes. A suficiência pergunta o que já garante o resultado. A necessidade pergunta o que não pode faltar se o resultado ocorreu.

Entre os inteiros, ser múltiplo de 4 basta para ser par. Ser par é indispensável para ser múltiplo de 4, pois, pela contrapositiva, a ausência da paridade exigida exclui o múltiplo de 4. Há pares como 6 que não são múltiplos de 4. Logo, ser par não basta para ser múltiplo de 4, e ser múltiplo de 4 tampouco é indispensável para ser par.

Para comparar os quatro regimes, fixemos como objetivo $T$ que um inteiro seja múltiplo de 4. Uma condição $C$ é suficiente quando não há caso com $C$ verdadeira e $T$ falsa. Para a necessidade, procure a falha na direção oposta.

| Condição $C$ sobre o inteiro | Basta para $T$? | É necessária para $T$? |
|---|---|---|
| Ser múltiplo de 8 | Sim, $8k=4(2k)$ | Não, 4 escapa |
| Ser par | Não, 6 escapa | Sim, $4k=2(2k)$ |
| Ser o dobro de um par | Sim, $2(2k)=4k$ | Sim, $4k=2(2k)$ |
| Ser maior que 5 | Não, 6 escapa | Não, 4 escapa |

O próprio 8 satisfaz o objetivo e todas as condições da primeira coluna. Examinar apenas o 8 deixaria os quatro regimes indistinguíveis.

E se uma condição nunca se realiza? Entre os inteiros de 1 a 3, ser múltiplo de 4 é formalmente suficiente para ser maior que 100. Nesse domínio, não há múltiplo de 4 que desminta a regra. Tampouco há um que possamos usar para obter um número maior que 100. A suficiência, sozinha, nada promete sobre a existência de um ponto de partida.

A posição das palavras faz diferença. “$P$ **se** $Q$” apresenta $Q$ como garantia e se escreve $Q\to P$. “$P$ **somente se** $Q$” apresenta $Q$ como requisito e se escreve $P\to Q$. “$P$ sempre que $Q$” tem a direção de “$P$ se $Q$”. Para conferir a tradução, pergunte qual das condições não pode ocorrer sem a outra. Na segunda frase, é impossível ter $P$ sem $Q$.

O domínio pode alterar inclusive essa classificação. Entre os números 3, 4, 7 e 8, a paridade é suficiente para ser múltiplo de 4. Os únicos pares disponíveis são 4 e 8. Ampliar o domínio com o número 6 destrói essa suficiência e preserva a necessidade.

### Duas direções, uma definição e uma caracterização

O **bicondicional** $p\leftrightarrow q$, lido “$p$ se e somente se $q$”, reúne as duas direções em uma conjunção.

$$
(p\leftrightarrow q)\equiv(p\to q)\land(q\to p).
$$

Se os valores diferem, falha a direção que vai da parte verdadeira à falsa. Se coincidem, nenhuma direção falha. Portanto, o bicondicional é verdadeiro inclusive quando as duas partes são falsas. Essa análise também explica a equivalência com $(p\land q)\lor(\neg p\land\neg q)$.

Para $n=3$, tanto “$n$ é par” quanto “$n$ é múltiplo de 4” são falsas. O bicondicional nessa instância é verdadeiro. Já vimos que a instância $n=6$ é falsa. O símbolo $\leftrightarrow$ constrói uma fórmula cujo valor podemos investigar. O símbolo $\equiv$ registra uma relação entre fórmulas. Afirmar $A\equiv B$ no cálculo proposicional equivale a afirmar que $A\leftrightarrow B$ é uma tautologia. Uma linha de concordância fica muito aquém disso.

Quando duas propriedades coincidem em todo um domínio, cada uma é necessária e suficiente para a outra nesse domínio. Essa situação aparece de dois modos na matemática. Uma **definição** fixa o uso de um termo. Uma **caracterização** fornece um critério equivalente cuja adequação precisa ser justificada a partir do que já sabemos.

Definimos um inteiro par pela possibilidade de escrevê-lo como $2k$ com $k$ inteiro. Para inteiros positivos escritos na base dez, há um critério prático. Um número é par se e somente se termina em 0, 2, 4, 6 ou 8. Por que o último algarismo pode decidir sozinho?

Separemos as dezenas completas das unidades. Assim como $347=10\cdot34+7$, qualquer inteiro positivo pode ser escrito como $n=10a+b$, onde $a$ conta as dezenas completas e $b$ é o algarismo das unidades. Para um número de um algarismo, $a=0$.

Se $b$ é par, escrevemos $b=2k$. Então $n=10a+2k=2(5a+k)$ é par. Isso mostra que o algarismo indicado basta. Na outra direção, se $n=2m$, então $b=n-10a=2(m-5a)$ também é par. Isso mostra que o algarismo indicado é necessário. Entre os dez algarismos, precisamente 0, 2, 4, 6 e 8 são pares.

A propriedade decisiva das dezenas foi $10a=2(5a)$. O argumento explica por que podemos descartar as dezenas completas e por que uma simples lista de exemplos terminados em 8 não justificaria o critério inteiro.

Vale reunir as convenções num único caso. A igualdade $10=2\cdot5$ compara números. O bicondicional “10 é par se e somente se 10 termina em algarismo par” compara os valores de duas proposições. A caracterização que demonstramos vale para cada inteiro positivo porque conhecemos o papel das dezenas. Abreviar as duas propriedades por letras independentes $p$ e $q$ não autoriza escrever $p\equiv q$ nem $p\models q$. Já $(p\leftrightarrow q)\models(p\to q)$ decorre da própria estrutura do bicondicional, quaisquer que sejam as proposições.

### O que os dados realmente determinam?

*Adaptação da questão 20, nível 1, primeira fase da OBMEP 2012, consultada em Baldin e Silva, parte 3, §3.1, p. 46. Mantivemos as relações numéricas e substituímos as alternativas por perguntas abertas sobre o comprador, a quantidade e o papel dos dados.*

Três casais compraram livros. Cada marido comprou quatro livros além da quantidade comprada por sua esposa. Bianca comprou três livros. Lorena e Cláudia compraram, cada uma, mais que Bianca. Vitor superou a quantidade de Lorena em três livros, e Pedro superou a de Cláudia em cinco. É possível identificar quem comprou mais livros? É possível determinar quantos livros essa pessoa comprou?

O marido de Bianca comprou sete. Ele é o único marido com essa quantidade, pois as outras duas esposas compraram mais que três. Pedro comprou pelo menos nove, já que Cláudia comprou pelo menos quatro. Além disso, ele não pode ser marido de Cláudia, pois a diferença entre suas compras foi cinco. Resta Lorena como esposa de Pedro.

Agora uma mesma quantidade admite duas descrições. Pedro comprou quatro a mais que Lorena e cinco a mais que Cláudia. Portanto, Lorena comprou um a mais que Cláudia. Vitor, que comprou três a mais que Lorena, comprou quatro a mais que Cláudia. Como as três mulheres compraram quantidades distintas, identificamos também a esposa de Vitor.

Lorena foi a mulher que mais comprou. Somar quatro às três quantidades preserva sua ordem, de modo que Pedro foi quem mais comprou entre os maridos e superou também todas as mulheres. Ainda resta a pergunta numérica. Examinemos duas distribuições completas.

| Bianca | Cláudia | Lorena | Marido de Bianca | Vitor | Pedro |
|---:|---:|---:|---:|---:|---:|
| 3 | 4 | 5 | 7 | 8 | 9 |
| 3 | 8 | 9 | 7 | 12 | 13 |

As duas linhas respeitam todos os dados e discordam sobre a quantidade comprada por Pedro. São suficientes para excluir uma resposta numérica única. Para garantir que Pedro sempre vence, usamos outro tipo de justificativa. Partimos das relações que qualquer distribuição admissível precisa respeitar. Antes de prosseguir, releia a solução sem o dado sobre Vitor. Em que ponto ele se torna indispensável para descobrir o vencedor?

Na verdade, quando chegamos à compra de Pedro, já podemos dispensar esse dado. Sabemos que Pedro é marido de Lorena. A diferença de um livro entre Lorena e Cláudia, junto com a comparação com Bianca, torna Lorena a maior compradora entre as mulheres. Isso basta para identificar Pedro. O dado de Vitor permite nomear outro casal, mas a pergunta sobre o vencedor já estava resolvida.

E se retirarmos, em vez disso, a informação conjunta de que Lorena e Cláudia superaram Bianca? Mantenha inclusive o dado sobre Vitor. Cláudia pode ter comprado 1 livro e Lorena, 2. Seus maridos Vitor e Pedro teriam comprado, respectivamente, 5 e 6. Bianca, com 3, teria por marido o comprador de 7 livros. Agora ele vence. As duas distribuições anteriores continuam possíveis. Assim, ao retirar essa informação conjunta, a identidade do vencedor deixa de estar determinada. O teste de dispensabilidade depende da conclusão procurada e dos demais dados conservados.

Essa diferença entre *alguma distribuição* e *toda distribuição* pede uma linguagem própria.

## Parte IV — Generalidade, existência e quantificação

### De uma condição a uma afirmação sobre o domínio

Escrevamos $P(x)$ para “$x$ é par” e $R(x,y)$ para “$x+y=10$”. O que se repete nessas expressões é uma estrutura com lugares a preencher. Um **predicado** de uma variável expressa uma propriedade. Um predicado de duas ou mais variáveis expressa uma relação entre objetos. Em $R(7,3)$, os parênteses indicam quais valores ocupam, na ordem, as posições de $x$ e $y$. A ordem pode importar mesmo quando neste exemplo a soma permite trocar as parcelas. Se $S(x,y)$ significa $x<y$, então $S(3,7)$ é verdadeira e $S(7,3)$ é falsa.

A **interpretação** fixa o domínio de discurso e o significado dos símbolos usados. Uma **atribuição** escolhe, nesse domínio, valores para as variáveis livres. Podemos manter a interpretação de $S$ e mudar apenas a atribuição, como acabamos de fazer. Também podemos mudar o domínio e conservar o significado usual de $<$.

Usemos de início o domínio formado por 2, 4 e 6. A afirmação de que todos são pares exige a verdade de $P(2)\land P(4)\land P(6)$. A afirmação de que existe um par exige a verdade de $P(2)\lor P(4)\lor P(6)$. Ambas são verdadeiras. Se trocarmos 6 por 7, só a primeira deixa de ser verdadeira.

Os **quantificadores** exprimem essas duas maneiras de percorrer um domínio. Fixado o domínio, escrevemos

$$
\forall x\,P(x)
\qquad\text{e}\qquad
\exists x\,P(x).
$$

O quantificador **universal** $\forall$ lê-se “para todo”. A primeira fórmula é verdadeira quando cada escolha admissível satisfaz o predicado. O quantificador **existencial** $\exists$ lê-se “existe pelo menos um”. A segunda é verdadeira quando alguma escolha admissível satisfaz o predicado. Várias escolhas bem-sucedidas são perfeitamente compatíveis com a existência.

Para indicar o domínio junto à variável, escreveremos, por exemplo, $\forall x\in D\,P(x)$ e $\exists x\in D\,P(x)$. O símbolo $\in$ significa “pertence a”, e $D$ é um nome dado à coleção de objetos permitidos. A escrita $D=\{2,4,6\}$ enumera esses objetos entre chaves. Nesta exposição trabalharemos com domínios não vazios.

Nos domínios finitos, as conjunções e disjunções acima explicam como eliminar os quantificadores por enumeração completa. Para os inteiros, nenhuma lista finita dá conta de todos os casos. A condição de verdade permanece perfeitamente determinada. O que precisamos reconsiderar é como justificá-la.

### O que ficou livre?

Na fórmula $\exists y\,(x+y=10)$, o quantificador determina como considerar $y$. Dizemos que a ocorrência de $y$ na igualdade está **ligada** por $\exists y$. A ocorrência de $x$ continua **livre**. A pergunta que resta é se o valor atribuído a $x$ admite algum complemento no domínio.

Se trabalhamos com os inteiros positivos $1,2,3,\ldots$, para $x=7$ existe o complemento 3. Para $x=10$ precisaríamos de zero, que está excluído. Ao passar para todos os inteiros, incluindo zero e os negativos, todo $x$ admite $y=10-x$. A mudança de domínio alterou a resposta sem mudar a igualdade.

O **alcance** de um quantificador delimita a parte da fórmula em que ele liga as ocorrências da variável. É mais preciso falar em ocorrências livres e ligadas porque uma mesma letra pode aparecer nas duas situações. Compare, sobre os inteiros positivos,

$$
\bigl(\exists x\,(x<3)\bigr)\land(x>5)
\qquad\text{e}\qquad
\exists x\,\bigl((x<3)\land(x>5)\bigr).
$$

Na primeira escrita, podemos trocar o $x$ ligado por uma letra nova e escrever $(\exists t\,(t<3))\land(x>5)$. A primeira parte é verdadeira graças a $t=1$. O resultado da conjunção depende do $x$ livre e será verdadeiro, por exemplo, para $x=8$. Na segunda escrita, um só número teria de cumprir as duas desigualdades. A fórmula é fechada e falsa.

Uma fórmula é **fechada** quando não há ocorrências livres de variáveis. Fixada a interpretação, ela exprime uma proposição. A troca de uma letra ligada por uma letra nova preserva o sentido se trocarmos exatamente as ocorrências que o quantificador liga. A precaução com a letra nova evita um erro sério. Em $\exists y\,(x+y=10)$, substituir $y$ por $x$ produziria $\exists x\,(x+x=10)$ e faria desaparecer a escolha independente que ainda estava em aberto.

Esse acidente recebe o nome de **captura**. Para perceber o dano, mantenha o domínio dos inteiros positivos e atribua 10 ao $x$ livre. A fórmula inicial é falsa, pois falta o zero. A escrita com a captura é verdadeira graças ao 5. Uma renomeação segura seria $\exists t\,(x+t=10)$. Mudamos juntos o nome no quantificador e a ocorrência que ele liga, usando uma letra ausente da fórmula.

Há outra maneira, deliberada, de fazer desaparecer a posição livre. Podemos fechar a fórmula inteira com um quantificador. Entre os inteiros positivos, $\exists x\,\exists y\,(x+y=10)$ é verdadeira pela dupla $(7,3)$. Já $\forall x\,\exists y\,(x+y=10)$ é falsa pelo caso $x=10$. As duas escritas preservam a distinção entre as parcelas. O que mudou foi a extensão da promessa feita sobre a primeira.

### O alcance de uma verificação

Nos inteiros positivos, investiguemos a afirmação “existe um número que, multiplicado por si mesmo, dá 49”. A escrita $x^2$ abrevia $x\cdot x$. Para estabelecer $\exists x\,(x^2=49)$, basta apresentar 7 e verificar $7^2=49$. Chamamos 7 de **testemunha** da existência. Diremos também que esse valor é um **testemunho**. A questão de saber se há outro testemunho exige trabalho adicional.

Para contestar $\forall x\,(x^2> x)$ no mesmo domínio, basta apresentar 1, pois $1^2=1$. Esse valor é um **contraexemplo**. A igualdade, novamente, decide um caso de fronteira. Poderíamos ter conferido um milhão de números consecutivos a partir de 2 sem descobrir a falha.

O fracasso em 1 sugere a conjectura de que $x^2>x$ para todo inteiro positivo maior que 1. A palavra **conjectura** indica que temos uma afirmação candidata e ainda buscamos uma justificação. Para justificá-la, interpretemos $x^2$ como uma soma de $x$ parcelas iguais a $x$. A primeira já vale $x$ e, como $x>1$, existe pelo menos mais uma parcela positiva. Logo a soma ultrapassa $x$. Nenhum valor particular foi privilegiado. Essa é a passagem da observação para uma demonstração geral.

O trabalho necessário depende ao mesmo tempo da forma da afirmação e do que queremos estabelecer.

| Afirmação | Para estabelecer sua verdade | Para estabelecer sua falsidade |
|---|---|---|
| $\forall x\,P(x)$ | Justificar $P$ para todos os casos admissíveis. | Exibir ou garantir um caso em que $P$ falha. |
| $\exists x\,P(x)$ | Exibir ou garantir um caso em que $P$ vale. | Justificar que $P$ falha em todos os casos admissíveis. |

A expressão “garantir um caso” merece atenção. Imagine três cartões, cada qual marcado com um inteiro que não vemos. Existem dois cartões cujos números têm a mesma paridade. Se os dois primeiros já têm a mesma paridade, terminamos. Caso contrário, um é par e o outro é ímpar, e o terceiro combina com algum deles. Sabemos que existe uma dupla adequada sem poder apontar, antes de olhar, uma dupla fixa que funcione sempre.

### Quantas respostas há e o que sabemos delas?

Esconda agora os números 2, 4 e 7, um em cada cartão, e embaralhe os cartões. Há exatamente um cartão de número ímpar. Sabemos disso antes de virá-los, mas ainda não podemos apontar sua posição. Em cada arranjo, uma única posição serve. Ao passar de um arranjo compatível com os dados a outro, essa posição pode mudar. O que está determinado pelos dados é a quantidade de posições vencedoras. A identificação da posição exige mais informação.

Para a propriedade “conter um número par”, podemos garantir a existência e até indicar dois valores que servem. A unicidade é falsa. Essas duas situações sugerem separar as exigências contidas em “existe exatamente um”.

Considere uma propriedade $P$ e deixe $x$ e $y$ percorrerem o mesmo domínio. Se encontramos uma testemunha $x$, o que falta garantir? Que qualquer candidato $y$ que também satisfaça $P$ seja o próprio $x$. As duas exigências cabem na fórmula

$$
\exists x\,\bigl(P(x)\land\forall y\,(P(y)\to y=x)\bigr).
$$

A primeira parte da conjunção impede que escolhamos como referência um objeto que não serve. A segunda exclui uma testemunha distinta. Se houvesse duas, qualquer que fosse a escolhida para $x$, a outra desmentiria a condicional. Reciprocamente, se existe uma só testemunha, basta escolhê-la para $x$ e cada candidato que servir terá de coincidir com ela. Escrevemos **$\exists! x\,P(x)$** como abreviação dessa afirmação.

Poderíamos exigir apenas que quaisquer duas testemunhas fossem iguais?

$$
\forall x\,\forall y\,\bigl((P(x)\land P(y))\to x=y\bigr).
$$

Essa condição diz que há **no máximo uma**. Entre os cartões 2, 4 e 7, tome $P$ como “conter o número 9”. Não há duas testemunhas distintas, pois sequer há uma. A última fórmula é verdadeira e a existência única é falsa. Em breve veremos por que a condicional permite exatamente esse caso.

### Como negar uma generalização

No domínio $D=\{2,4,6\}$, negar que todos os números satisfazem $P$ equivale a negar a conjunção $P(2)\land P(4)\land P(6)$. Pelas leis de De Morgan, obtemos $\neg P(2)\lor\neg P(4)\lor\neg P(6)$. Basta uma falha. Se, em vez disso, negarmos a existência de um número que satisfaz $P$, teremos de negar cada alternativa.

A enumeração sugere duas equivalências que valem também em domínios infinitos.

$$
\neg\bigl(\forall x\,P(x)\bigr)\equiv\exists x\,\neg P(x),
\qquad
\neg\bigl(\exists x\,P(x)\bigr)\equiv\forall x\,\neg P(x).
$$

Agora $\equiv$ compara fórmulas em todas as interpretações admissíveis e, se houver variáveis livres, em todas as atribuições a elas. A justificativa geral vem diretamente do significado dos quantificadores. A exigência universal fracassa precisamente quando há um objeto que a viola. A existência fracassa precisamente quando nenhum objeto serve. Nenhuma das duas explicações depende de terminar uma lista.

Assim, “nem todos são pares” admite uma coleção com pares e ímpares. “Nenhum é par” exclui qualquer par. A coleção formada por 2 e 3 separa as duas afirmações.

Também podemos negar a unicidade. Se a afirmação “existe exatamente um” falha, ou ninguém serve, ou alguém serve e encontramos outra testemunha distinta. De fato, havendo uma primeira testemunha, se todas as que servissem coincidissem com ela, teríamos unicidade. Em símbolos,

$$
\neg(\exists! x\,P(x))
\equiv
\bigl(\forall x\,\neg P(x)\bigr)
\lor
\bigl(\exists x\,\exists y\,(P(x)\land P(y)\land x\ne y)\bigr).
$$

A primeira alternativa explica por que “existem pelo menos dois” seria uma negação incompleta.

### Restringir uma regra e procurar uma exceção

Como escrever “todo múltiplo de 4 é par” se o domínio inclui todos os inteiros? Com $M(n)$ para “$n$ é múltiplo de 4” e $P(n)$ para “$n$ é par”, a forma correta é

$$
\forall n\,\bigl(M(n)\to P(n)\bigr).
$$

O quantificador percorre todos os inteiros. A condicional faz com que apenas os múltiplos de 4 possam violar a regra. Se escrevêssemos $\forall n\,(M(n)\land P(n))$, estaríamos exigindo de cada inteiro que fosse múltiplo de 4 e par. O número 2 já desmentiria esse enunciado.

Ao procurar *algum múltiplo de 4 que seja par*, precisamos de $\exists n\,(M(n)\land P(n))$. O número 8 serve. O que aconteceria com $\exists n\,(M(n)\to P(n))$? O número 3 já tornaria a condicional verdadeira por ter antecedente falso. Esse suposto testemunho não é sequer múltiplo de 4. A troca de conectivo mudou o problema.

A distinção é especialmente clara se não houver objetos do tipo procurado. Entre os números 1, 2 e 3, todo múltiplo de 4 é par, pois não há múltiplo de 4 que viole a exigência. Dizemos que a universal é **verdadeira por vacuidade**. A afirmação existencial de que há nesse domínio um múltiplo de 4 par é falsa. Um domínio pode ser não vazio e ainda assim ninguém satisfazer a hipótese de uma regra.

Nesse mesmo domínio, “todo múltiplo de 4 é ímpar” também é verdadeira por vacuidade. Para as duas regras, a procura de uma violação para no mesmo ponto. Falta um múltiplo de 4. Se acrescentarmos o cartão 4, passamos a ter uma primeira oportunidade de confrontar as conclusões. A primeira regra continua verdadeira e a segunda cai. A existência de um caso ao qual a regra se aplique é uma exigência adicional que podemos formular separadamente.

Podemos agora descobrir a forma exata de um contraexemplo a qualquer regra desse tipo. Primeiro negamos a universal. Em seguida, negamos a condicional que ficou dentro dela.

$$
\begin{aligned}
\neg\bigl(\forall x\,(A(x)\to B(x))\bigr)
&\equiv\exists x\,\neg(A(x)\to B(x))\\
&\equiv\exists x\,\bigl(A(x)\land\neg B(x)\bigr).
\end{aligned}
$$

O mesmo objeto tem de atender à hipótese e violar a conclusão. Para desmentir “todo par é múltiplo de 4”, apresentar 8 como exemplo de par e 3 como exemplo de número que não é múltiplo de 4 seria inútil. Precisamos reunir as duas características em um único número, como 6.

### A ordem das escolhas

Voltemos ao jogo inicial com $D=\{1,2,3,4,5,6,7,8,9\}$. Por enquanto a repetição é permitida. Comparemos as promessas

$$
\forall x\in D\,\exists y\in D\,(x+y=10)
\qquad\text{e}\qquad
\exists y\in D\,\forall x\in D\,(x+y=10).
$$

Na primeira, para cada escolha de $x$ deve haver uma resposta $y$. A regra $y=10-x$ resolve o problema inteiro. Como $x$ vai de 1 a 9, o complemento vai de 9 a 1 e nunca sai do domínio. Além disso, $x+(10-x)=10$. Verificar que a resposta é admissível foi tão necessário quanto verificar a soma.

Na segunda, deve existir uma resposta $y$ que sirva para todas as escolhas de $x$. Se $x=1$, essa resposta teria de ser 9. Se $x=2$, teria de ser 8. Uma única resposta não pode cumprir ambas as exigências.

Para enxergar a diferença, reduzamos o tabuleiro aos números de 3 a 7, que continuam contendo seus respectivos complementos. As linhas indicam a primeira escolha $x$ e as colunas a resposta $y$, ambas entre 3 e 7. Uma marca ✓ significa que $x+y=10$ e um ponto · significa que a igualdade falha.

| $x$ por linha, $y$ por coluna | 3 | 4 | 5 | 6 | 7 |
|---|:---:|:---:|:---:|:---:|:---:|
| 3 | · | · | · | · | ✓ |
| 4 | · | · | · | ✓ | · |
| 5 | · | · | ✓ | · | · |
| 6 | · | ✓ | · | · | · |
| 7 | ✓ | · | · | · | · |

Ler $\forall x\,\exists y$ significa procurar alguma marca em cada linha. Ler $\exists y\,\forall x$ significa procurar uma coluna inteiramente marcada. Há uma marca por linha e nenhuma coluna completa. Há também uma marca por coluna, mas esse fato responde a uma terceira pergunta, $\forall y\,\exists x$. Trocar os nomes dos eixos sem acompanhar os quantificadores pode esconder a diferença que queremos estudar.

Em geral, as duas escolhas podem ter domínios diferentes. Fixemos $D$ para $x$ e $E$ para $y$. As promessas são

$$
\forall x\in D\,\exists y\in E\,R(x,y)
\qquad\text{e}\qquad
\exists y\in E\,\forall x\in D\,R(x,y).
$$

Na primeira, a escolha de $y$ **pode depender** de $x$. Não é obrigatório que varie. Uma coluna completa também forneceria uma marca em cada linha. Por isso a segunda forma garante a primeira, com os mesmos domínios e a mesma relação. A recíproca falha, como mostrou o tabuleiro.

A palavra *uma* na expressão “uma resposta comum” merece cuidado. Tome $D=\{1,2\}$, $E=\{2,3,4\}$ e a condição $x<y$. Tanto 3 quanto 4 servem para todos os valores de $x$. Há duas colunas completas. Em uma partida basta comprometer-se com uma delas. Compare com o tabuleiro da soma 10. Cada linha tinha uma única resposta, mas não havia uma resposta comum. Ter exatamente uma marca por linha não garante uma coluna completa. E uma coluna completa não impede que uma linha tenha várias marcas.

Essa leitura em termos de escolhas descreve uma dependência lógica. A ordem de efetuar as contas é livre. Podemos até calcular antecipadamente uma tabela de respostas para todos os valores de $x$. Ter uma tabela pronta ainda é diferente de ter uma única resposta pronta.

Se ambos os quantificadores forem universais, $\forall x\,\forall y\,R(x,y)$ exige que todas as duplas sirvam, qualquer que seja a ordem de inspeção. Se ambos forem existenciais, $\exists x\,\exists y\,R(x,y)$ pede alguma dupla que sirva. Nesses dois casos podemos permutar os quantificadores mantendo cada variável com seu domínio fixo. Permutar os quantificadores não troca as posições das letras em $R(x,y)$.

Veja o que se conserva quando $D=\{1,2\}$, $E=\{3,4\}$ e $R(a,b)$ significa $a<b$ entre inteiros. As escritas

$$
\forall x\in D\,\forall y\in E\,R(x,y)
\qquad\text{e}\qquad
\forall y\in E\,\forall x\in D\,R(x,y)
$$

percorrem as quatro duplas $(1,3),(1,4),(2,3),(2,4)$ em ordens diferentes. Todas satisfazem a condição. Com dois existenciais, a dupla $(1,3)$ bastaria em qualquer ordem. Se mantivermos os domínios e escrevermos $R(y,x)$, a comparação passa a ser $y<x$. Nenhuma das quatro duplas a satisfaz. É a posição ocupada dentro do predicado que decide qual número deve ser menor.

### Como fracassa uma escolha dependente

Se alguém promete que toda linha tem uma marca, o que precisamos encontrar para desmenti-lo? Uma linha inteiramente vazia. Escolhemos essa linha uma vez e precisamos mostrar que cada coluna falha nela. Mantendo fixos os domínios de $x$ e $y$, a transformação é

$$
\begin{aligned}
\neg\bigl(\forall x\,\exists y\,R(x,y)\bigr)
&\equiv \exists x\,\neg\bigl(\exists y\,R(x,y)\bigr)\\
&\equiv \exists x\,\forall y\,\neg R(x,y).
\end{aligned}
$$

Reintroduzamos a proibição de repetir o número, no domínio original de 1 a 9. A promessa passa a ser

$$
\forall x\in D\,\exists y\in D\,
\bigl((x+y=10)\land(x\ne y)\bigr).
$$

No tabuleiro reduzido, a proibição apaga a marca central. Para concluir que há uma falha no jogo completo, precisamos garantir que as colunas omitidas tampouco salvam a linha 5. A igualdade $5+y=10$ força $y=5$, e essa é justamente a resposta proibida.

Neguemos a promessa inteira, mantendo $D$ como domínio de ambas as variáveis. A negação de “para todo $x$” introduz “existe um $x$”. A negação de “existe um $y$” introduz “para todo $y$”. Só então chegamos às condições da dupla,

$$
\begin{aligned}
&\exists x\,\forall y\,\neg\bigl((x+y=10)\land(x\ne y)\bigr)\\
&\qquad\equiv\exists x\,\forall y\,\bigl((x+y\ne10)\lor(x=y)\bigr).
\end{aligned}
$$

O testemunho $x=5$ permite ler a disjunção quase como uma descrição da rodada. Se a resposta é 5, há repetição. Se é diferente de 5, a soma falha. Mostrar apenas a dupla fracassada $(5,4)$ seria insuficiente. A negação exige uma linha inteira sem solução.

Compare com a negação de uma resposta uniforme,

$$
\neg\bigl(\exists y\,\forall x\,R(x,y)\bigr)
\equiv\forall y\,\exists x\,\neg R(x,y).
$$

No tabuleiro, cada coluna precisa ter pelo menos um ponto. Esses pontos podem estar em linhas diferentes. A própria tabela dos números de 3 a 7, antes de apagar a marca central, exibe uma falha em cada coluna sem ter uma única linha vazia.

Aqui precisamos derrotar cada candidato a resposta fixa. Para a soma 10, mesmo com repetição permitida, basta escolher $x=1$ sempre que $y\ne9$ e escolher $x=2$ quando $y=9$. A escolha que frustra a promessa pode agora depender da resposta anunciada.

### Quando o tabuleiro não termina

Tomemos como domínio os inteiros positivos e como relação $R(x,y)$ a desigualdade $x<y$. Cada número tem um sucessor, de modo que $\forall x\,\exists y\,(x<y)$ é verdadeira. O testemunho $y=x+1$ funciona qualquer que seja $x$.

A afirmação $\exists y\,\forall x\,(x<y)$ pede um inteiro positivo maior que todos os inteiros positivos, inclusive ele próprio. Para cada candidato $y$, tomar $x=y$ basta para violar a desigualdade estrita.

Seria esse fracasso apenas um efeito do sinal estrito? Troquemos $<$ por $\le$. Agora $x=y$ deixa de ser uma objeção. Num domínio finito como os inteiros de 1 a 9, a escolha $y=9$ resolve $\exists y\,\forall x\,(x\le y)$. Nos inteiros positivos, para qualquer $y$ proposto, escolhemos $x=y+1$. Obtemos $x>y$. Acabamos de estabelecer

$$
\forall y\,\exists x\,(x>y),
$$

que é exatamente a negação da existência de um maior inteiro positivo. A mesma operação de somar uma unidade havia produzido um testemunho para a primeira afirmação. Agora produz uma objeção a cada candidato. O papel de uma construção matemática depende da afirmação que estamos investigando.

### Investigação integradora — O jogo dos complementos

O número 10 parecia especial porque era a soma procurada. Podemos investigar o que aconteceria se mudássemos ao mesmo tempo o tamanho do tabuleiro e o alvo.

Fixemos um inteiro positivo $N$. Os números disponíveis são os inteiros de 1 até $N$, que reunimos na escrita $D_N=\{1,2,\ldots,N\}$. Os pontos indicam que seguimos de um em um até $N$. Se $N=1$, a lista contém somente o 1. Seja $s$ um inteiro escolhido como alvo. Antes de tentar uma regra geral, experimente escolher um alvo que funcione num tabuleiro de quatro números. Depois tente conservar o alvo ao acrescentar o 5. Qual primeira escolha torna essa tentativa mais difícil?

#### Modalidade A — Responder depois, com repetição

Com repetição permitida, queremos caracterizar os alvos para os quais toda primeira escolha tem resposta. Abreviemos essa propriedade por

$$
A_N(s)\colon\quad
\forall x\in D_N\,\exists y\in D_N\,(x+y=s).
$$

Se $N=3$, os alvos possíveis para $x=1$ são 2, 3 e 4. Para $x=2$, são 3, 4 e 5. Para $x=3$, são 4, 5 e 6. Só o 4 aparece nas três listas. No jogo inicial, $N=9$ e o alvo 10 funcionava. Esses casos sugerem $s=N+1$. Há duas questões distintas. Esse alvo sempre funciona? Algum outro também pode funcionar?

Comecemos pela segunda. Se a promessa é cumprida, ela vale em particular para $x=1$. Mesmo escolhendo a maior resposta disponível, a soma não ultrapassa $1+N$. Logo $s\le N+1$. A promessa vale também para $x=N$. Mesmo escolhendo a menor resposta, a soma é pelo menos $N+1$. Logo $s\ge N+1$. As duas condições forçam $s=N+1$.

Esse argumento usou apenas as extremidades. Ele eliminou todos os demais alvos, mas ainda precisamos garantir que nenhum número intermediário fique sem resposta. Suponhamos, então, $s=N+1$ e escolhamos um $x$ qualquer entre 1 e $N$. Tomemos

$$
y=N+1-x.
$$

Como $x\le N$, sobra pelo menos 1. Como $x\ge1$, sobra no máximo $N$. Assim $y$ é um inteiro permitido e $x+y=N+1$. Isso completa a justificação das duas direções da caracterização.

$$
A_N(s)\leftrightarrow\ (s=N+1).
$$

O bicondicional vale para todo inteiro positivo $N$ e todo alvo inteiro $s$. As extremidades revelaram a condição necessária. A construção do complemento estabeleceu a suficiência.

Há um ganho adicional. A resposta construída é única para cada $x$. Duas respostas distintas teriam uma delas maior que a outra e, ao somar o mesmo $x$ a ambas, as somas continuariam diferentes. Para $N=4$, as respostas em ordem são 4, 3, 2 e 1. O alvo 5 deixa de funcionar quando acrescentamos a primeira escolha 5, pois ela precisaria da resposta 0.

#### Modalidade B — Responder depois, sem repetição

Observe o que acontece ao ordenar as respostas dos jogos com quatro e cinco números, cada qual com seu alvo da modalidade A.

| $N$ | Alvo | Primeiras escolhas, em ordem | Complementos na mesma ordem |
|---:|---:|---|---|
| 4 | 5 | 1, 2, 3, 4 | 4, 3, 2, 1 |
| 5 | 6 | 1, 2, 3, 4, 5 | 5, 4, 3, 2, 1 |

A inversão da ordem deixa uma posição imóvel na segunda lista. Seria possível deslocá-la trocando o alvo?

Se a repetição for proibida, a soma ainda precisa ser $N+1$, pois toda resposta sem repetição também é uma resposta no jogo anterior. Para esse alvo, a única ameaça é que o complemento de algum número seja ele próprio. Isso ocorre exatamente quando $x+x=N+1$.

Se $N$ é par, $N+1$ é ímpar e não pode ser a soma de duas parcelas inteiras iguais. Todos os complementos são permitidos. Se $N$ é ímpar, podemos escrevê-lo como $2k+1$, com $k$ inteiro não negativo. Então $N+1=2(k+1)$ e o número central $k+1$ está entre 1 e $2k+1$. Sua única resposta é ele próprio. Isso inclui o caso extremo $N=1$.

A caracterização completa, para todo inteiro positivo $N$ e todo inteiro $s$, é a seguinte.

$$
\begin{aligned}
&\Bigl[\forall x\in D_N\,\exists y\in D_N\,
\bigl((x+y=s)\land(x\ne y)\bigr)\Bigr]\\
&\qquad\leftrightarrow\quad
\bigl((s=N+1)\land(N\text{ é par})\bigr).
\end{aligned}
$$

Para ler a última fórmula, mantenha $N$ e $s$ fixos enquanto percorre as escolhas de $x$ e $y$. À esquerda está uma promessa sobre todas as rodadas possíveis. À direita, duas verificações sobre o jogo antes mesmo de começar. Com nove números, nenhum alvo supera a proibição de repetir. Com oito, o alvo 9 funciona e é o único.

#### Modalidade C — Fixar a resposta antes, com repetição

Devolvamos a permissão de repetir. Desta vez, escreva $y$ em segredo antes que o primeiro número seja escolhido. Será que algum dos jogos que acabamos de resolver permite cumprir essa promessa mais forte?

Para $N=2$ e alvo 3, a tabela de respostas já está pronta. A escolha 1 pede 2 e a escolha 2 pede 1. Podemos saber antecipadamente como responder a cada lance e ainda assim não conseguir escrever um único número que atenda a ambos.

O obstáculo independe do alvo. Se $N\ge 2$, então 1 e 2 são primeiras escolhas permitidas. A resposta fixa teria de satisfazer simultaneamente

$$
1+y=s\qquad\text{e}\qquad 2+y=s.
$$

A segunda soma excede a primeira em uma unidade, qualquer que seja $y$. Portanto, a promessa exige $N=1$. Nesse único tabuleiro restante, só podemos jogar $x=1$ e $y=1$. O alvo precisa ser 2 e, se for 2, a resposta fixa 1 serve. Concluímos que

$$
\Bigl[\exists y\in D_N\,\forall x\in D_N\,(x+y=s)\Bigr]
\leftrightarrow
\bigl((N=1)\land(s=2)\bigr).
$$

Compare os dois menores tabuleiros. Com um número e alvo 2, a resposta fixa funciona e a proibição de repetir torna o jogo impossível. Com dois números e alvo 3, podemos sempre responder sem repetir e nenhuma resposta fixa funciona. As duas exigências restringem a modalidade A de maneiras diferentes.

A pergunta inicial parecia pedir uma conta. A conta $y=s-x$ fornece o único candidato para cada rodada. Para saber **o que a afirmação diz**, precisamos ainda decidir quando se escolhe $y$ e se a repetição é admitida. Para saber **quando ela é verdadeira**, testamos se o candidato pertence à lista e cumpre as condições. Para descobrir **até onde vale**, deixamos o tamanho da lista e o alvo variarem e justificamos as duas direções de cada caracterização.

Podemos agora formular com precisão a questão que abre o **Tópico 1.2 — Argumentação, Demonstração e Refutação**. Por que dois casos particulares bastaram para provar a necessidade do alvo, enquanto nem mesmo uma longa coleção de rodadas bem-sucedidas, sem garantia de cobrir o domínio, provaria a suficiência? A resposta começa na direção das afirmações. Quem promete atender a todos já se comprometeu com as duas extremidades. Quem atende às extremidades ainda deve uma resposta a todos os demais. Examinar como uma conclusão se sustenta nas razões apresentadas será o próximo passo.

## Referências utilizadas

- **Hammack, Richard.** *Book of Proof*. 3ª edição, versão 3.4. Cap. 2, §§2.5–2.8. Tabelas, equivalência, quantificação e leitura geral de condicionais com variáveis.
- **Rosen, Kenneth H.** *Discrete Mathematics and Its Applications*. 8ª edição. Cap. 1, §§1.1, 1.3, 1.4 e 1.5. Condicionais associadas, composição de equivalências, predicados, unicidade e ordem dos quantificadores.
- **Iezzi, Gelson e Murakami, Carlos.** *Fundamentos de Matemática Elementar*, vol. 1, *Conjuntos, funções*. 9ª edição, 2013. Cap. I, “Noções de lógica”, itens I e II. Proposição, expressão aberta e negação de desigualdades.
- **Magnus, P. D., Button, Tim, Trueman, Robert e Zach, Richard.** *forall x Calgary: An Introduction to Formal Logic*. Fall 2025. [Cap. 27, §27.3](https://forallx.openlogicproject.org/html/Ch27.html). Alcance e ocorrências livres e ligadas.
- **Baldin, Yuriko Yamamoto e Silva, Aparecida Francisco da.** *Resolução de problemas na sala de aula: uma proposta da OBMEP para capacitação de professores em estratégias de Ensino da Matemática*, vol. 1, 2016. [Parte 3, §3.1, pp. 46–49](https://portaldosaber.obmep.org.br/uploads/material_teorico/a25843me6wowk.pdf#page=46). Questão 20 da primeira fase da OBMEP 2012, nível 1, adaptada na Parte III.
