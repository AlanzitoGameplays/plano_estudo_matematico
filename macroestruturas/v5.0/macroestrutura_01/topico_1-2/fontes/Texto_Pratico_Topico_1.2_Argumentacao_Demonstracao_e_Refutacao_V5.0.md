# 1.2 — Argumentação, Demonstração e Refutação

*Plano de Estudo Matemático V5.0 — Programa de Formação Matemática Fundamental*  
*Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático*

**Texto Mestre Prático · Definitivo e congelado · Aprovado em 1 de janeiro de 2027**

## Exercícios

Uma resposta pode acertar a conclusão e ainda deixar sem explicação o passo decisivo. Antes de consultar o gabarito, registre o que você usou, o que conseguiu estabelecer e o que ainda falta. Se mudar de ideia, preserve a passagem que motivou a revisão.

Use a lógica clássica e domínios não vazios. V e F representam verdadeiro e falso. Uma sequência como VF indica os valores na ordem das letras apresentadas. Nos intervalos de inteiros indicados por “de … a …”, inclua os extremos. Quando a questão deixar o método livre, escolha uma via e justifique as decisões de que a prova depende.

### I — Ler e examinar argumentos

#### 1. Uma conclusão, dois caminhos

Uma oficina registra três fatos sobre uma peça. Toda peça aprovada na inspeção recebe um selo. Toda peça com selo pode sair. Esta peça foi aprovada na inspeção.

(a) Reconstrua o argumento que autoriza a saída. Separe premissas, conclusão intermediária e conclusão final. Traduza a cadeia usando $p,q,r$, nessa ordem, para aprovação, selo e autorização de saída.

(b) Em outro relatório, a única informação particular é que a peça pode sair. As duas regras continuam valendo. Pode-se concluir que ela foi aprovada? Dê duas situações completas que sustentem seu veredicto.

#### 2. Quatro registros

Em cada linha, julgue a validade da forma para letras independentes e a solidez na valoração indicada. Quando a forma falhar, exiba uma linha falsificadora, mesmo que precise mudar a valoração fornecida.

| Registro | Premissas | Conclusão | $(p,q)$ |
|---|---|---|---|
| A | $p\to q$, $p$ | $q$ | VF |
| B | $p\to q$, $q$ | $p$ | VV |
| C | $p\to q$, $\neg q$ | $\neg p$ | FF |
| D | $p\to q$, $\neg p$ | $\neg q$ | FF |

Quais registros têm todas as premissas e a conclusão verdadeiras na linha dada? O que ainda separa esses registros?

#### 3. Construa o argumento

Use uma premissa $A$ e uma conclusão $B$, ambas construídas com uma ou ambas as letras $p,q$. Para cada linha, decida se é possível realizar o pedido. Quando for possível, dê as fórmulas e a valoração em que têm os valores pedidos. Verifique a validade ou a invalidade separadamente.

| Pedido | $A$ | $B$ | Forma |
|---|---|---|---|
| 1 | V | F | válida |
| 2 | F | F | válida |
| 3 | F | V | válida |
| 4 | V | V | inválida |
| 5 | F | F | inválida |

Crie ainda um argumento sólido de conclusão falsa ou explique por que não pode existir.

#### 4. O que se perdeu na abreviação?

De “$n$ é múltiplo de 6” conclui-se “$n$ é múltiplo de 3”. Justifique a passagem para um inteiro arbitrário. Um leitor abrevia as frases por $p,q$ e contesta a passagem exibindo VF. A objeção atinge qual argumento?

Investigue a passagem inversa entre todos os inteiros e depois na lista $-6,0,2,6,10$. Explique a diferença sem mudar o significado de múltiplo.

#### 5. A ficha de controle

Considere os registros $A:p\lor q$, $B:p\to r$, $C:q\to s$, $D:\neg r$.

(a) Construa uma cadeia que estabeleça $s$ e anote, para cada conclusão, de quais registros ela depende. Mostre que retirar qualquer um deles permite $s$ falsa. Traduza a validade da passagem dos quatro registros para $s$ em uma afirmação sobre uma única fórmula proposicional e justifique a tradução.

(b) Acrescente $E:\neg s$. Um auditor afirma que agora pode deduzir tanto $t$ como $\neg t$, para uma letra nova. Examine a alegação e explique o que ela informa sobre a ficha e sobre o valor real de $t$.

#### 6. O nome da testemunha

Em uma turma não vazia, toda pessoa que entregou o projeto recebeu uma devolutiva. Alguém entregou o projeto. Alguém pediu revisão.

Escreva as premissas com quantificadores. Um relatório conclui que alguém recebeu uma devolutiva e que alguém que recebeu uma devolutiva pediu revisão. Examine separadamente as duas conclusões. Qual seria o menor tamanho de turma capaz de separar seus valores? Proponha uma regra adicional suficiente para a segunda conclusão, sem simplesmente afirmá-la.

#### 7. Até onde vai a escolha?

Em $D=\{1,2,3,4\}$, escreva simbolicamente e julgue os dois pedidos.

(a) Para cada $x$, escolher um $y$ de $D$ diferente de $x$.

(b) Escolher um $y$ de $D$ que seja diferente de qualquer $x$ de $D$.

Examine a tentativa “Escolho $x=1$. Como $y=2$ funciona, está demonstrado (a)”. Reescreva a justificativa de modo que funcione em toda lista finita de pelo menos dois inteiros distintos. Qual hipótese sobre a lista é indispensável?

#### 8. Um texto fora de ordem

Reconstrua uma pequena exposição usando os registros abaixo. Indique quais são definição, resultado admitido, lema, teorema principal e corolário. Complete as justificativas e mostre as dependências.

- A. Se $u$ e $v$ são triplos, $u-v$ é triplo.
- B. A diferença de dois inteiros é inteira e vale a distributividade.
- C. Chamaremos de triplo um inteiro da forma $3k$, com $k$ inteiro.
- D. Para qualquer inteiro $a$, $3a-12$ é triplo.
- E. Se $u=3a$ e $v=3b$, então $u-v=3(a-b)$.

Antes de conhecer a prova, alguém observa D para cinco valores e propõe A. Que estatuto tem A nesse instante? Qual a diferença entre usar B como resultado admitido e adotá-lo como axioma de uma teoria?

### II — Construir demonstrações

#### 9. Uma prova para completar

Se $d$ é inteiro positivo e $u,v$ são múltiplos inteiros de $d$, demonstre que $2u-3v$ também é múltiplo de $d$. Complete o rascunho e explique cada lacuna.

$$
u=dj,\quad v=d\,\square,\qquad
2u-3v=d(\square).
$$

Por que preencher a primeira lacuna com $j$ sem nenhuma justificativa restringiria o problema? Escreva uma versão geral para $au+bv$, especificando os valores permitidos de $a,b$.

#### 10. A diferença entre dois registros

Prove diretamente que, se os inteiros $a,b$ deixam a mesma diferença em relação a dois múltiplos de 5, isto é, $a=5u+r$ e $b=5v+r$ para inteiros $u,v,r$, então $a-b$ é múltiplo de 5. Prove a volta, construindo $u,v,r$ a partir de $a-b=5k$. É preciso exigir que $r$ seja positivo?

#### 11. A moldura

O quadro representa pontos em quatro linhas e quatro colunas. Cada letra ocupa uma posição. A indica um ponto antigo e N um ponto acrescentado.

| Linha | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | A | A | A | N |
| 2 | A | A | A | N |
| 3 | A | A | A | N |
| 4 | N | N | N | N |

Represente, por um desenho ou pela descrição de cada linha, o aumento de um quadrado de lado 5 para um de lado 6, contando pontos por lado. Descubra e prove uma expressão para a quantidade acrescentada na passagem de $n$ para $n+1$. Faça duas contagens da parte nova que tratem o canto de maneiras diferentes. Até onde o desenho justifica sua igualdade? Investigue o caso zero e os inteiros negativos.

#### 12. Uma meta intermediária

Dados inteiros $a,b,c$ com $a\ge b+2$ e $b\ge c+3$, deseja-se provar $2a+b\ge3c+13$.

Examine três candidatos a passo intermediário. Para cada um, diga se basta para a meta, considerando apenas o candidato, e se decorre dos dados.

1. $a\ge c+5$ e $b\ge c+3$.
2. $2a+b\ge3c+10$.
3. $a\ge c+6$ e $b\ge c+3$.

Escreva a prova final e determine se 13 pode ser aumentado.

#### 13. Do fim para o começo

Para um inteiro dado $t$, deseja-se um inteiro $x$ com $3(x-2)+5=t$. Trabalhe de trás para a frente para descobrir uma condição sobre $t$. Depois demonstre em ordem direta que sua condição basta. Identifique as transformações reversíveis e decida se substituir a equação por $[3(x-2)+5]^2=t^2$ conserva sempre as soluções.

#### 14. Quais casos bastam?

Para $a,b$ inteiros, seja $M$ o maior dos dois valores, admitida igualdade. Queremos mostrar que $2M\ge a+b$. Compare três divisões do trabalho.

- I. $a>b$ ou $b>a$.
- II. $a\ge b$ ou $b\ge a$.
- III. $a=b$, $a>b$ ou $a<b$.

Diga quais cobrem o domínio. Use II para demonstrar o resultado e caracterize a igualdade. Explique quando se pode escrever “sem perda de generalidade, $a\ge b$”. A mesma redução serviria para investigar se $2a\ge a+b$ para toda dupla?

#### 15. Três valores

Demonstre que, entre três inteiros cuja soma é ímpar, há um número ímpar de parcelas ímpares. Prove a recíproca. Um leitor resolve apenas os casos “o primeiro é ímpar” e “o segundo é ímpar”. O que falta para esse plano funcionar?

#### 16. Uma igualdade que escolhe o par

Caracterize todos os inteiros $s$ para os quais há inteiros $a,b$ com $a+b=s$ e $b-a=4$. Quando houver solução, prove que a dupla ordenada é única. Refaça a caracterização exigindo $a,b$ positivos. Dê um exemplo que distinga os dois domínios.

#### 17. As três etiquetas

Os números 1, 2 e 3 são distribuídos sem repetição em três posições A, B, C. Em todas as versões, A recebe valor menor que B.

| Versão | Exigências adicionais |
|---|---|
| I | C é ímpar |
| II | C é ímpar e A é par |
| III | C é ímpar, A é par e B é menor que 3 |

Determine todas as distribuições em cada versão. Em quais há no máximo uma? Em quais há exatamente uma? Examine a frase “Em III, A só pode ser 2, portanto o problema tem solução”.

#### 18. Duas leituras de um total

Uma fita tem $n$ casas, com $n$ inteiro positivo. Cada casa recebe um inteiro de 1 a 4. Prove que qualquer total inteiro $s$ entre $n$ e $4n$, inclusive, pode ser obtido. Sua construção deve funcionar sem pressupor que $s$ seja múltiplo de $n$. Para um comprimento fixado, quando o total determina uma única fita ordenada?

#### 19. Um limite para a distância

Escolhem-se quatro inteiros distintos de 1 a 16. Determine o maior inteiro $d$ para o qual é possível manter quaisquer dois escolhidos a uma distância de pelo menos $d$. Identifique todas as escolhas que atingem esse valor. Distância é o maior valor menos o menor.

### III — Escolher e transformar estratégias

#### 20. O que negar?

Escreva a negação exata de cada objetivo. Para o primeiro, escreva também a contrapositiva da condicional interna. Diga o que seria assumido provisoriamente em uma prova por contradição de cada objetivo.

(a) Para quaisquer inteiros $a,b$, se $a+b>12$, então $a>5$ ou $b>7$.

(b) Existe um inteiro positivo $m$ tal que $m^2>50$.

(c) Existe exatamente um inteiro $x$ tal que $3x+1=10$.

Conclua (a) por contraposição. Para (c), explique por que supor duas soluções distintas resolve apenas parte da tarefa.

#### 21. A diferença de quadrados

Demonstre por contraposição que, para inteiros $a,b$, se $a^2-b^2$ é ímpar, então $a$ e $b$ têm paridades diferentes. Depois decida se a recíproca vale. Procure uma forma de resolver a segunda tarefa sem expandir quadrados de expressões literais.

#### 22. Entre dois extremos

Demonstre por contradição que não há inteiro $k$ com $8<3k<9$. Registre a hipótese temporária, a incompatibilidade e o que se pode concluir sobre $k$ depois de descartá-la.

Compare com o argumento “Testei $k=2$ e $k=3$ e nenhum serve”. Complete essa segunda via para que seja conclusiva. Qual delas se estende imediatamente à expressão $7k+4$ entre dois inteiros consecutivos quaisquer?

#### 23. Uma afirmação sobre todos os dias

Durante uma quantidade positiva e finita de dias, uma oficina entregou um número inteiro não negativo de peças por dia. No total entregou menos que quatro vezes o número de dias.

Demonstre por contradição que houve um dia com no máximo três entregas. Os dados bastam para indicar o dia? Para um registro completo, descreva um procedimento que encontre um dia adequado. Explique por que as duas perguntas têm alcances diferentes.

#### 24. Duas soluções na lousa

Queremos provar que, para $a,b$ inteiros positivos, $a+b\le ab+1$.

**Solução A.** Como $(a-1)(b-1)\ge0$, temos $ab-a-b+1\ge0$ e segue o resultado.

**Solução B.** Em um quadro de $a$ linhas e $b$ colunas, marque a primeira linha e a primeira coluna. Há $a+b-1$ casas marcadas e elas cabem nas $ab$ casas do quadro.

Reconstrua os passos omitidos e determine quando há igualdade. Compare a função da positividade nas duas provas. Qual delas permite decidir diretamente o que ocorre se ambos os números forem não positivos? E se somente um for zero e o outro for positivo?

#### 25. O rascunho de uma busca

Dados inteiros $x,y$ com $x+y\ge10$, deseja-se provar que $3x+3y+2\ge32$. Um rascunho tenta estabelecer $x\ge5$ e $y\ge5$. Outro começa pela meta e chega a $x+y\ge10$.

Determine o que cada caminho permite concluir. Transforme o segundo em prova. Agora troque a meta por $4x+2y\ge30$, mantendo a hipótese inicial. Escolha uma estratégia e decida se ela ainda vale. Explique por que a primeira tentativa pode ter o mesmo defeito nos dois problemas sem que os veredictos sejam iguais.

#### 26. Um par entre cinco

Cinco inteiros somam 20. Prove que há dois deles, em posições distintas, cuja soma é pelo menos 8. Investigue se é sempre possível exigir soma maior que 8. Escolha o método e explique por que considerar somente o maior dos cinco não encerra imediatamente a prova.

#### 27. A passagem entre dois valores

Uma sequência finita de inteiros começa em 2 e termina em 17. Entre posições consecutivas o valor pode aumentar ou diminuir, mas a distância entre eles é no máximo 2. Prove que a sequência contém 9 ou 10. Determine se algum desses valores, tomado separadamente, é obrigatório. Registre a decisão que tornou seu argumento possível.

### IV — Refutar, diagnosticar e reconstruir

Nas questões que trazem uma tentativa, julgue separadamente a afirmação e o argumento. Se houver uma primeira passagem injustificada, indique-a. Se as passagens forem corretas, diga se bastam. Complete ou repare a prova quando o enunciado for verdadeiro. Quando for falso, apresente uma refutação admissível. Distinga qualquer mudança de enunciado de uma correção da prova.

#### 28. Uma conta com duas letras

**Afirmação.** Para inteiros $a,b$, se $a+b$ é par, então $a-b$ é par.

**Tentativa.** (1) Escreva $a+b=2k$ para algum inteiro $k$. (2) Então $a=2k-b$. (3) Logo $a-b=2(k-b)$. (4) Portanto a diferença é par.

Uma objeção diz que o passo 3 só funciona quando $k\ge b$. Julgue também a objeção.

#### 29. Os primeiros valores

**Afirmação.** Para todo inteiro positivo $n$, $n^2+n+2$ é par.

**Tentativa.** Para $n=1,2,3,4$, os resultados são 4, 8, 14 e 22. Como todos são pares e os números testados são consecutivos, o mesmo padrão vale para todo $n$ positivo.

Decida ainda se trocar o domínio por todos os inteiros exige uma nova ideia.

#### 30. Uma igualdade de produtos

**Afirmação.** Se $a,b$ são inteiros e $a(a-2)=b(a-2)$, então $a=b$.

**Tentativa.** (1) Subtraindo, $(a-b)(a-2)=0$. (2) Cancelando $a-2$, resulta $a-b=0$. (3) Logo $a=b$.

Determine, além do veredicto, todas as duplas que satisfazem a igualdade inicial e dê uma hipótese adicional que permita manter a conclusão proposta.

#### 31. As páginas do caderno

Uma página anuncia o resultado A, “a soma de dois múltiplos de 7 é múltiplo de 7”. Outra anuncia B, “se $u,v$ são múltiplos de 7, então $u+v+7$ é múltiplo de 7”.

Para demonstrar A, o autor invoca B e retira 7, observando que $7k-7=7(k-1)$. Para demonstrar B, invoca A e soma 7, observando que $7k+7=7(k+1)$. Nenhum dos dois resultados foi demonstrado antes no caderno.

Examine cada passagem local e a dependência do conjunto. Reescreva o trecho de forma que uma página possa sustentar a outra. Se a questão 9 já tiver sido demonstrada, explique como ela muda a dependência entre as páginas.

#### 32. A busca de um exemplo

**Afirmação.** Existe um inteiro $n$ de 1 a 20 que é múltiplo de 4 e tal que $n+1$ é múltiplo de 5.

**Tentativa.** (1) O número 8 é múltiplo de 4. (2) Para $n=9$, $n+1$ é múltiplo de 5. (3) As duas exigências têm testemunhas no domínio, logo existe o número procurado.

Investigue também o que acontece ao limitar o domínio aos inteiros de 5 a 19.

#### 33. Uma estimativa

**Afirmação.** Para todo inteiro $n\ge2$, $n^2\ge2n$.

**Tentativa.** Como $n\ge2$, temos $n\ge1$. Portanto, $n^2\ge n$.

Um segundo leitor sugere acrescentar “e $n\ge2n$”. Compare o que cada versão estabelece.

#### 34. Dois quadrados

**Afirmação.** Para inteiros $a,b$, se $a<b$, então $a^2<b^2$.

**Tentativa.** Se ambos são positivos, multiplicamos $a<b$ por $a$ e por $b$, obtendo $a^2<ab<b^2$. Se ambos são negativos, trocamos os sinais e usamos o caso anterior. Assim cobrimos todas as possibilidades.

Proponha uma versão verdadeira restringindo o domínio e outra que, mantido $a<b$, caracterize exatamente quando $a^2<b^2$.

#### 35. Duas divisões

**Afirmação.** Um inteiro é múltiplo de 6 se, e somente se, é múltiplo de 2 e de 3.

**Tentativa.** Escreva $n=6k$. Então $n=2(3k)=3(2k)$. Isso conclui a demonstração.

Um leitor acrescenta “basta ler as igualdades de trás para a frente”. Avalie o acréscimo e apresente uma resposta completa sem recorrer à fatoração em primos.

#### 36. A senha

Uma senha tem três algarismos distintos, escolhidos entre 1, 2, 3 e 4. A soma é 6 e a leitura da esquerda para a direita é estritamente crescente.

**Tentativa.** “A senha é 123. Ao retirar a exigência de ordem, já não podemos garantir que seja 123. Então, sob as novas regras, 123 é impossível.”

Examine as duas conclusões. Determine todas as senhas em cada regime e decida se retirar uma exigência, mantendo as demais, pode eliminar uma solução antiga. Justifique em geral.

#### 37. Três promessas sobre um mesmo quadro

Um quadro tem um número positivo e finito de linhas e de colunas. Cada casa está marcada ou vazia. Escreva $R(x,y)$ para “a casa da linha $x$ e da coluna $y$ está marcada”.

Demonstre ou refute cada afirmação. Nos casos de refutação, construa um quadro e escreva com quantificadores a negação da conclusão. Escolha uma afirmação que tenha refutado e descubra uma restrição adicional que a torne verdadeira sem exigir diretamente sua conclusão.

(a) Se toda linha tem exatamente uma marca, existe uma coluna marcada em todas as linhas.

(b) Se existe uma coluna marcada em todas as linhas e cada linha tem no máximo uma marca, existe exatamente uma coluna marcada em todas as linhas.

(c) Se cada par de linhas distintas tem alguma coluna em que ambas estão marcadas e há pelo menos três linhas, existe uma coluna marcada em todas as linhas.

### V — Investigar, demonstrar e caracterizar

Nas investigações, escolha como registrar as possibilidades. Guarde uma conjectura inicial e indique o que a confirmou ou obrigou a revê-la. Uma caracterização precisa explicar tanto as possibilidades quanto as exclusões. Para um custo mínimo, apresente uma realização e exclua custos menores.

#### 38. A oficina de peças

Um estoque contém peças curtas e longas. Pode-se unir duas curtas para formar uma longa ou dividir uma longa em duas curtas. Cada operação exige que as peças usadas estejam disponíveis. As peças de um mesmo tipo são indistinguíveis. Um registro $(c,l)$ informa quantas peças curtas e longas há, nessa ordem, com ambas as quantidades inteiras não negativas.

A partir de $(7,2)$ investigue os alvos $(1,5)$, $(3,3)$ e $(9,1)$. Descubra um critério para decidir se um estoque qualquer pode ser transformado em outro e determine o menor custo em operações sempre que houver solução. Refaça a análise se a divisão for proibida. Admita zero operações.

#### 39. Três medições sem nomes

Três objetos têm pesos inteiros positivos, possivelmente iguais. Pesam-se as três duplas de objetos distintos, uma vez cada. Restaram os resultados em ordem crescente ou com empates, sem identificação das duplas.

Investigue os relatórios $(7,9,12)$, $(4,7,11)$ e $(5,6,8)$. Descubra uma condição necessária e suficiente para que um relatório de inteiros positivos $u\le v\le w$ seja possível. Em que sentido os pesos ficam determinados? O que se pode afirmar sobre a identidade do objeto mais pesado?

#### 40. Quando termina a colocação?

Uma faixa tem $3k$ casas em linha, com $k$ inteiro positivo. Cada peça cobre duas casas vizinhas e não pode se sobrepor a outra. Começando com a faixa vazia, colocam-se peças até não haver espaço para mais uma. Não se pode deslocar uma peça já colocada.

Para 12 casas, construa finais com quantidades diferentes de peças. Descubra e prove, para todo $k$, a menor e a maior quantidade de peças que um final pode ter. Explique por que a impossibilidade de continuar pode ocorrer antes de se atingir o maior número.

#### 41. A regra da vizinhança

Uma fileira tem $N$ fichas claras ou escuras, com $N$ inteiro positivo. Uma jogada vira exatamente duas fichas de posições consecutivas. Cada uma muda para a outra cor. São permitidas sequências finitas de jogadas, inclusive a sequência vazia.

No quadro, C significa clara e E escura. Em cada linha, a leitura vai da posição 1 até a 6.

| Situação | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Início | E | C | E | E | C | E |
| Alvo A | C | C | C | C | C | C |
| Alvo B | C | C | E | E | C | C |
| Alvo C | C | E | C | E | C | E |

Investigue cada alvo a partir do início. Depois caracterize todas as transformações possíveis entre duas fileiras de mesmo tamanho e descubra como determinar o número mínimo de jogadas para qualquer transformação possível. Compare com o jogo irrestrito da teoria.

#### 42. Uma palavra pode virar outra?

Uma palavra finita usa apenas A e B. A palavra vazia também é permitida. Em uma operação pode-se apagar duas letras vizinhas diferentes ou inserir AB ou BA em qualquer espaço, inclusive nas pontas.

Investigue se AABBA pode virar ABA, se ABBA pode virar BAAB e se AA pode virar BB. Procure um critério completo para transformar uma palavra em outra. Depois proíba inserções e examine se o critério permanece suficiente, mesmo quando o alvo é mais curto. Justifique a resposta.

#### 43. O arquivo fechado

Há $N$ gavetas em linha, numeradas de 1 a $N$. Uma delas contém um documento. Cada consulta escolhe um trecho de gavetas consecutivas, de $a$ até $b$, inclusive, com $1\le a\le b\le N$, e recebe apenas “sim” ou “não” à pergunta “o documento está nesse trecho?”. Todos os trechos são entregues por escrito antes da primeira resposta. As respostas vêm na ordem das consultas e são sempre corretas.

Com três consultas, qual é o maior número de gavetas para o qual se pode garantir a identificação? Construa um plano e demonstre que nenhum plano atende a uma fileira maior.

Generalize para qualquer número positivo $k$ de consultas. Determine também quantas consultas são necessárias para uma única gaveta e se, com três consultas, escolher cada trecho depois de ouvir as respostas anteriores muda o máximo. Justifique os limites e as realizações.

## Gabarito comentado

### I — Ler e examinar argumentos

#### 1. Uma conclusão, dois caminhos

(a) As premissas são $p\to q$, $q\to r$ e $p$. Aplicando a primeira regra à aprovação obtemos $q$, o selo. Aplicando a segunda a esse resultado obtemos $r$. Cada passagem usa uma condicional e seu antecedente. Aceitos os três fatos como verdadeiros, o argumento é sólido.

(b) VVV e FFV satisfazem as regras e a autorização, mas discordam sobre a aprovação. A segunda linha refuta a inferência de $r$ para $p$. A primeira mostra que a aprovação continua possível.

#### 2. Quatro registros

A é válido. Premissas verdadeiras obrigariam $q$, mas em VF a condicional é falsa, logo falta solidez. B é inválido, pois FV conserva as premissas e perde $p$. C é válido, já que $q$ falsa exclui $p$ verdadeira sob a condicional. Em FF as duas premissas são verdadeiras, portanto C é sólido. D falha em FV, onde $p$ é falsa e $q$ verdadeira. B e D não são sólidos.

B, C e D têm apenas verdades na linha dada. Só C impede que outra linha conserve todas as premissas e falsifique a conclusão.

#### 3. Construa o argumento

O pedido 1 já fornece a linha que refutaria a validade. Nos pedidos 2 e 3 use $A=p\land q$ e $B=p$. A conjunção verdadeira obriga $p$. FF realiza o pedido 2 e VF realiza o 3.

Nos pedidos 4 e 5 use $A=p$ e $B=q$. VV e FF realizam os valores pedidos. A mesma linha VF refuta a validade de ambos. Outras soluções exigem conferir os valores locais e, separadamente, todas as linhas relevantes para a validade. Um argumento sólido teria premissas verdadeiras e seria válido, o que exclui conclusão falsa.

#### 4. O que se perdeu na abreviação?

Se $n=6k$ com $k$ inteiro, então $n=3(2k)$, com $2k$ inteiro. VF refuta $p\models q$ para letras independentes, mas nenhum inteiro realiza essa linha com os significados dados. A conta recupera a relação apagada pela abreviação.

Na volta, 3 é múltiplo de 3 e não de 6. Na lista, os únicos múltiplos de 3 são $-6,0,6$, todos múltiplos de 6. A restrição do domínio eliminou as exceções.

#### 5. A ficha de controle

(a) B e D dão $\neg p$. Com A, resta $q$. Com C, segue $s$. Assim $\neg p$ depende de B e D, $q$ de A, B e D, e $s$ das quatro. Na ordem $p,q,r,s$, as linhas abaixo tornam verdadeiros os três registros mantidos e falsa a conclusão.

| Retirado | Linha |
|---|---|
| A | FFFF |
| B | VFFF |
| C | FVFF |
| D | VFVF |

A fórmula

$$
((p\lor q)\land(p\to r)\land(q\to s)\land\neg r)\to s
$$

é uma tautologia. Uma linha que a falsificasse precisaria satisfazer as quatro premissas e falsificar $s$, exatamente o que a cadeia excluiu.

(b) As quatro primeiras informações obrigam $s$, incompatível com E. Nenhuma valoração torna verdadeiras as cinco premissas. Falta, portanto, uma linha que refute qualquer das duas consequências. A validade é vacuosa. A ficha não pode descrever fielmente uma situação e não determina qual valor $t$ tem na realidade.

#### 6. O nome da testemunha

Com $E,D,R$ para entrega, devolutiva e revisão, temos $\forall x\,(E(x)\to D(x))$, $\exists x\,E(x)$ e $\exists x\,R(x)$. Chame de $a$ uma pessoa que entregou. A regra vale em particular para $a$, logo $D(a)$ e, portanto, $\exists x\,D(x)$.

Já $\exists x\,(D(x)\land R(x))$ pode falhar. Ana entregou, recebeu e não pediu revisão. Beto só pediu revisão. Com uma pessoa as testemunhas coincidiriam, portanto duas é o mínimo. A regra $\forall x\,(R(x)\to E(x))$ basta, pois quem pediu revisão entregou e recebeu. Vale outra regra compatível com os fatos que garanta uma testemunha comum.

#### 7. Até onde vai a escolha?

(a) $\forall x\in D\,\exists y\in D\,(y\ne x)$ é verdadeira. A tentativa resolve uma instância. O valor 1 foi fixado por conveniência e o argumento não cobre $x=2$, por exemplo.

Escolha dois valores distintos $a,b$ da lista. Dado $x$ arbitrário, use $a$ se $x\ne a$ e $b$ se $x=a$. As duas respostas são permitidas e diferem da entrada. É indispensável haver dois valores distintos, pois repetir um único valor não oferece alternativa.

(b) $\exists y\in D\,\forall x\in D\,(y\ne x)$ é falsa. Fixado qualquer candidato, $x=y$ o derrota. A escolha de (a) podia depender de $x$.

#### 8. Um texto fora de ordem

Uma ordem possível é C, B, E, A, D. C fixa o vocabulário. B é aceito aqui sem prova. O lema E segue por substituição e distributividade de B. Para o teorema A, tome triplos arbitrários $u=3a,v=3b$ por C. E fornece a expressão e B garante que $a-b$ é inteiro. C permite concluir. D é corolário de A, pois $3a$ e $12=3\cdot4$ são triplos.

B e C podem trocar de ordem. O papel de lema ou teorema depende da finalidade da exposição. Com os testes apenas, A é conjectura. Um axioma é escolhido como ponto de partida de uma teoria. Admitir B neste estudo dispensa refazer aqui uma justificativa que pode existir em outro desenvolvimento.

### II — Construir demonstrações

#### 9. Uma prova para completar

Existem inteiros $j,k$ com $u=dj$ e $v=dk$. Logo $2u-3v=2dj-3dk=d(2j-3k)$. O fator $2j-3k$ é inteiro. Reutilizar $j$ imporia $u=v$, excluindo, por exemplo, $u=d,v=0$. As letras distintas permitem inclusive coincidência.

Para quaisquer inteiros $a,b$, $au+bv=d(aj+bk)$, com $aj+bk$ inteiro. A testemunha de multiplicidade foi construída explicitamente.

#### 10. A diferença entre dois registros

Na ida, $a-b=5u+r-5v-r=5(u-v)$. Na volta, de $a-b=5k$ segue $a=5k+b$. Tome $u=k,v=0,r=b$. As duas igualdades são satisfeitas, inclusive se $b$ for zero ou negativo. A caracterização usa apenas um deslocamento comum, sem restrição de sinal.

#### 11. A moldura

Para a passagem pedida, cada uma das cinco primeiras linhas é A A A A A N e a sexta é N N N N N N. Acrescentam-se 11 pontos.

Para $n$ positivo, a nova linha tem $n+1$ pontos e a coluna ainda exige $n$. Outra contagem toma as duas faixas completas e desconta o canto contado duas vezes. Assim

$$
(n+1)^2-n^2=(n+1)+n=2(n+1)-1=2n+1.
$$

A justificativa abrange todo tamanho positivo porque a interseção das faixas é sempre um único canto. Para zero, passar de nenhum ponto para um dá 1. Não há fileiras de comprimento negativo. Para todo inteiro, distributividade dá $(n+1)^2=n^2+2n+1$, provando a identidade além do alcance da figura.

#### 12. Uma meta intermediária

O primeiro basta, pois duas cópias de $c+5$ e uma de $c+3$ somam $3c+13$. É alcançável, já que $a\ge b+2\ge c+5$.

O segundo decorre dos dados, como mostra a prova da meta abaixo, mas não basta para a meta. Com $c=0,a=5,b=0$, o candidato vale e a meta falha. Esse teste examina o candidato isolado. O terceiro daria até $3c+15$, mas não é garantido.

A prova em ordem direta é $b\ge c+3$, logo $a\ge c+5$ e $2a+b\ge2(c+5)+(c+3)=3c+13$. Tomar $c=0,b=3,a=5$ satisfaz as hipóteses com igualdade, exclui o terceiro candidato e impede aumentar 13.

#### 13. Do fim para o começo

Se houver solução, distribuir e somar 1 dá $3x=t+1$. As passagens são reversíveis por distributividade e subtração de 1. É necessário que $t+1$ seja múltiplo de 3. Se $t+1=3k$ com $k$ inteiro, $x=k$ dá $3(k-2)+5=3k-1=t$. Essa é a suficiência. Dois candidatos com $3x=3x'$ coincidem por cancelamento de 3.

Elevar ao quadrado preserva uma igualdade, mas pode apagar o sinal. Para $t=1,x=0$, o lado original é $-1$ e só a equação com quadrados vale.

#### 14. Quais casos bastam?

I omite os empates. II e III cobrem todas as duplas pela ordem dos inteiros. Em II há sobreposição quando $a=b$, o que não impede a prova.

Se $a\ge b$, $2M-(a+b)=a-b\ge0$. Se $b\ge a$, a diferença é $b-a\ge0$. Em ambos a igualdade equivale a $a=b$. Trocar os nomes conserva o domínio, $M$ e a soma, logo basta resolver um ramo de II e justificar a troca. Já $2a$ muda de papel com a troca. Para $a=1,b=2$, $2a<a+b$.

#### 15. Três valores

Cada parcela é um dobro ou um dobro mais 1. Somando as três escritas, obtemos $2k+j$, com $k$ inteiro e $j$ o número de parcelas ímpares. As possibilidades $j=0,2$ dão soma par. As possibilidades $j=1,3$ dão soma ímpar. Isso exclui os casos pares na ida e garante a recíproca nos dois casos ímpares.

Os ramos do leitor não cobrem, por exemplo, $(2,4,1)$. É preciso incluir o caso em que as duas primeiras são pares ou justificar uma permutação que leve uma parcela ímpar já garantida à primeira posição. A sobreposição dos dois ramos não é o defeito.

#### 16. Uma igualdade que escolhe o par

Como $b=a+4$, necessariamente $s=2a+4=2(a+2)$ é par. Se $s=2k$, tome $(a,b)=(k-2,k+2)$. A soma é $2k$ e a diferença é 4. Toda solução satisfaz $2a=s-4$, que fixa $a$ por cancelamento, e $b=a+4$ fica fixado também.

Ambos são positivos exatamente quando $k\ge3$. Assim, nessa versão, $s$ deve ser par e pelo menos 6, condições que a construção também mostra suficientes. Para $s=4$ a única solução inteira é $(0,4)$, excluída no segundo domínio.

#### 17. As três etiquetas

Fixado C, os dois valores restantes só podem ser postos em ordem crescente. Em I, $C=1$ dá $(2,3,1)$ e $C=3$ dá $(1,2,3)$, na ordem A, B, C. Em II resta apenas $(2,3,1)$, que satisfaz todas as condições. Em III esse único candidato viola $B<3$. Não há outro, pois toda solução de III também seria de II.

II e III admitem no máximo uma distribuição. Só II admite exatamente uma. A frase encontra uma exigência necessária para A e ignora que $B>A$ forçaria o valor proibido 3.

#### 18. Duas leituras de um total

Comece com 1 em cada casa. Faltam $s-n$ unidades, entre 0 e $3n$. Acrescente uma por vez à primeira casa até chegar a 4 ou acabar a reserva. Continue pelas casas seguintes. Se sobrasse uma unidade depois da última casa, a reserva inicial teria pelo menos $3n+1$ unidades, pois já teríamos distribuído $3n$. Isso contradiz $s-n\le3n$. Cada casa respeita os limites e a soma é $s$.

Para $n=1$, o total sempre fixa a casa. Para $n\ge2$, os extremos forçam todas iguais a 1 ou todas iguais a 4. Num total interno, a construção produz valores diferentes. Se a primeira não chegou a 4, ela excede 1 e a última é 1. Se chegou, a última é menor que 4. Trocá-las produz outra fita. Logo só os extremos dão unicidade nesse caso.

#### 19. Um limite para a distância

Ordene os valores como $a<b<c<e$. Os três intervalos consecutivos devem medir pelo menos $d$. Somados, dão $e-a\ge3d$, mas $e-a\le15$. Logo $d\le5$. A escolha $1,6,11,16$ serve, pois até os pares consecutivos já distam 5 e os demais distam mais.

Para atingir 5, precisamos de $e-a=15$, logo $a=1,e=16$. Os três intervalos, todos de pelo menos 5, só somam 15 se cada um medir 5. A escolha é única, desconsiderada a ordem.

### III — Escolher e transformar estratégias

#### 20. O que negar?

Em cada caso a suposição temporária é a respectiva negação.

(a) Existem inteiros $a,b$ com $a+b>12$, $a\le5$ e $b\le7$. A contrapositiva é “se $a\le5$ e $b\le7$, então $a+b\le12$”. Somar as duas desigualdades a demonstra para quaisquer inteiros. Isso prova o objetivo.

(b) Para todo inteiro positivo $m$, $m^2\le50$. A negação conserva a restrição de domínio.

(c) Ou nenhum inteiro satisfaz a equação ou dois inteiros distintos a satisfazem. Excluir dois prova apenas “no máximo um”. A substituição de 3 dá 10 e elimina a outra alternativa. Se $x,y$ servissem, $3x=3y$ daria $x=y$.

#### 21. A diferença de quadrados

A contrapositiva exige que paridades iguais deem diferença de quadrados par. Um quadrado tem a paridade da base, pois par vezes par é par e ímpar vezes ímpar é ímpar. Logo os quadrados têm paridades iguais. A diferença de dois pares é $2u-2v=2(u-v)$ e a de dois ímpares é $(2u+1)-(2v+1)=2(u-v)$. Isso prova a contrapositiva.

Com paridades opostas, os quadrados também têm paridades opostas. Subtrair um par de um ímpar dá $2(u-v)+1$. Na outra ordem, $2u-(2v+1)=2(u-v-1)+1$. Vale a volta, inclusive com diferenças negativas.

#### 22. Entre dois extremos

Suponha que exista tal inteiro e chame-o de $k$. Então $3k$ é inteiro e, por superar 8, é pelo menos 9. Isso contradiz $3k<9$. Descartamos a existência suposta. O nome $k$ não passa a designar um objeto disponível fora da suposição.

Testar dois números deixa lacunas. Para $k\le2$ temos $3k\le6$ e para $k\ge3$ temos $3k\ge9$. Os ramos cobrem os inteiros. A primeira prova usa somente a integridade do valor entre os extremos. Como $7k+4$ é inteiro, superar $m$ já exige alcançar $m+1$, para qualquer inteiro $m$.

#### 23. Uma afirmação sobre todos os dias

Seja $n$ o número de dias. Suponha que nenhum dia tenha no máximo três entregas. Então cada dia teve pelo menos quatro, logo o total foi pelo menos $4n$, incompatível com a hipótese. Existe tal dia.

Para dois dias, $(3,4)$ e $(4,3)$ têm total 7 e dias adequados diferentes. Assim, em geral, a informação não identifica o dia. Com um só dia ele é forçado. Dispondo do registro completo, percorra os dias em ordem e pare no primeiro com valor até 3. A prova garante que a busca termina. A existência vale em cada registro admissível, mas o índice pode depender do registro.

#### 24. Duas soluções na lousa

Em A, a positividade inteira garante $a-1,b-1\ge0$. Distribuir e somar $a+b$ aos dois lados dá a meta. A igualdade pede produto zero, isto é, $a=1$ ou $b=1$, pois dois fatores positivos dariam produto positivo.

Em B, a positividade garante a existência das duas faixas. A casa do encontro foi contada duas vezes, daí a subtração de 1. Somar 1 à comparação $a+b-1\le ab$ conclui. Toda casa está marcada se houver uma só linha ou coluna. Caso contrário a casa da segunda linha e segunda coluna ficou de fora.

A revela o critério de sinais. Se ambos são não positivos, os fatores são negativos e a desigualdade é estrita. Se um é zero e o outro é positivo $t$, resta $t\le1$, verdadeira apenas em $t=1$. B explica a igualdade visualmente, mas o quadro não tem primeira linha ou coluna quando uma dimensão é zero.

#### 25. O rascunho de uma busca

O par $(4,6)$ atende à hipótese e impede exigir simultaneamente os dois limites. Esses limites bastariam para ambas as metas, mas não decorrem da soma.

Na primeira meta, subtrair 2 e desfazer a multiplicação por 3 positivo são passos reversíveis. Em ordem direta, somar três cópias de $x+y\ge10$ dá $3x+3y\ge30$. Somar 2 conclui.

Na segunda, $4x+2y=2(x+y)+2x$. Fixando a soma em 10, o valor cai quando $x$ diminui. Em $(4,6)$ vale 28. A dupla refuta a estratégia nos dois casos e a meta somente no segundo.

#### 26. Um par entre cinco

Saber que o maior é pelo menos 4 não fornece por si só uma segunda parcela de tamanho adequado. Ordene os números como $a\le b\le c\le d\le e$. Se $d\ge4$, também $e\ge4$ e terminamos. Se $d\le3$, então $a+b+c\le9$, de modo que $d+e=20-(a+b+c)\ge11$. Os casos cobrem todas as possibilidades inteiras, inclusive empates. Cinco valores iguais a 4 impedem melhorar 8.

Outra via é supor que todo par some no máximo 7. Cada número aparece em quatro pares, logo a soma das somas é $4\cdot20=80$. Há $4+3+2+1=10$ pares, que dariam no máximo 70. O segundo argumento dispensa ordenar os termos.

#### 27. A passagem entre dois valores

A dificuldade é que a sequência pode voltar atrás. Considere a primeira posição com valor pelo menos 9. Ela existe porque o fim é 17, e não é a primeira posição da sequência. O valor anterior é no máximo 8. O salto permite chegar no máximo a 10. Assim a posição escolhida contém 9 ou 10.

A lista $2,4,6,8,10,12,14,16,17$ evita 9. A lista $2,3,5,7,9,11,13,15,17$ evita 10. É obrigatória a alternativa, sem que se possa fixar qual. Outra prova pode supor ambos ausentes e mostrar que a passagem de no máximo 8 a pelo menos 11 exigiria um salto proibido.

### IV — Refutar, diagnosticar e reconstruir

#### 28. Uma conta com duas letras

A afirmação está demonstrada. O passo 1 usa a definição, o 2 subtrai $b$ e o 3 subtrai novamente $b$ e distribui. Como $k-b$ é inteiro, o passo 4 é legítimo. A objeção confunde paridade com sinal. Para $a=1,b=5$, temos $k=3<5$ e $a-b=-4=2(-2)$.

#### 29. Os primeiros valores

Os cálculos estão corretos. A passagem de quatro casos à universal não é justificada pela proximidade entre eles. Para $n$ arbitrário, $n^2+n+2=n(n+1)+2$. O produto de consecutivos é par pelo resultado da teoria. Somar 2 preserva a paridade. O argumento já funciona para todos os inteiros, inclusive $-1$ e 0.

#### 30. Uma igualdade de produtos

O passo 1 é válido. No 2 falta garantir $a-2\ne0$. A dupla $(2,7)$ produz $0=0$ com $2\ne7$. Quando $a=2$, qualquer $b$ serve. Quando $a\ne2$, o cancelamento é legítimo e exige $a=b$. Reciprocamente, tanto $a=2$ quanto $a=b$ bastam por substituição. Assim a igualdade equivale a $a=2$ ou $a=b$. Acrescentar $a\ne2$ produz uma afirmação verdadeira mais restrita.

#### 31. As páginas do caderno

Cada transformação é correta se o resultado invocado já estiver estabelecido. Ao começar por A, a primeira dívida é o uso de B, cuja única prova devolve a mesma dívida a A. As páginas mostram que cada resultado implica o outro. Isso não estabelece nenhum dos dois independentemente.

Escreva $u=7j,v=7k$ com $j,k$ inteiros. Então $u+v=7(j+k)$ prova A sem B. Agora use a passagem da segunda página para obter B. Também se pode provar B diretamente por $7(j+k+1)$ e então deduzir A. Se a generalização da questão 9 estiver disponível, use $d=7$ e coeficientes iguais a 1. Isso fornece A independentemente de B. A existência dessa saída não valida o círculo original.

#### 32. A busca de um exemplo

As duas verificações são verdadeiras. O passo 3 não garante coincidência das testemunhas. Na primeira lista, $n=4$ satisfaz ambas, já que $4=4\cdot1$ e $4+1=5$. Isso repara a prova.

De 5 a 19 os únicos múltiplos de 4 são 8, 12 e 16. Os sucessores 9, 13 e 17 não são múltiplos de 5. Nesse domínio a afirmação é falsa, embora os dois exemplos do rascunho continuem disponíveis.

#### 33. Uma estimativa

A tentativa original só faz passos corretos. Multiplicar $n\ge1$ por $n$ positivo dá $n^2\ge n$. Esse limite ainda não é a meta. O acréscimo é falso já para $n=2$, pois $2<4$. Isso atinge o argumento sugerido.

Conserve a hipótese mais forte. Como $n\ge2$ e $n$ é positivo, multiplicar por $n$ dá $n^2\ge2n$. A igualdade ocorre em 2.

#### 34. Dois quadrados

O ramo positivo funciona. Ao trocar os sinais no ramo negativo, temos $0<-b<-a$, portanto $b^2<a^2$. O argumento perde a direção pretendida nesse ponto. Além disso, omite zeros e sinais opostos. Em $-3<-2$ obtemos $9>4$.

Uma versão suficiente é $0\le a<b$. Para $a=0$ o quadrado de $b$ é positivo, e para $a>0$ vale a conta original. Para a versão exata, expanda $(b-a)(b+a)=b^2-a^2$. Como $b-a>0$, o produto é positivo exatamente quando $a+b>0$. Isso prova as duas direções e explica a igualdade em $a=-b$.

#### 35. Duas divisões

As igualdades provam apenas a ida. Na volta, os dados fornecem $n=2u=3v$ para inteiros $u,v$. Ainda não há um mesmo $k$ que permita escrever $u=3k$ e $v=2k$. A leitura inversa pressupõe justamente essa ligação.

Como $3v$ é par e 3 é ímpar, $v$ é par, pois o produto de ímpares é ímpar. Logo $v=2k$ e $n=3(2k)=6k$. A conclusão é verdadeira e a volta agora está demonstrada.

#### 36. A senha

A primeira identificação está correta, mas precisa de justificativa. Se 4 aparecesse, a menor soma seria $4+1+2=7$. Restam exatamente 1, 2 e 3 e a ordem força 123.

Sem ordem temos 123, 132, 213, 231, 312 e 321. Cada algarismo inicial deixa duas ordens para os demais, cobrindo todas as escolhas. Falta de garantia significa que há outra possibilidade. O salto para impossibilidade é inválido. Toda solução antiga satisfazia cada exigência mantida, logo continua sendo solução. Essa razão independe da quantidade de algarismos.

#### 37. Três promessas sobre um mesmo quadro

(a) Falsa. Neste quadro e no seguinte, ✓ indica marca e · indica casa vazia.

| Linha | A | B |
|---|---|---|
| 1 | ✓ | · |
| 2 | · | ✓ |

Cada linha tem exatamente uma marca, mas vale $\forall y\,\exists x\,\neg R(x,y)$, a negação da existência de uma coluna completa.

(b) Verdadeira. A existência já foi dada. Se houvesse duas colunas completas distintas, tome uma linha, possível porque há pelo menos uma. Teria duas marcas, contrariando a hipótese. Assim há no máximo uma coluna completa e, portanto, exatamente uma.

(c) Falsa. O par de linhas 1 e 2 compartilha B, o par 1 e 3 compartilha A e o par 2 e 3 compartilha C.

| Linha | A | B | C |
|---|---|---|---|
| 1 | ✓ | ✓ | · |
| 2 | · | ✓ | ✓ |
| 3 | ✓ | · | ✓ |

Novamente $\forall y\,\exists x\,\neg R(x,y)$. A coluna que serve para um par pode depender do par.

Uma reformulação de (c) exige ainda que alguma linha possua uma única marca. Fixe essa linha e sua coluna marcada. Qualquer outra linha deve compartilhar uma marca com a linha fixada e só pode fazê-lo nessa coluna. A coluna é completa. Outra restrição é aceitável se for compatível com as hipóteses, não repetir a conclusão e vier acompanhada de uma prova geral.

### V — Investigar, demonstrar e caracterizar

#### 38. A oficina de peças

Uma união altera o registro em $(-2,+1)$. Para compensar as duas unidades perdidas, conte cada longa como duas curtas. O valor $c+2l$ permanece fixo nas duas operações. O início vale 11. O primeiro alvo vale 11 e exige três uniões. O segundo vale 9 e é impossível. O terceiro vale 11 e exige uma divisão.

Para passar de $(c,l)$ a $(C,L)$ é necessário que $c+2l=C+2L$. Suponha essa igualdade.

- Se $L\ge l$, faça $L-l$ uniões. Há curtas suficientes, pois $c=C+2(L-l)$. Sobram $C$.
- Se $L<l$, divida $l-L$ longas, disponíveis por $L\ge0$. Restam $L$ e obtemos $c+2(l-L)=C$ curtas.

Cada operação altera a quantidade de longas em uma unidade. A distância entre $l$ e $L$ é limite inferior e as duas construções o atingem, inclusive com custo zero para registros iguais.

Sem divisão, é preciso também $L\ge l$, e a primeira construção basta. Assim só o primeiro alvo continua possível, a custo três. O terceiro mostra por que conservar o valor total pode deixar de ser suficiente.

#### 39. Três medições sem nomes

Ordene os pesos como $a\le b\le c$. Como $a+b\le a+c\le b+c$, mesmo com empates podemos escrever $u=a+b$, $v=a+c$ e $w=b+c$. Somar os dois primeiros resultados conta $a$ duas vezes e os demais uma vez. Logo

$$
2a=u+v-w,\qquad b=u-a,\qquad c=v-a.
$$

No primeiro relatório, os pesos são $2,5,7$, que devolvem 7, 9 e 12. No segundo, $a=0$ é proibido. No terceiro, $2a=3$ não admite inteiro. Essas duas falhas sugerem o critério exato.

É necessário que $u+v-w$ seja par e positivo. Se for, tome o inteiro positivo $a$ cuja duplicação dá esse valor, e defina $b,c$ como acima. Temos $b-a=u-2a=w-v\ge0$ e $c-b=v-u\ge0$. Logo todos são positivos e ordenados. As duas primeiras somas valem $u,v$ e $b+c=u+v-2a=w$. Isso prova suficiência.

As equações forçam uma única lista ordenada. Há um único peso estritamente maior que os outros quando $v>u$. Ainda assim, qualquer objeto nomeado poderia receber esse peso. Se $u=v$, os dois maiores empatam, com empate triplo se também $v=w$.

#### 40. Quando termina a colocação?

Numere as casas a partir de 1. Para 12, ocupar $(2,3),(5,6),(8,9),(11,12)$ deixa livres apenas 1, 4, 7 e 10. Não cabe outra peça. Ocupar $(1,2),(3,4),\ldots,(11,12)$ usa seis peças. Os dois finais podem ser construídos em qualquer ordem, pois os pares não se sobrepõem.

**Menor quantidade.** Com $m$ peças, há no máximo $m+1$ espaços para casas livres, contando as extremidades e os intervalos entre peças consecutivas. Num final, cada espaço contém no máximo uma casa livre. Logo $3k\le2m+(m+1)=3m+1$. Se $m\le k-1$, teríamos $3k\le3k-2$, impossível. São necessárias pelo menos $k$ peças. Divida a faixa em trios consecutivos e cubra as duas últimas casas de cada trio. As casas livres ficam isoladas e atingimos $k$.

**Maior quantidade.** Cada peça custa duas casas. Se $3k$ é par, cabem no máximo $3k/2$ peças. Se é ímpar, no máximo $(3k-1)/2$. Emparelhar casas consecutivas desde a primeira atinge esses limites e deixa no máximo uma casa livre. Para $k=1$ os extremos coincidem. Em geral, é a distribuição das casas livres que pode impedir a continuação.

#### 41. A regra da vizinhança

Compare posição por posição. Se as duas posições concordavam, surgem duas discordâncias. Se ambas discordavam, desaparecem duas. Se apenas uma discordava, a contagem não muda. Por isso a quantidade inicial deve ser par.

**Construção.** Percorra as posições de 1 até $N-1$. Se a posição atual discordar do alvo, vire-a junto com a seguinte. Se concordar, prossiga. O que já foi corrigido fica intocado. No fim, uma última discordância isolada seria ímpar, impossível se começamos com número par. Isso prova suficiência. Para $N=1$, nenhuma jogada é possível e só o próprio estado tem número par de discordâncias.

**Por que a varredura é ótima?** Para cada corte entre $i$ e $i+1$, conte as discordâncias iniciais nas primeiras $i$ casas. Jogadas inteiramente à esquerda mudam esse número em quantidade par, e as da direita não o alteram. Só a jogada que cruza o corte muda sua paridade. Para chegar a zero, cada corte com contagem inicial ímpar precisa ser atravessado pelo menos uma vez. Uma jogada cruza um único corte.

Ao chegar a $i$, ainda não cruzamos esse corte. A paridade inicial desse trecho está preservada e as posições anteriores já concordam. Portanto a varredura cruza o corte exatamente quando a contagem inicial era ímpar. O mínimo é **o número de cortes com contagem inicial ímpar**. Para estados iguais é zero.

| Alvo | Posições inicialmente discordantes | Contagens nos cortes 1 a 5 | Jogadas, pelo índice da ficha esquerda |
|---|---|---|---|
| A | 1, 3, 4, 6 | 1, 1, 2, 3, 3 | 1, 2, 4, 5 |
| B | 1, 6 | 1, 1, 1, 1, 1 | 1, 2, 3, 4, 5 |
| C | 1, 2, 3 | 1, 2, 3, 3, 3 | impossível |

Os mínimos para A e B são 4 e 5, respectivamente. C não possui custo mínimo finito. No jogo irrestrito a condição de possibilidade era a mesma, mas os custos de A e B eram 2 e 1. A distância entre discordâncias passou a importar.

#### 42. Uma palavra pode virar outra?

Cada operação acrescenta ou retira uma letra de cada tipo. Assim a quantidade de A menos a quantidade de B permanece constante. AABBA vira ABA apagando a segunda e a terceira letras. ABBA vira a palavra vazia apagando AB e depois BA. Insira BA e em seguida AB no fim para obter BAAB. AA e BB têm diferenças 2 e $-2$, portanto a terceira transformação é impossível.

Para provar suficiência, apague vizinhas diferentes enquanto puder. A cada passo o comprimento diminui em dois e nunca fica negativo. Assim, o processo termina. Se ainda houvesse as duas letras, a primeira mudança de letra forneceria vizinhas diferentes. Resta uma palavra uniforme ou vazia. A diferença determina esse resto por completo. Para diferença positiva $d$, restam $d$ letras A. Para negativa, restam $-d$ letras B. Para zero, nada resta.

Duas palavras de mesma diferença podem ser reduzidas ao mesmo resto. Faça as reduções da primeira e depois desfaça em ordem inversa as da segunda, usando as inserções permitidas. Essa construção também trata palavras inicialmente vazias.

Sem inserções, igualdade da diferença segue necessária. De AABB para BA, ambas têm diferença zero, mas a única primeira retirada possível deixa AB. Outra retirada deixa a palavra vazia. Não há caminho para BA.

#### 43. O arquivo fechado

**Três consultas fixas.** Para seis gavetas, consulte de 1 a 3, de 2 a 4 e de 3 a 5. As respostas, com S para “sim” e N para “não”, são

| Gaveta | 1ª | 2ª | 3ª |
|---|---|---|---|
| 1 | S | N | N |
| 2 | S | S | N |
| 3 | S | S | S |
| 4 | N | S | S |
| 5 | N | N | S |
| 6 | N | N | N |

Todas as linhas são distintas. Contar as oito sequências imagináveis não explica por que parar em seis. A restrição decisiva é que cada consulta abrange um trecho contínuo.

**Limite geral.** Para cada posição possível escreva sua sequência de respostas. Entre duas gavetas vizinhas deve mudar ao menos uma resposta, ou não poderíamos distingui-las. Ao percorrer a fileira, uma consulta só muda ao entrar em seu trecho ou sair dele. Logo, com $k$ consultas, há no máximo $2k$ mudanças individuais para cobrir as $N-1$ separações.

Isso ainda parece permitir $N=2k+1$. Nesse caso precisaríamos de todas as mudanças possíveis. Cada consulta teria de mudar duas vezes dentro da fileira. Logo nenhuma incluiria a primeira ou a última gaveta. As duas pontas dariam somente respostas negativas e seriam indistinguíveis. Portanto $N\le2k$.

**Realização.** Em $2k$ gavetas, a consulta de número $j$, de 1 a $k$, cobre de $j$ até $j+k-1$. Para uma gaveta $i$ entre 1 e $k$, respondem “sim” exatamente as consultas de 1 até $i$. Para uma gaveta $k+t$, com $1\le t\le k$, respondem “sim” exatamente as consultas com número maior que $t$, nenhuma quando $t=k$. Na primeira metade os padrões diferem pelo número de respostas positivas e incluem a consulta 1. Na segunda também diferem pela quantidade e excluem a consulta 1. Não há colisão. A fórmula funciona até com uma consulta, distinguindo duas gavetas. Uma gaveta sozinha dispensa consultas.

**Escolhas posteriores.** Com três consultas adaptativas, cada resposta ainda tem apenas duas possibilidades. Depois da primeira há no máximo dois históricos, depois da segunda quatro e depois da terceira oito. Para oito gavetas, pergunte se o documento está nas quatro primeiras. Tome a metade indicada e pergunte por suas duas primeiras gavetas. No par restante, pergunte pela primeira. Todos os trechos são consecutivos e uma única gaveta resta. A possibilidade de escolher com base nas respostas anteriores eleva o máximo de seis para oito.

## Referências e proveniência

**Base do Plano.** *Linguagem e Lógica Matemática*, mestres de 1.1, e *Argumentação, Demonstração e Refutação*, Texto Mestre Teórico de 1.2, Partes I–IV, aprovado em 1 de janeiro de 2027. A questão 37 retoma as tabelas relacionais de 1.1 para examinar uma nova passagem entre escolhas locais e uma escolha comum. A questão 41 desenvolve a variante de vizinhança prevista na arquitetura de 1.2, com o custo para alvos arbitrários.

**Problemas com antecedentes específicos**

- **40.** Inspirada na [OBMEP 2023, segunda fase, nível 2, questão 6, itens b e c](https://drive.google.com/file/d/1ayPpXY-cNhFV66CMP1WXtbMz5OC9L0WU/view). O problema original trata de peças em L num tabuleiro. A versão em fileira substitui as peças, varia o comprimento e pede os dois extremos entre as colocações terminadas.
- **42.** Baseada em D. Fomin, S. Genkin e I. Itenberg, *Mathematical Circles: Russian Experience*, capítulo 12, §1, problema 1. Conserva a investigação de palavras pela diferença de contagens. O original permite retirar AO e inserir OA ou AAOO. A versão proposta permite inserir ou retirar qualquer par misto adjacente em um alfabeto de duas letras. Pede-se também provar suficiência e reexaminar a regra sem inserção.
- **43.** Extensão da questão 50 do Texto Mestre Prático de 1.1. O novo problema permite trechos consecutivos de comprimento livre, procura o maior tamanho distinguível e compara consultas fixas e adaptativas.

As demais questões têm elaboração própria para o Plano. Os mecanismos elementares de prova são de uso comum. Não há transcrição integral de questão externa.

**Leituras de apoio**

- Richard Hammack, *Book of Proof*, 3ª edição, §2.11 e capítulos 4–7 e 9. Inferências, casos, provas indiretas, existência, unicidade e refutação.
- Kenneth H. Rosen, *Discrete Mathematics and Its Applications*, 8ª edição, §§1.6–1.8. Formas inválidas, cobertura de casos, simetria e busca retrospectiva.
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4ª edição, §1.4. Escolha da hipótese inicial de uma prova.
- George Pólya, *How to Solve It*, verbete “Working Backwards”. Construção de metas intermediárias e verificação da direção dos passos.
- Imre Lakatos, *Pruebas y refutaciones*, capítulo I, discussão de contraexemplos locais e globais. Distinção entre objeção à prova e objeção à conjectura.
- Paul Zeitz, *The Art and Craft of Problem Solving*, 2ª edição, §§3.1 e 3.4. Simetria e busca de quantidades preservadas.
