# 1.3 — Teoria dos Conjuntos

*Plano de Estudo Matemático V5.0 — Programa de Formação Matemática Fundamental*  
*Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático*

**Texto Mestre Teórico · Definitivo e congelado · Aprovado em 1 de janeiro de 2027**

## Parte I — Dos objetos aos conjuntos

### O que sobra depois de uma pergunta

Sobre a mesa há doze cartões, numerados de 1 a 12, sem repetição. Separe os de número par. Entre os que separou, conserve apenas os de número maior que 5.

Agora devolva todos à mesa e inverta as instruções. Comece pelos números maiores que 5 e, entre estes, conserve os pares. A primeira pilha mudou. A última mudou?

Nas duas tentativas restaram os cartões 6, 8, 10 e 12. Podemos conferir isso cartão por cartão. Há também uma razão que nos dispensa de conhecer os números da mesa. Para sobreviver às duas seleções, um cartão precisa passar pelos dois testes. Se falhar em algum, a ordem pode decidir **quando** ele será retirado, mas não **se** será retirado.

Essa explicação diz mais do que a conferência das pilhas. Ela prevê o resultado da comparação mesmo que alguém troque todos os cartões antes de repetirmos a experiência. Para explorar o que há de geral nessa situação, precisamos de uma maneira de falar da seleção inteira.

Chamamos de **conjunto** uma coleção considerada como um objeto matemático determinado pelos seus elementos. Aqui tomaremos como elementos os números escritos nos cartões. Damos um nome à seleção final e escrevemos

$$
S=\{6,8,10,12\}.
$$

A afirmação $8\in S$ lê-se “8 pertence a $S$”. Dizemos também que 8 é **elemento** de $S$. A escrita $7\notin S$ nega a pertinência de 7. O número 7 passa no teste de ser maior que 5. Isso não basta para entrar em $S$.

Há uma escolha importante na frase “tomaremos como elementos os números”. Se aparecer um segundo cartão com o número 8, teremos dois cartões distintos e um só valor 8. A coleção dos cartões que passam pelos testes ganhará um elemento. O conjunto dos números selecionados continuará o mesmo. Antes de contar ou comparar, precisamos saber **quais objetos estamos distinguindo**.

Uma lista de leituras pode preservar repetições. Numa sequência, a posição importa. Se uma máquina lê primeiro 3, depois 2 e por fim lê 1 duas vezes, a sequência de quatro leituras difere da sequência $1,2,3$. Se pedirmos apenas o conjunto dos valores lidos, teremos

$$
\{3,2,1,1\}=\{1,2,3\}.
$$

Para qualquer número que se pergunte, a resposta sobre sua presença é a mesma dos dois lados. O conjunto guarda essa informação. A ordem e a frequência das leituras já não podem ser recuperadas dele.

### Três maneiras de apresentar uma seleção

Dar os elementos entre chaves é apresentar o conjunto **por extensão**. A descrição verbal “os inteiros pares maiores que 5 entre 1 e 12” apresenta o mesmo conjunto por uma propriedade. Podemos escrever essa propriedade de forma mais compacta. Se

$$
D=\{1,2,\ldots,12\},
$$

onde se percorrem os inteiros consecutivos de 1 a 12, então

$$
S=\{x\in D:x\text{ é par e }x>5\}.
$$

Essa é uma descrição **por compreensão**. Em geral, na escrita

$$
A=\{x\in D:P(x)\},
$$

$D$ fornece os candidatos, $x$ ocupa o lugar do candidato em exame e os dois-pontos leem-se “tal que”. A condição $P(x)$ decide quais candidatos ficam. As chaves encerram a descrição do conjunto resultante. Dentro de $D$, perguntar se $x\in A$ equivale a perguntar se $P(x)$ é verdadeira. Fora de $D$, nenhum objeto entra em $A$.

Há uma diferença de função entre $\{x\in D:P(x)\}$ e $\forall x\in D\,P(x)$. A primeira escrita designa um conjunto. A segunda faz uma afirmação. Se $P(x)$ for “$x$ é par”, a afirmação sobre todos os cartões é falsa, e a seleção está perfeitamente determinada.

Mantenha a condição e troque $D$ pela coleção dos inteiros de 1 a 7. Os pares selecionados passam a ser 2, 4 e 6. Podemos fazer a experiência inversa, mantendo o domínio e trocando a condição. Na mesa original, “maior que 5” e “pelo menos 6” selecionam exatamente os mesmos números. Se admitíssemos também o valor cinco e meio, ele passaria apenas pelo primeiro teste. A coincidência das seleções pode depender tanto dos objetos disponíveis quanto das palavras usadas para descrevê-las.

A regra pode ser mais precisa do que uma lista aparentemente informativa. O que vem depois de $2,4,6,\ldots$? Podemos continuar com todos os pares positivos. Podemos também repetir indefinidamente o ciclo 2, 4, 6. As continuações dão conjuntos diferentes. As reticências poupam escrita quando a continuação já foi determinada. Sozinhas, não a determinam. Já “os inteiros positivos que são o dobro de algum inteiro” determina uma coleção sem que seja necessário terminar de escrever seus elementos.

Usaremos sempre um domínio previamente estabelecido para selecionar por uma condição. Se vários conjuntos estiverem em discussão, pode ser conveniente fixar uma coleção ambiente $U$, o **universo** daquele problema. No exemplo, a mesa inteira pode servir de universo, mesmo quando o segundo teste só é aplicado aos sobreviventes do primeiro. O universo é local. Não precisamos supor que exista um conjunto de todos os conjuntos.

### Uma seleção sem testemunhas

Na mesma mesa, separe os números pares maiores que 11 e menores que 12. Não há sequer um inteiro entre esses limites. A seleção está concluída. Seu resultado é o **conjunto vazio**, escrito $\varnothing$.

Compare essa situação com a de uma pilha coberta por um pano. Talvez saibamos que a pilha contém exatamente um cartão, embora ignoremos qual. Nesse caso, sabemos que a seleção é **não vazia**, pois há uma testemunha de pertinência. Se nada nos disseram sobre a pilha, a informação disponível sequer decide se há testemunha. E uma orientação como “escolha os cartões interessantes”, sem critério adicional, ainda deixa em aberto qual seleção se pretende fazer.

Quando o conjunto selecionado está vazio, as afirmações restritas a ele têm um comportamento que já conhecemos. Seja $V$ a seleção sem testemunhas acima. No domínio não vazio $D$ dos cartões, as escritas restritas significam

$$
\begin{aligned}
\forall x\in V\,Q(x)
&\iff \forall x\in D\,(x\in V\to Q(x)),\\
\exists x\in V\,Q(x)
&\iff \exists x\in D\,(x\in V\land Q(x)).
\end{aligned}
$$

A primeira afirmação é verdadeira por vacuidade. Uma violação exigiria um cartão em $V$. A segunda é falsa pela mesma ausência de cartões. Continuamos trabalhando num domínio geral não vazio. Foi a restrição que deixou de selecionar objetos.

### Quando a seleção inteira ocupa um lugar

Imagine que cada participante de uma experiência entregue sua seleção de números, inclusive quem preferiu não escolher nenhum. Queremos registrar **quais seleções diferentes** foram entregues. Se uma pessoa escolheu apenas 8, outra escolheu 6 e 10 e uma terceira não escolheu nada, o registro é

$$
\mathcal F=\bigl\{\{8\},\{6,10\},\varnothing\bigr\}.
$$

| Um elemento de $\mathcal F$ | Números que pertencem a esse elemento |
|---|---|
| $\{8\}$ | Apenas 8 |
| $\{6,10\}$ | 6 e 10 |
| $\varnothing$ | Nenhum |

Cada linha registra uma escolha inteira. Entregar de novo a seleção $\{10,6\}$ não acrescenta uma escolha diferente. Apagar a última linha, ao contrário, eliminaria a informação de que alguém entregou uma seleção vazia.

O objeto $a$ e o **conjunto unitário** ou *singleton* $\{a\}$ ocupam papéis diferentes. Este último tem um único elemento, $a$. Nos exemplos numéricos, tratamos um número e um conjunto de números como objetos distintos. Assim, $8\in\{8\}$ e $\{8\}\in\mathcal F$, embora $8\notin\mathcal F$. A pertinência não se transmite automaticamente de um nível ao seguinte.

O exemplo mais econômico é também um dos mais esclarecedores.

| Conjunto | Elementos diretos | Quantidade |
|---|---|---:|
| $\varnothing$ | Não há | 0 |
| $\{\varnothing\}$ | $\varnothing$ | 1 |
| $\{\varnothing,\{\varnothing\}\}$ | $\varnothing$ e $\{\varnothing\}$ | 2 |

Na última linha os dois elementos são distintos. Um não tem elemento algum e o outro contém o vazio. Contamos o que está no primeiro nível da coleção, preservando cada escolha como um objeto. Essa leitura nos obriga a distinguir duas perguntas. Uma seleção foi entregue inteira? Todos os números dessa seleção estavam disponíveis na mesa?

## Parte II — Inclusão, igualdade e relações entre conjuntos

### A procura de uma exceção

Na mesa de doze cartões, considere as duas seleções

$$
M=\{4,8,12\},\qquad E=\{2,4,6,8,10,12\}.
$$

São os múltiplos de 4 e os pares, respectivamente. Quem escolheu um número de $M$ escolheu necessariamente um número de $E$. Escrevemos $M\subseteq E$ e dizemos que $M$ é **subconjunto** de $E$, ou que $M$ está contido em $E$. A relação chama-se **inclusão**.

A mesma garantia vale se a mesa for substituída pelo domínio de todos os inteiros e se cada seleção passar a abranger todos os números do tipo indicado. Para perceber por quê, tome um inteiro $x$ arbitrário. Suponha que pertença à seleção dos múltiplos de 4. Então $x=4k$ para algum inteiro $k$. Como $4k=2(2k)$ e $2k$ é inteiro, $x$ pertence à seleção dos pares. O que sabíamos sobre a paridade de um número tornou-se uma afirmação sobre duas coleções inteiras.

A inclusão inversa falha, tanto na mesa quanto entre todos os inteiros. O 6 pertence à seleção dos pares e escapa à dos múltiplos de 4. Não teríamos feito essa refutação com o 7, que escapa a ambas.

Para conjuntos $A$ e $B$ situados num mesmo universo $U$, temos por definição

$$
A\subseteq B
\iff
\forall x\in U\,(x\in A\to x\in B).
$$

Negar a inclusão exige negar a universal e depois a condicional. Assim,

$$
A\nsubseteq B
\iff
\exists x\in U\,(x\in A\land x\notin B).
$$

É por isso que uma só exceção basta. E é por isso que, para estabelecer a inclusão, convém começar com um $x$ arbitrário do universo e trabalhar **sob a hipótese** de que $x\in A$. Essa hipótese fornece os recursos da prova. Não assume que tenhamos encontrado alguém em $A$.

Um exemplo extremo esclarece a questão. Podemos garantir

$$
\varnothing\subseteq B
$$

para qualquer conjunto $B$. O que seria preciso fazer para nos desmentir? Exibir um elemento do vazio que faltasse em $B$. A primeira exigência já é impossível. A inclusão vale mesmo para $B=\varnothing$. Por outro lado, $\varnothing\in B$ exige que o próprio vazio esteja entre os elementos de $B$. Isso acontece no registro $\mathcal F$ das escolhas e não acontece na seleção $E$ de números pares da mesa.

### Uma pergunta sobre o todo, outra sobre cada elemento

Seja $X=\{2,3\}$. Para decidir $X\in A$, procuramos o próprio conjunto $X$ entre os elementos diretos de $A$. Para decidir $X\subseteq A$, precisamos encontrar 2 e 3 entre esses elementos. Confira como as respostas variam.

| $A$ | $X\in A$ | $X\subseteq A$ | Informação decisiva |
|---|:---:|:---:|---|
| $\{1,\{2,3\}\}$ | V | F | A dupla inteira está presente. O 2 não está como elemento direto. |
| $\{1,2,3\}$ | F | V | Estão presentes os dois números, cada um por si. |
| $\{2,3,\{2,3\}\}$ | V | V | Estão presentes os números e a própria dupla. |
| $\{2,\{3\}\}$ | F | F | Faltam tanto o número 3 quanto o conjunto $\{2,3\}$. |

Uma mudança de nível permite traduzir uma dessas perguntas na outra. Seja $a$ um objeto qualquer, que pode até ser um conjunto. Se $a\in A$, todo elemento de $\{a\}$ pertence a $A$, pois o único elemento a verificar é $a$. Na volta, se $\{a\}\subseteq A$, a inclusão se aplica a $a$, já que $a\in\{a\}$. Provamos

$$
\boxed{a\in A\iff\{a\}\subseteq A}.
$$

Na primeira linha da tabela, portanto, $\{\{2,3\}\}\subseteq A$ é verdadeira, embora $\{2,3\}\subseteq A$ seja falsa. Retirar um par de chaves mudou o objeto que se deveria testar. Usamos a inclusão para comparar dois conjuntos. A pertinência admite à esquerda qualquer objeto do tipo em discussão.

### O que se pode encadear

Todo elemento de $A$ pertence a $A$. Temos $A\subseteq A$, propriedade chamada **reflexividade**. A inclusão admite o caso de igualdade.

Também podemos encadear inclusões. Se $A\subseteq B$ e $B\subseteq C$, suponha $x\in A$. A primeira inclusão dá $x\in B$. A segunda aplica-se agora ao mesmo $x$ e dá $x\in C$. Isso demonstra a **transitividade**,

$$
(A\subseteq B\land B\subseteq C)\ \Longrightarrow\ A\subseteq C.
$$

O argumento explica por que esse encadeamento funciona. O objeto de que falamos permanece o mesmo nas três afirmações. Em $8\in\{8\}$ e $\{8\}\in\mathcal F$, o objeto à esquerda da segunda pertinência já mudou.

E se os dados não formarem uma cadeia? Uma coleção $B$ contém os números 2 e 4. Sabemos que $A$ contém 2 e que $A\subseteq\{2,4,6\}$. Esses dados garantem $A\subseteq B$? Fixe $B=\{2,4\}$. A escolha $A=\{2\}$ respeita os dados e dá a inclusão. A escolha $A=\{2,6\}$ também respeita os dados e a destrói. A inclusão é possível, mas ficou indeterminada. Se acrescentarmos que $6\notin A$, todos os candidatos restantes pertencem a $B$ e a inclusão fica garantida. Para isso nem precisamos descobrir se $4\in A$.

### O que significa reconhecer o mesmo conjunto

Considere os números que passam por determinada inspeção e os que recebem autorização para sair. Uma regra segundo a qual todo aprovado recebe autorização permite concluir que as duas listas, lidas como conjuntos, coincidem? Ainda pode haver alguém autorizado por outra via. Falta examinar a possibilidade de um elemento presente apenas no segundo conjunto.

O **princípio de extensionalidade** estabelece que dois conjuntos são iguais precisamente quando possuem os mesmos elementos. Para $A,B$ num universo comum $U$,

$$
A=B\iff\forall x\in U\,(x\in A\leftrightarrow x\in B).
$$

Um nome, uma maneira de descrever ou a ordem de uma listagem não entram no critério. Repetir uma entrada não muda nenhuma resposta de pertinência. Se duas seleções não contêm elemento algum, toda pergunta de pertinência recebe resposta negativa em ambas. Logo são iguais. Isso justifica falarmos em **o** conjunto vazio, por mais diferentes que tenham sido as condições que levaram a ele.

O bicondicional reúne duas garantias. Se $A=B$, de qualquer um dos lados podemos passar ao outro. Se temos as duas inclusões, para todo $x$ a pertinência a um conjunto garante a pertinência ao outro, em ambos os sentidos. Por extensionalidade,

$$
\boxed{A=B\iff(A\subseteq B\land B\subseteq A)}.
$$

Em contrapartida, para demonstrar $A\ne B$ basta encontrar um objeto que pertença a exatamente um dos dois. Qualquer uma das duas direções pode falhar.

Quando $A\subseteq B$ e $A\ne B$, a inclusão é **própria**. Escrevemos $A\subsetneq B$. Como a inclusão de $A$ em $B$ já exclui a existência de um elemento exclusivo de $A$, a diferença só pode estar no lado de $B$. Obtemos o critério

$$
A\subsetneq B
\iff
A\subseteq B\ \land\ \exists x\in U\,(x\in B\land x\notin A).
$$

A testemunha garante a desigualdade. Sem a inclusão, ela não garantiria que $A$ estivesse contido em $B$. Nas leituras de outros autores você encontrará $\subset$ ora admitindo, ora excluindo igualdade. Usaremos $\subseteq$ e $\subsetneq$ para que a distinção fique expressa.

### Descobrir a prova que falta

Entre os inteiros, forme o conjunto $I$ dos ímpares e o conjunto $S$ dos números que podem ser escritos como soma de dois inteiros consecutivos. Escrever alguns exemplos sugere que os conjuntos coincidem. Qual inclusão é demonstrada pela conta

$$
k+(k+1)=2k+1\,?
$$

Comece com um número já em $S$. Pela condição de entrada, ele tem a forma $k+(k+1)$, com $k$ inteiro. A conta mostra que é ímpar. Provamos $S\subseteq I$. O que a conta ainda pode fazer por nós?

Para provar $I\subseteq S$, comece agora com $n\in I$. A hipótese fornece um inteiro $m$ tal que $n=2m+1$. Precisamos **produzir** dois inteiros consecutivos. Lida na direção inversa, a conta sugere $m$ e $m+1$. São consecutivos e sua soma é $n$. Logo $n\in S$. Pela dupla inclusão, $I=S$.

A mesma igualdade aritmética serviu primeiro para verificar uma propriedade de uma representação recebida e depois para descobrir uma representação que precisávamos construir. A distinção entre os dois trabalhos é o que torna segura a passagem de uma conta para uma igualdade de conjuntos.

Há ainda uma forma de reunir as duas direções numa só cadeia. Denotemos por $D$ o domínio dos inteiros e comparemos

$$
H=\{n\in D:2n>10\},
\qquad
K=\{n\in D:n\ge 6\}.
$$

Para qualquer inteiro $n$,

$$
n\in H\iff 2n>10\iff n>5\iff n\ge6\iff n\in K.
$$

Dobrar conserva a ordem e, se $n\le5$, seu dobro não passa de 10. Isso justifica a primeira transformação da desigualdade nos dois sentidos. A passagem seguinte usa a ausência de um inteiro entre 5 e 6. Como cada passo admite a volta, a cadeia estabelece $H=K$. Uma seta de sentido único no meio exigiria investigar separadamente o caminho inverso.

### O que a inclusão diz sobre as condições

Sejam $A=\{x\in D:P(x)\}$ e $B=\{x\in D:Q(x)\}$. Como para cada $x$ em $D$ as pertinências traduzem exatamente as respectivas condições, podemos substituí-las nas caracterizações anteriores. Obtemos

$$
\begin{aligned}
A\subseteq B&\iff\forall x\in D\,(P(x)\to Q(x)),\\
A=B&\iff\forall x\in D\,(P(x)\leftrightarrow Q(x)).
\end{aligned}
$$

Em particular, se $A\subseteq B$, a condição $P$ é **suficiente** para $Q$ e $Q$ é **necessária** para $P$, nesse domínio. Acrescentar exigências pode reduzir uma seleção ou deixá-la intacta, mas nunca a amplia. Exigir que um inteiro seja múltiplo de 4 restringe a seleção dos pares, embora ser par seja uma condição necessária para ser múltiplo de 4.

A igualdade $H=K$ depende do domínio inteiro. Se trocássemos as comparações por letras proposicionais independentes $p$ e $q$, a valoração V, F seria permitida e tornaria $p\leftrightarrow q$ falso. A aritmética excluiu justamente certas combinações de respostas. Quando uma coincidência vem da própria forma lógica, podemos esperar mais. Ela deve sobreviver a qualquer escolha dos conjuntos. Vamos investigar como reconhecer essas coincidências.

## Parte III — Operações e estrutura dos conjuntos

### Combinar duas respostas

Voltemos à mesa. Fixemos como universo $U$ os inteiros de 1 a 12. Sejam $A$ o conjunto dos pares e $B$ o conjunto dos números maiores que 5 nesse universo.

$$
A=\{2,4,6,8,10,12\},\qquad B=\{6,7,8,9,10,11,12\}.
$$

Imagine que dois leitores examinem os cartões separadamente. O primeiro informa se o valor pertence a $A$ e o segundo se pertence a $B$. Uma vez guardadas as duas respostas para cada cartão, que seleções podemos fazer sem repetir as inspeções?

Se basta uma resposta afirmativa, reunimos os elementos dos dois conjuntos. A **união** ou **reunião** $A\cup B$ contém também quem recebeu dois “sim”. Se exigimos ambos, obtemos a **interseção** $A\cap B$, a seleção final da experiência de abertura.

$$
\begin{aligned}
A\cup B&=\{2,4,6,7,8,9,10,11,12\},\\
A\cap B&=\{6,8,10,12\}.
\end{aligned}
$$

Se o primeiro teste é obrigatório e o segundo exclui o candidato, sobram 2 e 4. Essa **diferença** escreve-se $A\setminus B$. A ordem já importa. Fazendo $B\setminus A$, escolhemos os maiores que 5 que não são pares e obtemos $\{7,9,11\}$.

Há também a pergunta “em quais cartões os leitores discordam?”. Podemos reunir as duas maneiras de discordar. Essa operação derivada chama-se **diferença simétrica**.

$$
A\triangle B=(A\setminus B)\cup(B\setminus A)=\{2,4,7,9,11\}.
$$

A união traduz o “ou” inclusivo. A diferença simétrica traduz o “ou” exclusivo. O cartão 6 permite distinguir imediatamente as duas seleções.

Se queremos apenas inverter o primeiro teste, precisamos saber quem pode concorrer. O **complementar** de $A$ em $U$ é

$$
A^c=U\setminus A=\{1,3,5,7,9,11\}.
$$

Conserve $A$ tal como está e amplie o universo para os inteiros de 1 a 14. Agora 13 e 14 entram no complementar. Até o 14, que é par? Sim, pois **mantivemos o conjunto $A$**. Se tivéssemos aplicado novamente a condição “ser par” no novo universo, teríamos mudado também $A$. São duas experiências diferentes.

Na diferença $A\setminus B$, os próprios conjuntos já fornecem toda a informação necessária. Para saber quem fica fora de $B$ *entre os candidatos de $A$*, não precisamos indicar um universo maior. Quando $A$ e $B$ estão no mesmo $U$, a diferença também pode ser escrita como $A\cap B^c$. Em ambos os casos entram exatamente os elementos de $A$ que não pertencem a $B$.

### Uma tabela que serve para qualquer mesa

Tome $x$ arbitrário no universo comum. Chamemos de $p$ a afirmação $x\in A$ e de $q$ a afirmação $x\in B$. A pertinência à união tem valor $p\lor q$, à interseção tem valor $p\land q$ e à diferença tem valor $p\land\neg q$. O complementar de $A$ corresponde a $\neg p$. Cada coluna da tabela responde se $x$ pertence ao conjunto indicado.

| $A$ | $B$ | $A\cup B$ | $A\cap B$ | $A\setminus B$ | $B\setminus A$ | $A^c$ | $A\triangle B$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| V | V | V | V | F | F | F | F |
| V | F | V | F | V | F | F | V |
| F | V | V | F | F | V | V | V |
| F | F | F | F | F | F | V | F |

As duas primeiras colunas formam o **perfil de pertinência** de $x$ em relação a $A,B$, nessa ordem. A última coluna é verdadeira justamente nas linhas em que a união é verdadeira e a interseção é falsa. Isso sugere outra expressão para a diferença simétrica,

$$
A\triangle B=(A\cup B)\setminus(A\cap B).
$$

A tabela prova a identidade. Com efeito, cada elemento do universo apresenta necessariamente uma das quatro combinações das primeiras colunas. Em todas elas os dois lados dão a mesma resposta. Portanto, para cada objeto, pertencer a um dos lados equivale a pertencer ao outro. Aplica-se a extensionalidade.

Esse argumento continua válido se $A\subseteq B$. Nesse caso, a segunda linha, V, F, não tem representante. Uma tabela geral nos diz o que ocorreria **se** determinado perfil fosse realizado. Para saber se foi realizado nesta mesa, precisamos localizar os objetos.

### O que se lê numa região

Desenhe um retângulo para $U$. Dentro dele trace dois círculos que se cruzem em dois pontos, $A$ à esquerda e $B$ à direita, deixando espaço fora de ambos. O interior de cada círculo indica pertinência ao conjunto correspondente. Coloque cada número uma única vez, afastado dos contornos, segundo o quadro.

| Lugar no diagrama | Perfil em $A,B$ | Cartões da mesa |
|---|:---:|---|
| Parte comum aos círculos | V, V | 6, 8, 10, 12 |
| Dentro apenas de $A$ | V, F | 2, 4 |
| Dentro apenas de $B$ | F, V | 7, 9, 11 |
| No retângulo, fora dos dois círculos | F, F | 1, 3, 5 |

Esse é um **diagrama de Venn** para dois critérios. O desenho mantém disponível um lugar para cada perfil. A tabela informa o que ocupa esses lugares. Se apagarmos os números, ainda podemos apontar a região correspondente a $A\setminus B$, mas já não sabemos se há alguém nela. Num diagrama destinado a registrar dados incompletos, distinguiremos uma região declarada vazia, marcada com $\varnothing$, de uma região cujo conteúdo ficou sem indicação.

Compare com um **diagrama de Euler** para os múltiplos de 4 e os pares da mesma mesa. No retângulo, trace um contorno $E$ para os pares e, inteiramente dentro dele, um contorno $M$ para os múltiplos de 4. Em $M$ ficam 4, 8 e 12. Entre os dois contornos ficam 2, 6 e 10. Fora de $E$, os seis ímpares da mesa. Aqui a disposição exprime uma relação conhecida. Não se reservou lugar para um múltiplo de 4 que esteja fora de $E$.

É o cartão 2, por exemplo, que confirma a inclusão **própria**. O espaço no papel entre as duas curvas, por si só, não fornece essa testemunha. Usamos a posição dos contornos para codificar relações e os rótulos para indicar ocupação. Nenhuma área foi escolhida para medir quantidade.

Há outro cuidado com as curvas. Em nosso desenho, tudo que está em $M$ pertence a $E$. Isso representa $M\subseteq E$. Para representar a escolha $M$ como um elemento de uma coleção de escolhas, precisaríamos assinalar **um único objeto** rotulado $M$ entre os elementos dessa coleção. Desenhar os três números separadamente mudaria a informação.

Dois conjuntos são **disjuntos** quando não têm elemento comum, isto é, quando $A\cap B=\varnothing$. Num desenho de Euler, podemos separar seus contornos. Os pares e os ímpares da mesa são disjuntos e ambos têm elementos. O vazio também é disjunto de qualquer conjunto. A inexistência de elementos comuns, sozinha, não decide se algum dos conjuntos está vazio.

### A ordem das instruções

Coloque agora um terceiro leitor à mesa. Ele aceita os múltiplos de 4, formando $C=\{4,8,12\}$. Mantemos $A$ para os pares e $B$ para os maiores que 5. Compare as instruções

$$
A\setminus(B\setminus C)
\qquad\text{e}\qquad
(A\setminus B)\setminus C.
$$

Antes de calcular as duas seleções, acompanhe o cartão 8. Ele passa nos três testes. Na primeira instrução, não está em $B\setminus C$, pois pertence a $C$. Portanto não é retirado de $A$. Na segunda, o primeiro corte já o elimina por estar em $B$.

De fato, $B\setminus C=\{6,7,9,10,11\}$ e o primeiro resultado é $\{2,4,8,12\}$. Já $A\setminus B=\{2,4\}$ e o segundo resultado é $\{2\}$. Uma testemunha foi suficiente para decidir a desigualdade antes de conhecermos todos os sobreviventes.

O que faz o segundo corte em $(A\setminus B)\setminus C$? Para sobreviver, um elemento de $A$ precisa escapar de $B$ e de $C$. Isso equivale a escapar da união. Encontramos uma identidade que independe dos cartões,

$$
(A\setminus B)\setminus C=A\setminus(B\cup C).
$$

A descoberta veio ao acompanhar uma decisão. A justificativa vale para um elemento arbitrário. Usaremos parênteses para indicar qual decisão se toma primeiro sempre que misturarmos operações.

### Por que certas transformações funcionam sempre

Se os conjuntos variarem, o que ainda podemos garantir? Fixemos $A,B,C$ quaisquer num universo comum $U$. Por definição, para entrar em $A\cap B$ um objeto precisa passar nos dois testes. A ordem deles não altera a exigência. Para entrar em $A\cup B$ basta passar em algum, também independentemente da ordem. Eis a **comutatividade**,

$$
A\cap B=B\cap A,\qquad A\cup B=B\cup A.
$$

Com três testes, exigir todos equivale a exigir os dois primeiros e depois o terceiro, ou o primeiro e depois os dois últimos. Para a união, os dois agrupamentos exigem ao menos um sucesso entre os três. Isso estabelece a **associatividade**,

$$
\begin{aligned}
(A\cap B)\cap C&=A\cap(B\cap C),\\
(A\cup B)\cup C&=A\cup(B\cup C).
\end{aligned}
$$

Podemos omitir os parênteses nessas cadeias de uma mesma operação. A experiência dos cortes mostra por que não se deve estender a permissão automaticamente à diferença.

Repetir o teste não muda a resposta, quer se exijam ambos os sucessos, quer baste um. Assim $A\cap A=A$ e $A\cup A=A$. Essa propriedade chama-se **idempotência**. Mais interessante é perceber quando se pode dispensar um teste diferente.

Em $A\cap(A\cup B)$, quem passou por $A$ já passou por $A\cup B$. Quem falhou em $A$ não entra no resultado. Em $A\cup(A\cap B)$, a segunda alternativa só oferece elementos já cobertos pela primeira. São as duas leis de **absorção**,

$$
A\cap(A\cup B)=A,\qquad A\cup(A\cap B)=A.
$$

A absorção permite simplificar uma condição sem conhecer $B$. A distribuição que estudaremos agora parece fazer o contrário. Ela desdobra uma condição em rotas alternativas.

### Um teste obrigatório, duas rotas de entrada

Um arquivo aceita um registro quando ele satisfaz $A$ e ainda satisfaz pelo menos um dos critérios $B,C$. Seria possível obter a mesma coleção reunindo os registros que satisfazem $A$ e $B$ com os que satisfazem $A$ e $C$? O que acontece com quem satisfaz os três?

Esse registro passa pelas duas rotas. A união o preserva como um único elemento. Para saber se algum outro perfil cria uma diferença, tomemos $x$ arbitrário em $U$. Traduzimos primeiro a operação externa, depois a interna. No centro do argumento usamos a distributividade da conjunção sobre a disjunção.

$$
\begin{aligned}
x\in A\cap(B\cup C)
&\iff (x\in A)\land\bigl((x\in B)\lor(x\in C)\bigr)\\
&\iff \bigl((x\in A)\land(x\in B)\bigr)\\
&\qquad {}\lor\bigl((x\in A)\land(x\in C)\bigr)\\
&\iff x\in(A\cap B)\cup(A\cap C).
\end{aligned}
$$

Na ida, basta examinar qual dos testes $B,C$ foi satisfeito e combiná-lo com $A$. Na volta, qualquer uma das rotas entrega tanto $A$ quanto um sucesso entre $B,C$. Os casos podem se sobrepor. Como $x$ era arbitrário, a extensionalidade estabelece a identidade

$$
\boxed{A\cap(B\cup C)=(A\cap B)\cup(A\cap C)}.
$$

A equivalência estudada em 1.1 explica a transformação central. O controle da hipótese e da generalidade, desenvolvido em 1.2, permite passar do exame de $x$ à conclusão sobre conjuntos inteiros.

A lei **dual** troca os papéis de união e interseção,

$$
A\cup(B\cap C)=(A\cup B)\cap(A\cup C).
$$

Há uma prova curta por casos. Se $x\in A$, os dois lados o aceitam. Se $x\notin A$, a única maneira de entrar à esquerda é passar em $B$ e em $C$. À direita, a primeira união passa a exigir $B$ e a segunda passa a exigir $C$. Os dois lados voltam a concordar. Essa prova vale inclusive quando algum dos conjuntos é vazio.

### Testes que sempre aceitam, testes que sempre recusam

Para $x$ em $U$, a pergunta $x\in U$ sempre recebe “sim” e a pergunta $x\in\varnothing$ sempre recebe “não”. Se exigimos dois sucessos, o primeiro teste não acrescenta uma exigência e o segundo torna o sucesso impossível. Se basta um sucesso, o primeiro já resolve e o segundo nada acrescenta. Portanto,

$$
\begin{aligned}
A\cap U&=A,& A\cap\varnothing&=\varnothing,\\
A\cup U&=U,& A\cup\varnothing&=A.
\end{aligned}
$$

Uma condição e sua negação nunca são ambas verdadeiras e sempre há uma verdadeira entre elas. Além disso, inverter uma resposta duas vezes restaura a original. Daí decorrem

$$
A\cap A^c=\varnothing,\qquad A\cup A^c=U,\qquad (A^c)^c=A.
$$

Em particular, $\varnothing^c=U$ e $U^c=\varnothing$, pois todo objeto do universo está fora do vazio e nenhum está fora do próprio universo.

O que acontece quando invertemos o resultado de uma operação composta? Para um cartão ficar fora da união, precisa falhar em **ambos** os testes. Para ficar fora da interseção, basta falhar em **algum**. Essas duas leituras, válidas nos dois sentidos, são as leis de **De Morgan**,

$$
(A\cup B)^c=A^c\cap B^c,\qquad
(A\cap B)^c=A^c\cup B^c.
$$

No primeiro diagrama da mesa, ficar fora da união seleciona 1, 3 e 5. Ficar fora da interseção seleciona também os cartões que passaram em apenas um teste. A condição “não ambos” admite as duas regiões exclusivas que “nenhum dos dois” rejeita.

Podemos voltar ao primeiro dos dois cortes e descobrir uma descrição positiva de quem escapa dele. Como $B\setminus C=B\cap C^c$,

$$
\begin{aligned}
A\setminus(B\setminus C)
&=A\cap(B\cap C^c)^c\\
&=A\cap(B^c\cup C)\\
&=(A\setminus B)\cup(A\cap C).
\end{aligned}
$$

A segunda linha usa uma lei de De Morgan e o duplo complementar. A última distribui a interseção e volta à linguagem da diferença. Agora se vê por que o 8 sobreviveu. Ele entra pela parcela $A\cap C$ mesmo tendo passado em $B$.

A inversão de respostas também inverte uma inclusão. Se $A\subseteq B$ e $x\in B^c$, então $x\notin B$. Pela contrapositiva da condição de inclusão, $x\notin A$, ou seja, $x\in A^c$. Obtemos $B^c\subseteq A^c$. Para a volta, suponha apenas $B^c\subseteq A^c$. Aplicando a direção já demonstrada a essa inclusão, temos $(A^c)^c\subseteq(B^c)^c$ e recuperamos $A\subseteq B$. Portanto, no mesmo universo,

$$
A\subseteq B\iff B^c\subseteq A^c.
$$

Na mesa, todo múltiplo de 4 é par. Lendo os complementares, todo cartão que ficou fora dos pares também ficou fora dos múltiplos de 4. O sentido se inverte porque estar fora da seleção maior é a exigência mais forte.

### Reconhecer uma relação pelo efeito de uma operação

Um dos leitores comunica que o segundo teste não eliminou ninguém da seleção $A$. Outro informa que incluir em $B$ todos os aprovados em $A$ não acrescentou ninguém. Será que os relatos dizem a mesma coisa?

Se $A\subseteq B$, exigir $B$ de quem já pertence a $A$ conserva todo $A$. Também reunir $A$ a $B$ conserva todo $B$. E não sobra ninguém em $A$ quando retiramos os elementos de $B$. Mostramos que a inclusão dá três resultados. Vejamos quanto se pode recuperar de cada um isoladamente.

Se $A\cap B=A$, um $x$ de $A$ pertence à interseção e, portanto, a $B$. Se $A\cup B=B$, um $x$ de $A$ pertence à união e, pela igualdade, a $B$. Por fim, se $A\setminus B=\varnothing$, não existe o elemento de $A$ fora de $B$ que refutaria a inclusão. Cada relato, sozinho, já basta.

$$
\boxed{
\begin{aligned}
A\subseteq B
&\iff A\cap B=A\\
&\iff A\cup B=B\\
&\iff A\setminus B=\varnothing.
\end{aligned}
}
$$

Para reconhecer a igualdade, precisamos excluir discordâncias nas duas direções. Se $A=B$, ambas as diferenças são vazias. Se $A\triangle B$ é vazio, nem $A\setminus B$ nem $B\setminus A$ podem conter um elemento, pois ele estaria na união das duas diferenças. Assim, temos as duas inclusões. Logo,

$$
A=B\iff A\triangle B=\varnothing.
$$

Uma comparação pode assim tornar-se uma busca. Para testar se dois filtros devolvem o mesmo conjunto, procure um registro que passe por exatamente um deles. Se o encontrar, ele também informa onde investigar a divergência.

### Separar sem perder nem repetir

Para contar os elementos de $A$ segundo a resposta ao teste $B$, basta separá-los em dois grupos,

$$
A=(A\setminus B)\cup(A\cap B).
$$

Qualquer elemento de $A$ ou está em $B$ ou está fora dele. A primeira possibilidade o leva à interseção e a segunda à diferença. Reciprocamente, ambas as partes só recebem elementos de $A$. Isso demonstra a igualdade. Para contar com segurança precisamos de outro fato. Ninguém pode estar nas duas partes, pois teria de pertencer e não pertencer a $B$.

Ao passar de $A$ para $A\cup B$, falta acrescentar apenas quem pertence a $B$ e ficou fora de $A$. Portanto,

$$
A\cup B=(A\setminus B)\cup(A\cap B)\cup(B\setminus A).
$$

Os três perfis são, na ordem, VF, VV e FV, com a primeira resposta referente a $A$ e a segunda a $B$. Cada um garante presença na união, e qualquer elemento da união realiza um deles. Quaisquer dois perfis divergem em pelo menos uma resposta. Logo as partes são **disjuntas duas a duas**. A expressão “duas a duas” exige que toda dupla de partes diferentes na decomposição tenha interseção vazia.

É mais forte do que pedir que ninguém esteja nas três ao mesmo tempo. Tome $\{1,2\}$, $\{2,3\}$ e $\{1,3\}$. A interseção dos três é vazia, mas toda dupla compartilha um elemento. Somar as três quantidades de elementos contaria cada número duas vezes.

Para decompor o universo inteiro, incluímos o exterior $U\setminus(A\cup B)$. Ao chegar um terceiro critério $C$, não precisamos inventar uma nova maneira de separar. Cada uma das quatro regiões $R$ dá origem a

$$
R\cap C\qquad\text{e}\qquad R\setminus C.
$$

Por exemplo, o grupo $A\cap B$ dá origem a $A\cap B\cap C$ e a $(A\cap B)\setminus C$. O grupo exterior dá origem a $C\setminus(A\cup B)$ e a $U\setminus(A\cup B\cup C)$. Obtemos oito lugares possíveis. Cada objeto ocupa exatamente um, pois tem respostas definidas aos três testes e não pode dar duas respostas opostas ao mesmo teste.

Alguns lugares podem ficar vazios. Na nossa mesa, $C$ é o conjunto dos múltiplos de 4, todos pares. Por isso, qualquer perfil que exija $x\in C$ e $x\notin A$ é irrealizável. As regiões correspondentes continuam úteis para registrar a impossibilidade.

### Muitos conjuntos, uma pergunta

Um laboratório realiza várias inspeções sobre os mesmos objetos. Guarde em $A_1$ os aprovados na primeira, em $A_2$ os aprovados na segunda e assim por diante até $A_n$, onde $n\ge1$. O índice indica a inspeção. Mesmo que duas inspeções aprovem exatamente os mesmos objetos, ainda podemos identificar cada uma pelo índice. Essa lista de conjuntos é uma **família finita indexada**.

Interessa saber se um objeto foi aprovado alguma vez ou se foi aprovado sempre. A união e a interseção da família respondem a essas perguntas.

$$
\begin{aligned}
x\in\bigcup_{i=1}^{n} A_i
&\iff \exists i\in\{1,\ldots,n\}\,(x\in A_i),\\
x\in\bigcap_{i=1}^{n} A_i
&\iff \forall i\in\{1,\ldots,n\}\,(x\in A_i).
\end{aligned}
$$

O símbolo grande reúne as operações sucessivas, de $A_1$ até $A_n$. A associatividade permite agrupar os testes sem alterar o resultado. Na primeira linha, um único índice serve de testemunha. Na segunda, um único índice em que $x$ falhe refuta a pertinência. Para $n=1$, as duas respostas são a da única inspeção.

Considere $A_1=\{a,b\}$, $A_2=\varnothing$ e $A_3=\{a,b\}$. A união é $\{a,b\}$ e a interseção é vazia. O índice 2 anula a possibilidade de passar em todas. A repetição nos índices 1 e 3 não altera nenhuma das duas operações. Em contrapartida, se perguntarmos *quantas inspeções* aprovaram $a$, a resposta é duas. Se guardássemos apenas o conjunto dos resultados distintos, $\{\{a,b\},\varnothing\}$, perderíamos essa informação.

Até agora, cada inspeção forneceu uma seleção. Podemos inverter a pergunta. Fixados os objetos disponíveis, que seleções uma inspeção poderia devolver?

## Parte IV — Conjuntos de conjuntos, cardinalidade e investigação

### Reunir todas as escolhas

Uma bandeja contém três peças distintas, $a,b,c$. Podemos escolher livremente quais levar, inclusive nenhuma ou todas. Em vez de retirar as peças, anotaremos cada escolha como um conjunto. O objeto que queremos construir terá **uma seleção inteira por elemento**.

Chamamos de **conjunto das partes** de $A$ o conjunto $\mathcal P(A)$ formado por todos os subconjuntos de $A$. Admitimos que, dado $A$, podemos formar essa coleção. O critério para entrar nela é

$$
X\in\mathcal P(A)\iff X\subseteq A.
$$

A escrita $\mathcal P(A)=\{X:X\subseteq A\}$ abrevia essa construção relativa a $A$. Toda escolha está limitada pelos elementos já disponíveis em $A$. Não estamos percorrendo um suposto conjunto universal de todos os conjuntos.

Para $A=\{a,b,c\}$, podemos organizar as escolhas de acordo com quantas peças levam. A coluna da direita mostra o que acontece quando acrescentamos uma única peça ainda ausente.

| Peças escolhidas | Escolha | Escolhas alcançadas com mais uma peça |
|:---:|---|---|
| 0 | $\varnothing$ | $\{a\},\{b\},\{c\}$ |
| 1 | $\{a\}$ | $\{a,b\},\{a,c\}$ |
| 1 | $\{b\}$ | $\{a,b\},\{b,c\}$ |
| 1 | $\{c\}$ | $\{a,c\},\{b,c\}$ |
| 2 | $\{a,b\}$ | $\{a,b,c\}$ |
| 2 | $\{a,c\}$ | $\{a,b,c\}$ |
| 2 | $\{b,c\}$ | $\{a,b,c\}$ |
| 3 | $\{a,b,c\}$ | Nenhuma |

Para visualizar as inclusões, disponha as oito escolhas da coluna central em quatro andares, começando embaixo pelo vazio. Em cada andar mantenha a ordem da tabela, da esquerda para a direita. Ligue cada escolha às indicadas na mesma linha da última coluna, um andar acima. Resultam três ligações na primeira subida, seis na segunda e três na última. Só os oito rótulos são pontos de chegada ou partida. Um cruzamento no meio de duas linhas não acrescenta uma escolha.

Subir por um caminho sempre produz uma inclusão, pois cada passo conserva as peças anteriores. E, se $X\subseteq Y$, podemos partir de $X$ e acrescentar uma a uma as peças de $Y$ que faltam. Assim se lê uma inclusão mesmo quando não há uma ligação direta. Para $X=Y$, ficamos no mesmo lugar. De $\{a\}$ não há caminho só de subida até $\{b,c\}$, embora o destino esteja mais alto. Ele perdeu a peça $a$.

Há dois elementos que sempre sabemos encontrar em $\mathcal P(A)$. Como $\varnothing\subseteq A$ e $A\subseteq A$,

$$
\varnothing\in\mathcal P(A),\qquad A\in\mathcal P(A).
$$

Essas duas garantias podem apontar para a mesma escolha. Se $A=\varnothing$, nenhum subconjunto de $A$ pode conter um elemento, pois teria de encontrá-lo no vazio. A única escolha é, portanto, o vazio,

$$
\mathcal P(\varnothing)=\{\varnothing\}.
$$

O conjunto das partes nunca é vazio. Até uma bandeja vazia admite uma seleção. Se tomarmos outra vez o conjunto das partes, a única coisa disponível para escolher passa a ser o próprio vazio. Podemos deixá-lo de fora ou incluí-lo. Obtemos $\mathcal P(\{\varnothing\})=\{\varnothing,\{\varnothing\}\}$.

### O que as escolhas revelam sobre a bandeja

Uma pessoa afirma que toda seleção permitida na bandeja $A$ também é permitida na bandeja $B$. Outra afirma que cada peça de $A$ está em $B$. Será que a primeira informação, que parece abranger muito mais objetos, é realmente mais forte?

Se $A\subseteq B$, tome $X\in\mathcal P(A)$. Então $X\subseteq A$ e, por transitividade, $X\subseteq B$. Logo $X\in\mathcal P(B)$. Isso mostra $\mathcal P(A)\subseteq\mathcal P(B)$.

Para a volta, temos o direito de escolher **qualquer** elemento de $\mathcal P(A)$ e aplicar a inclusão recebida. Qual deles traz de uma só vez toda a informação de que precisamos? O próprio $A$. Como $A\in\mathcal P(A)$, segue $A\in\mathcal P(B)$, isto é, $A\subseteq B$. Portanto,

$$
\boxed{A\subseteq B\iff\mathcal P(A)\subseteq\mathcal P(B)}.
$$

O passo decisivo na volta foi usar $A$ como elemento de outra coleção. A afirmação $A\in\mathcal P(A)$ vem da inclusão $A\subseteq A$. Em nenhum momento precisamos supor que $A$ seja elemento de si próprio.

Compare agora as seleções que poderiam ser feitas em qualquer uma das duas bandejas, **sem mudar a seleção**. Para $X$ servir nas duas, cada peça escolhida deve estar em ambas. Reciprocamente, se todas as peças escolhidas vêm da parte comum, a seleção é permitida em cada bandeja. Assim, para qualquer conjunto $X$,

$$
\begin{aligned}
X\in\mathcal P(A\cap B)
&\iff X\subseteq A\cap B\\
&\iff (X\subseteq A)\land(X\subseteq B)\\
&\iff X\in\mathcal P(A)\cap\mathcal P(B).
\end{aligned}
$$

Pela extensionalidade,

$$
\mathcal P(A\cap B)=\mathcal P(A)\cap\mathcal P(B).
$$

Se as bandejas forem disjuntas, resta uma seleção comum, a vazia. A interseção dos dois conjuntos de escolhas, nesse caso, é $\{\varnothing\}$.

### O que muda quando podemos misturar

A igualdade anterior sugere uma conjectura. Será que reunir todas as peças antes de escolher dá o mesmo resultado que reunir as listas de escolhas feitas separadamente? Em símbolos, queremos decidir se vale sempre

$$
\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B).
$$

Comecemos com duas bandejas mínimas, $A=\{a\}$ e $B=\{b\}$, onde $a\ne b$. A lista de $A$ tem a escolha vazia e $\{a\}$. A de $B$ tem a vazia e $\{b\}$. Ao reuni-las, temos três escolhas distintas. Ao reunir primeiro as peças, aparece ainda $\{a,b\}$. Ela não cabe inteira em nenhuma das bandejas originais.

O contraexemplo derruba a igualdade geral. Mesmo assim, metade da conjectura sobrevive. Se $X$ é subconjunto de $A$ ou de $B$, certamente é subconjunto de $A\cup B$. Acabamos de provar

$$
\mathcal P(A)\cup\mathcal P(B)\subseteq\mathcal P(A\cup B).
$$

A passagem inversa esconde uma troca de alcance. Dizer que **cada peça** de $X$ está em $A$ ou em $B$ permite que a resposta varie de peça para peça. Dizer que **a seleção inteira** cabe em $A$ ou cabe em $B$ exige uma única bandeja que sirva a todas. É a diferença entre uma escolha dependente e uma escolha comum.

Podemos descobrir exatamente quando essa diferença desaparece. Para repetir o contraexemplo dentro de bandejas maiores, precisamos de uma peça $a$ exclusiva de $A$ e outra $b$ exclusiva de $B$. Se nenhuma bandeja está contida na outra, as duas peças existem, pois cada não inclusão fornece uma testemunha. A seleção $\{a,b\}$ volta a impedir a igualdade.

Resta verificar se a ausência dessa obstrução basta. Quando $A\subseteq B$, a reunião de peças é $B$ e a reunião das listas de escolhas é $\mathcal P(B)$, pela propriedade que acabamos de provar sobre inclusão. Quando $B\subseteq A$, o mesmo raciocínio, com as letras trocadas, dá $\mathcal P(A)$ nos dois lados. Isso completa a caracterização,

$$
\mathcal P(A\cup B)=\mathcal P(A)\cup\mathcal P(B)
\iff
(A\subseteq B)\lor(B\subseteq A).
$$

Há uma segunda forma de descobrir a condição necessária. Lembre-se de que $A\cup B$ inteiro é uma das escolhas permitidas em $A\cup B$. Se a igualdade valesse, até essa seleção teria de caber em uma única bandeja. Se coubesse em $A$, teríamos $B\subseteq A$. Se coubesse em $B$, teríamos $A\subseteq B$. A seleção maior fornece uma prova curta. O par de peças exclusivas explica como a igualdade pode falhar com uma seleção de apenas duas peças.

### Contar elementos distintos

Um conjunto é **finito** quando podemos listar todos os seus elementos, uma única vez cada um, e terminar. A quantidade assim obtida é sua **cardinalidade**, escrita $|A|$. Usamos aqui o fato elementar de que mudar a ordem da contagem de objetos distintos, sem pular nem repetir nenhum, conserva o total. A lista vazia dá $|\varnothing|=0$. A lista cujo único item é o vazio dá $|\{\varnothing\}|=1$.

Se $A=B$, toda listagem completa e sem repetições de um serve ao outro. A volta falha mesmo com uma única peça. Para $a\ne b$, temos $|\{a\}|=|\{b\}|=1$, embora $\{a\}\ne\{b\}$.

Há um modo de recuperar a volta. Se $A\subseteq B$ e os conjuntos são finitos, podemos listar primeiro os elementos de $A$ e depois os elementos de $B$ que faltaram. Se houver ao menos um elemento restante, $B$ terá pelo menos um elemento a mais. Portanto,

$$
A\subseteq B\ \land\ |A|=|B|\quad\Longrightarrow\quad A=B
\qquad\text{para conjuntos finitos}.
$$

A finitude foi usada quando terminamos de listar $A$ e acrescentamos os que sobraram. Um conjunto de um bilhão de cartões, por mais demorada que seja a tarefa, continua finito. Já os inteiros positivos não cabem numa lista finita. Se a lista fosse completa, teria um maior termo, que poderíamos localizar comparando seus termos sucessivamente. O inteiro seguinte seria positivo e estaria ausente. Chamamos de **infinito** um conjunto que nenhuma lista finita esgota.

A diferença está na possibilidade de terminar, não no esforço previsto nem no uso de reticências. Comparar tamanhos no caso infinito exigirá uma ideia de comparação que dispense terminar a contagem. Por enquanto, os cálculos de cardinalidade que faremos referem-se a conjuntos finitos.

### Por que cada peça duplica as escolhas

Na bandeja $\{a,b,c\}$ encontramos oito subconjuntos. Poderíamos ter previsto esse número sem listar as escolhas? Considere primeiro todas as seleções feitas apenas com $a$ e $b$. Para cada uma, temos duas maneiras de decidir o destino de $c$.

| Seleção anterior | Deixar $c$ de fora | Incluir $c$ |
|---|---|---|
| $\varnothing$ | $\varnothing$ | $\{c\}$ |
| $\{a\}$ | $\{a\}$ | $\{a,c\}$ |
| $\{b\}$ | $\{b\}$ | $\{b,c\}$ |
| $\{a,b\}$ | $\{a,b\}$ | $\{a,b,c\}$ |

As duas colunas de resultados não se misturam. Basta olhar para $c$ para saber de qual delas uma seleção veio. E, se apagarmos $c$ da seleção final quando estiver presente, recuperamos a linha de origem. Essa operação de volta mostra por que não contamos nenhuma seleção duas vezes e por que não esquecemos nenhuma.

O lugar de $c$ pode ser ocupado por qualquer peça nova. Imagine agora que tenhamos listado os $n$ elementos distintos de $A$ em uma ordem fixa. Para cada elemento, registre “sim” se ele entra e “não” se fica fora. Um registro completo determina uma seleção. Dado qualquer subconjunto, basta ler seus elementos contra a lista para reconstruir o registro. Se dois registros divergem em uma posição, a peça daquela posição pertence a apenas uma das seleções. Da mesma forma, duas seleções distintas exigem alguma resposta diferente.

Antes da primeira decisão existe um único registro, o registro vazio. Cada decisão duplica os registros já formados, pois cada um admite os dois prolongamentos e deles podemos recuperar a parte anterior. Ao fim da lista, a quantidade inicial 1 foi multiplicada por 2 uma vez por elemento. O produto de $n$ fatores iguais a 2 é a potência $2^n$. Se não há fator algum, o valor inicial permanece 1, de acordo com $2^0=1$. Assim,

$$
\boxed{|\mathcal P(A)|=2^{|A|}}.
$$

No caso $A=\varnothing$, não há decisão a tomar, mas a seleção vazia está concluída. Isso concorda com a prova de que $\mathcal P(\varnothing)=\{\varnothing\}$. A distinção entre *nenhuma decisão* e *nenhuma possibilidade* é essencial aqui.

### Somar sem contar duas vezes

Se dois conjuntos finitos são disjuntos, podemos completar a lista do primeiro e prosseguir com a do segundo. Não falta ninguém na união e não há elemento que apareça nas duas listas. As quantidades se somam. Pelo mesmo motivo, podemos concatenar qualquer número finito de listas de partes disjuntas duas a duas, incluindo as listas vazias.

Voltemos aos pares e aos maiores que 5 da mesa. Temos seis pares e sete números maiores que 5. A soma 13 já excede a quantidade de cartões. Em vez de começar pela soma, separemos o que cada teste traz de exclusivo.

| Região | Elementos | Quantidade |
|---|---|---:|
| $A\setminus B$ | 2, 4 | 2 |
| $A\cap B$ | 6, 8, 10, 12 | 4 |
| $B\setminus A$ | 7, 9, 11 | 3 |

A união tem $2+4+3=9$ elementos. Na soma $6+7=(2+4)+(4+3)$, a lista central apareceu duas vezes. Precisamos retirar uma cópia dela.

A razão vale para quaisquer dois conjuntos finitos. Já provamos que $A$ se decompõe em $A\setminus B$ e $A\cap B$. Logo $|A\setminus B|=|A|-|A\cap B|$. Para obter a união inteira, basta acrescentar a $B$ essa parte exclusiva, disjunta de $B$. Assim,

$$
|A\cup B|=|A\setminus B|+|B|
$$

e, por substituição,

$$
\boxed{|A\cup B|=|A|+|B|-|A\cap B|}.
$$

Se os conjuntos são disjuntos, não há desconto. Se $A\subseteq B$, o desconto é $|A|$ inteiro e a união tem o tamanho de $B$. Entre esses extremos, a união nunca é menor que o maior dos conjuntos, pois contém ambos. Nunca excede a soma dos tamanhos e, num universo finito, também não pode exceder $|U|$.

Na mesa com doze posições, só de saber que as seleções têm tamanhos 6 e 7 já podemos garantir ao menos um cartão comum. Se não houvesse nenhum, precisaríamos de treze posições. Mais precisamente, a sobreposição pode variar de 1 até 6 quando só esses tamanhos são fixados. Para realizar qualquer inteiro $r$ de 1 a 6, fixe seis cartões para a primeira seleção e forme a segunda com $r$ deles e $7-r$ dos seis restantes. Há cartões suficientes dos dois lados. O limite sobre a sobreposição tornou-se uma descrição de todas as possibilidades porque construímos uma realização para cada valor.

### Escolher o que retirar

Às vezes a maneira mais simples de obter uma seleção consiste em contar o que sobra depois de dois cortes. A questão 16 da primeira fase da OBMEP de 2012, nível 2, explorava a presença do algarismo 2 e a ausência do 3 entre os números de 0 a 999. Vamos conservar os dois critérios e mudar o universo para etiquetas de duas casas, cada casa preenchida com um dos símbolos 0, 1, 2 e 3. Uma etiqueta pode começar por zero. Queremos identificar e contar as etiquetas que contêm pelo menos um 2 e nenhum 3.

Se $D$ é o conjunto das etiquetas com algum 2 e $T$ o das que contêm algum 3, procuramos $D\setminus T$. O primeiro impulso talvez seja localizar o 2. Ele pode estar à esquerda ou à direita, mas a etiqueta 22 aceita as duas descrições. Como evitar essa sobreposição?

Comece pela proibição. Dentro de $T^c$, só aparecem 0, 1 e 2. A tabela dá uma linha para cada primeira casa e uma coluna para cada segunda casa permitida.

| Primeira casa / segunda casa | 0 | 1 | 2 |
|:---:|:---:|:---:|:---:|
| 0 | 00 | 01 | 02 |
| 1 | 10 | 11 | 12 |
| 2 | 20 | 21 | 22 |

Das nove etiquetas, quatro não têm 2. São as quatro do canto superior esquerdo. Restam 02, 12, 20, 21 e 22. Cada uma ocupa uma única casa da tabela, inclusive 22. A contagem $9-4=5$ corresponde à identidade

$$
D\setminus T=T^c\setminus(D^c\cap T^c).
$$

De fato, depois de proibir o 3, retiramos exatamente os casos em que também faltava o 2. Poderíamos ter contado a última linha inteira e só as duas primeiras casas da última coluna. A segunda contagem, $3+2$, confirma a primeira por outra decomposição.

Aqui podíamos inspecionar cada etiqueta. O que ainda conseguiríamos reconstruir se alguém apagasse as etiquetas da tabela e nos entregasse apenas alguns totais?

### Investigação integradora — O problema dos três filtros

Um arquivo tem 14 registros distintos. Três filtros selecionam registros segundo critérios diferentes. Chamemos de $U$ o arquivo inteiro e de $A,B,C$ os conjuntos dos aprovados em cada filtro. Não recebemos a lista dos aprovados. O relatório preservou apenas as seguintes quantidades.

| Seleção | Quantidade de registros |
|---|---:|
| Arquivo inteiro $U$ | 14 |
| $A$ | 10 |
| $B$ | 8 |
| $C$ | 7 |
| $A\cap B$ | 6 |
| $A\cap C$ | 5 |
| $B\cap C$ | 4 |

Uma interseção de dois filtros inclui quem também passa no terceiro. Um registro pode não passar em nenhum. Ao receber o relatório, alguém conclui que todos os registros foram selecionados ao menos uma vez. Outra pessoa discorda e afirma que dois ficaram de fora.

Antes de decidir a quem dar razão, há uma pergunta anterior. **Pode existir um arquivo com esses totais?** O relatório soma 25 aprovações em apenas 14 registros. Isso seria impossível se cada registro pudesse receber só uma aprovação. Como há sobreposições, precisamos descobrir onde e quantas vezes os mesmos registros reaparecem.

#### A informação que falta dentro de uma interseção

Podemos começar por dois filtros. As quantidades conhecidas dão

$$
|A\cup B|=10+8-6=12.
$$

Há exatamente dois registros fora de $A\cup B$. Para descobrir se algum fica fora de todos, basta saber quantos desses dois são alcançados por $C$. O relatório diz que $C$ encontra cinco registros em $A$ e quatro em $B$. Mas $C$ inteiro só tem sete. Onde se esconderam as repetições?

Imagine abrir apenas a pasta de $C$. Dentro dela, separe os que estão em $A$ e os que estão em $B$. Alguém contado nas duas seleções está, ao mesmo tempo, em $A$, $B$ e $C$. Reciprocamente, qualquer registro dos três aparece nas duas. Chamemos de

$$
t=|A\cap B\cap C|
$$

a quantidade compartilhada. A união das duas seleções dentro de $C$ tem $5+4-t=9-t$ registros. Como $C$ tem sete, sobram

$$
7-(9-t)=t-2
$$

registros que passam **somente em $C$**. São exatamente os que $C$ acrescenta aos doze já encontrados. Daí

$$
\begin{aligned}
|A\cup B\cup C|&=12+(t-2)=10+t,\\
|U\setminus(A\cup B\cup C)|&=14-(10+t)=4-t.
\end{aligned}
$$

Esse caminho já liga a informação procurada a um único número desconhecido. Se todos foram encontrados, precisaremos de $t=4$. Se ficaram dois de fora, precisaremos de $t=2$. As contas dão condições para cada relato ser verdadeiro. Ainda devemos descobrir se o resto do relatório permite atendê-las.

#### Reconstruir de dentro para fora

Em um diagrama de Venn com três contornos, comece pela parte comum aos três. Ao escrever $t$ no centro, já sabemos quanto colocar nas três regiões que satisfazem exatamente dois critérios. Dos seis registros em $A\cap B$, tire os $t$ do centro. Sobram $6-t$ em $(A\cap B)\setminus C$. Pelo mesmo corte, sobram $5-t$ em $(A\cap C)\setminus B$ e $4-t$ em $(B\cap C)\setminus A$.

Para descobrir quantos estão somente em $A$, retire dos dez de $A$ os três grupos já conhecidos que ficam dentro dele. Agora os grupos retirados são disjuntos.

$$
\begin{aligned}
|A\setminus(B\cup C)|
&=10-(6-t)-(5-t)-t\\
&=10-6+t-5+t-t\\
&=t-1.
\end{aligned}
$$

Subtrair $6-t$ é retirar seis e devolver $t$, pois o grupo a retirar tinha $t$ registros a menos do que seis. O mesmo vale para $5-t$. Por fim, retiramos o próprio centro uma única vez. É essa a origem da cópia de $t$ que permanece no resultado.

Dentro de $B$ e de $C$, o mesmo procedimento dá

$$
\begin{aligned}
|B\setminus(A\cup C)|&=8-(6-t)-(4-t)-t=t-2,\\
|C\setminus(A\cup B)|&=7-(5-t)-(4-t)-t=t-2.
\end{aligned}
$$

A última linha recupera, por outro caminho, o número de registros que $C$ acrescenta a $A\cup B$.

Vamos registrar todas as regiões. Em cada perfil, as respostas V ou F se referem, da esquerda para a direita, à pertinência a $A$, a $B$ e a $C$. Assim, VVF exige os dois primeiros critérios e exclui o terceiro.

| Perfil | Região | Conjunto de registros | Quantidade |
|:---:|---|---|---:|
| VFF | Somente $A$ | $A\setminus(B\cup C)$ | $t-1$ |
| FVF | Somente $B$ | $B\setminus(A\cup C)$ | $t-2$ |
| FFV | Somente $C$ | $C\setminus(A\cup B)$ | $t-2$ |
| VVF | $A$ e $B$ sem $C$ | $(A\cap B)\setminus C$ | $6-t$ |
| VFV | $A$ e $C$ sem $B$ | $(A\cap C)\setminus B$ | $5-t$ |
| FVV | $B$ e $C$ sem $A$ | $(B\cap C)\setminus A$ | $4-t$ |
| VVV | Os três | $A\cap B\cap C$ | $t$ |
| FFF | Nenhum | $U\setminus(A\cup B\cup C)$ | $4-t$ |

Pense em desenhar o contorno $A$ acima e os contornos $B$ e $C$ abaixo, à esquerda e à direita, dentro do retângulo $U$. Os três devem se cruzar de maneira a deixar espaço para uma região central, para cada dupla sem a terceira, para cada parte exclusiva e para o exterior. Cada linha da tabela indica exatamente o lugar e o rótulo da região correspondente. Os números contam registros. Se a quantidade for zero, a região ficará marcada com 0, mesmo que haja espaço para desenhá-la.

Podemos conferir a cobertura sem o desenho. As três regiões de um único “sim” somam $3t-5$. As três de dois “sim” somam $15-3t$. Juntas contêm exatamente dez registros, seja qual for $t$. O centro soma mais $t$ à união. O exterior completa $10+t+(4-t)=14$. Descobrimos até uma informação que ninguém pediu. **Exatamente dez registros passam em um ou dois filtros**, embora ainda não saibamos quantos passam em apenas um.

#### Até onde os números obrigam

Cada quantidade da tabela precisa ser um inteiro não negativo. Se $t$ fosse 0 ou 1, a região exclusiva de $B$ teria quantidade negativa. Portanto $t\ge2$. Se $t$ fosse maior que 4, o centro teria mais elementos que $B\cap C$, que o contém. Também o exterior ficaria negativo. Portanto $t\le4$.

Entre esses limites, $t-1$ e $t-2$ são não negativos. As diferenças $6-t$, $5-t$ e $4-t$ também. O próprio $t$ conta registros, logo é inteiro. Restam os candidatos 2, 3 e 4.

| $t$ | Só $A$ | Só $B$ | Só $C$ | $AB$ sem $C$ | $AC$ sem $B$ | $BC$ sem $A$ | $ABC$ | Nenhum |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 4 | 3 | 2 | 2 | 2 |
| 3 | 2 | 1 | 1 | 3 | 2 | 1 | 3 | 1 |
| 4 | 3 | 2 | 2 | 2 | 1 | 0 | 4 | 0 |

Aqui $AB$, $AC$, $BC$ e $ABC$ são rótulos abreviados de interseções. Nas três colunas com “sem”, excluímos expressamente a terceira seleção. Assim, por exemplo, a quantidade $4$ na coluna $AB$ sem $C$ da primeira linha não substitui o $6$ do relatório. Os dois registros do centro ainda contam para aquele $6$.

#### De quantidades possíveis a arquivos que existem

Até aqui argumentamos que qualquer arquivo compatível precisa obedecer a uma das três linhas. Para saber se cada linha corresponde a algum arquivo, vamos construir os três.

Numere os registros de 1 a 14. Em cada linha, distribua-os na ordem dos oito perfis da tabela anterior, sem repetir um número. O primeiro grupo recebe a quantidade indicada na primeira região, o segundo recebe os próximos números e assim por diante. Um grupo de tamanho zero não consome registro algum. Como a soma é 14, o processo usa o arquivo inteiro e termina exatamente onde deve.

| Perfil | Registros para $t=2$ | Registros para $t=3$ | Registros para $t=4$ |
|:---:|---|---|---|
| VFF | 1 | 1, 2 | 1, 2, 3 |
| FVF | $\varnothing$ | 3 | 4, 5 |
| FFV | $\varnothing$ | 4 | 6, 7 |
| VVF | 2, 3, 4, 5 | 5, 6, 7 | 8, 9 |
| VFV | 6, 7, 8 | 8, 9 | 10 |
| FVV | 9, 10 | 10 | $\varnothing$ |
| VVV | 11, 12 | 11, 12, 13 | 11, 12, 13, 14 |
| FFF | 13, 14 | 14 | $\varnothing$ |

Cada coluna de registros é uma construção separada. Para formar $A$, junte os grupos cuja primeira resposta é V. Para $B$, use a segunda resposta. Para $C$, a terceira. Como cada registro foi colocado em um único grupo, esses três conjuntos lhe atribuem exatamente o perfil anunciado.

Vamos conferir o relatório. Nas três primeiras linhas do quadro seguinte somamos a parte exclusiva, as duas regiões de dupla pertinência dentro do conjunto e o centro. Nas últimas três, somamos a parte exclusiva da dupla e o centro.

| Quantidade recuperada | $t=2$ | $t=3$ | $t=4$ |
|---|---|---|---|
| $\lvert A\rvert$ | $1+4+3+2=10$ | $2+3+2+3=10$ | $3+2+1+4=10$ |
| $\lvert B\rvert$ | $0+4+2+2=8$ | $1+3+1+3=8$ | $2+2+0+4=8$ |
| $\lvert C\rvert$ | $0+3+2+2=7$ | $1+2+1+3=7$ | $2+1+0+4=7$ |
| $\lvert A\cap B\rvert$ | $4+2=6$ | $3+3=6$ | $2+4=6$ |
| $\lvert A\cap C\rvert$ | $3+2=5$ | $2+3=5$ | $1+4=5$ |
| $\lvert B\cap C\rvert$ | $2+2=4$ | $1+3=4$ | $0+4=4$ |

As seis quantidades coincidem com as originais em todos os casos. A necessidade excluiu qualquer outra linha. A construção estabeleceu a suficiência de cada uma das três. Concluímos que

$$
\boxed{|A\cap B\cap C|\in\{2,3,4\}}
$$

e que **todos os três valores são realizáveis**. Para cada um deles as oito quantidades foram forçadas. Há exatamente três distribuições regionais de cardinalidades.

#### Quanta informação uma nova pergunta fornece?

Podemos finalmente julgar os dois relatos iniciais.

| Registros nos três filtros | Registros em algum filtro | Registros em nenhum filtro |
|---:|---:|---:|
| 2 | 12 | 2 |
| 3 | 13 | 1 |
| 4 | 14 | 0 |

O primeiro relato descreve a última linha e o segundo descreve a primeira. Cada um é compatível com os dados. Nenhum é uma conclusão garantida. A linha do meio mostra ainda que os dois relatos podem estar errados sobre o arquivo real.

Se pudéssemos pedir apenas mais uma quantidade, qual valeria a pena pedir? Saber a cardinalidade da união resolve o problema, pois basta subtrair 10 dela para obter $t$. Saber a quantidade exterior também resolve, pois subtraindo-a de 4 obtemos $t$. E conhecer diretamente $t$ resolve todas as demais quantidades. Cada informação é suficiente. Nenhuma dessas perguntas específicas é indispensável.

Uma pergunta pode parecer nova e devolver apenas o que já sabíamos. Perguntar quantos passam em $A$ ou em $B$ dará 12 em qualquer construção. Perguntar quantos passam em um ou dois filtros sempre dará 10. Já a pergunta “existe algum registro que não passa em nenhum filtro?” tem utilidade desigual. Uma resposta negativa identifica $t=4$. Uma afirmativa ainda admite $t=2$ ou $t=3$.

Mesmo que recebamos a distribuição inteira, teremos descoberto **quais** registros passaram? Na construção para $t=3$, o registro 1 passa somente em $A$ e o 14 não passa em nenhum. Troque esses dois registros de lugar. Todas as quantidades permanecem iguais, mas $A$ perde o 1 e ganha o 14. Temos duas triplas de conjuntos distintas com a mesma distribuição. Três distribuições de tamanhos não significam três arquivos possíveis com os registros identificados.

#### O limite dos próprios filtros

Nas investigações da peça escondida em uma fileira e do documento nas gavetas, uma resposta “sim” selecionava certas posições. O perfil de respostas permitia comparar posições sem ver o objeto escondido. Aqui podemos fazer a leitura inversa. A cada registro associamos a seleção dos critérios que ele satisfaz.

Use $\alpha,\beta,\gamma$ como **nomes dos testes** de pertinência a $A,B,C$, respectivamente. São três nomes distintos, mesmo que dois testes venham a aprovar os mesmos registros. Um perfil VFV escolhe $\{\alpha,\gamma\}$. O perfil FFF escolhe $\varnothing$ e VVV escolhe $\{\alpha,\beta,\gamma\}$. Para reconstruir uma linha a partir da escolha, escreva V nos lugares dos testes escolhidos e F nos demais. Isso explica por que as oito linhas correspondem exatamente aos elementos de

$$
\mathcal P(\{\alpha,\beta,\gamma\}).
$$

Há oito escolhas formais. Uma escolha de testes pode não ser realizada por registro algum. Na construção para $t=4$, por exemplo, nem FVV nem FFF aparecem. Já para $t=3$ os oito perfis estão ocupados.

Agora fixe a construção para $t=3$. Os registros 5 e 6 têm perfil VVF. Alguém sugere escrever uma expressão suficientemente engenhosa com os três filtros para selecionar o 5 e rejeitar o 6. Talvez uma diferença dentro de um complementar, seguida de uma união. É possível?

Comecemos com uma tentativa. Os dois estão em $A\cap B$ e os dois estão fora de $C$. Logo $(A\cap B)\setminus C$ aceita ambos. O fracasso dessa tentativa ainda deixa intacta a possibilidade de haver outra melhor. Para excluir **todas** as tentativas, precisamos de uma razão que sobreviva a cada operação.

Se dois registros respondem igualmente aos testes de entrada de uma união, ambos recebem a mesma resposta à pergunta “algum sim?”. Na interseção, recebem a mesma resposta a “dois sim?”. Na diferença, concordam sobre “sim no primeiro e não no segundo”. Na diferença simétrica, concordam sobre haver discordância entre os testes. O complementar, tomado no mesmo $U$, apenas inverte a resposta dos dois.

Imagine calcular uma expressão qualquer, finita, resolvendo primeiro as operações internas. Se em algum momento os dois registros recebessem respostas diferentes, haveria uma **primeira** operação a separá-los. Antes dela, todas as respostas usadas como entrada ainda coincidiriam. Acabamos de verificar que nenhuma das operações permitidas consegue produzir essa primeira separação. Assim, nenhuma expressão construída exclusivamente com esses filtros e operações, no universo fixado, distingue os dois registros.

A recíproca é imediata e instrutiva. Se os perfis diferem, existe uma posição em que um recebe V e o outro F. O próprio filtro dessa posição já os distingue. Se quisermos selecionar precisamente o que recebeu F entre os dois, usamos o complementar. Para separar registros com o mesmo perfil precisamos obter informação nova sobre eles.

É uma limitação diferente da que encontramos no relatório. Novos totais podem decidir **quantos** registros ocupam cada região. Mesmo o conhecimento perfeito desses totais não atribui automaticamente um nome a cada ocupante. E até quem conhece os nomes e as regiões pode ser incapaz de exprimir uma seleção desejada usando apenas os três filtros.

### O que resta quando mudam os objetos

Na mesa de doze cartões, duas instruções dadas em ordens diferentes preservaram a mesma coleção. No arquivo, a igualdade das respostas de dois registros resistiu a toda uma sequência de operações. Para descobrir o alcance dessas conclusões, tivemos de formular com precisão a condição de entrada, procurar uma possível falha e justificar por que ela poderia ou não ocorrer. Uma pergunta de lógica tornou-se uma pergunta sobre objetos, e a demonstração nos permitiu responder por todas as escolhas admissíveis.

Há ainda uma coincidência curiosa. As três construções do arquivo usaram os mesmos 14 registros. Poderíamos substituir os registros por 14 cartões, ou por 14 marcas de lápis, sem alterar uma única conta. Poderíamos também manter os registros e substituir o numeral $14$ por uma fileira de marcas agrupadas em dez e quatro. O que permaneceu o mesmo em cada mudança?

Até aqui usamos os números para responder a perguntas sobre outros objetos. Agora a própria contagem pede explicação. O que nos permite reconhecer uma mesma quantidade em coleções tão diferentes? E como pode a escrita $14$, com apenas dois sinais, guardar a informação de um grupo de dez e mais quatro unidades? É por essas perguntas que começa o estudo dos **números naturais e dos sistemas de numeração**.

## Referências e leituras

### Conjuntos, representações e demonstrações

- Richard Hammack. *Book of Proof*, 3ª edição, versão 3.4. Capítulo 1, §§1.1 e 1.3–1.8, e capítulo 8, especialmente §§8.1–8.3 e exemplo 8.8. Pertinência, famílias, provas por inclusão e a inclusão sempre válida entre as coleções de escolhas na união.
- Kenneth H. Rosen. *Discrete Mathematics and Its Applications*, 8ª edição, §§2.1–2.2. Conjuntos como elementos e tradução lógica das operações. Os exemplos 12 e 13 do §2.2, p. 138, permitem comparar duas provas da distributividade.
- Gelson Iezzi e Carlos Murakami. *Fundamentos de Matemática Elementar*, vol. 1, *Conjuntos, funções*, 9ª edição. Atual, 2013. Capítulo II, especialmente itens 19, 27–32 e 39. Terminologia, inclusão, conjunto das partes, reunião e complementar relativo.
- Oscar Levin. *Discrete Mathematics: An Open Introduction*, 4ª edição, §1.5, proposição 1.5.4 e exemplo 1.5.5. Acompanhamento de um elemento em uma cadeia de inclusões e raciocínio por casos.
- Donna Kirk e colaboradores. [*Contemporary Mathematics*](https://openstax.org/details/books/contemporary-mathematics). OpenStax, §1.3, “Understanding Venn Diagrams”. Interpretação do universo e das regiões em representações de conjuntos.

### Problemas e caminhos de investigação

- Yuriko Yamamoto Baldin e Aparecida Francisco da Silva. *Resolução de problemas na sala de aula*, vol. 1. IMPA, 2016, §2.6, pp. 42–43. Fonte da questão 16 da OBMEP 2012, nível 2, primeira fase. A adaptação substitui os números de 0 a 999 por etiquetas de duas casas sobre quatro símbolos e pede também a identificação das etiquetas.
- Dmitri Fomin, Sergey Genkin e Ilia Itenberg. *Mathematical Circles (Russian Experience)*, tradução de Mark Saul, p. 108. Separação das escolhas segundo a presença ou ausência de um elemento distinguido.
- Paul Zeitz. *The Art and Craft of Problem Solving*, 2ª edição, §6.2, “Counting Subsets”. Organização das seleções por tamanho e contagem por grupos disjuntos.
- George Pólya. *How to Solve It*, 2ª edição, parte I, “Looking Back”. Reexame de uma solução para encontrar outra via ou recuperar informação adicional.
- Imre Lakatos. *Pruebas y refutaciones*, tradução espanhola de Carlos Solís, capítulo 1, §3. Distinção entre uma objeção a uma passagem do argumento e a refutação da conjectura.
- Roger B. Nelsen. *Proofs Without Words: Exercises in Visual Thinking*. Mathematical Association of America, 1993, introdução, p. vi. Uso de pistas visuais na descoberta de um argumento.
