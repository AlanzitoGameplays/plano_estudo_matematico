# 1.1 — Linguagem e Lógica Matemática

**Plano de Estudo Matemático V5.0 · Texto Prático Experimental**

Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático  
Candidato Experimental a Texto Prático Definitivo

## Exercícios

Trabalhe com domínios não vazios. Nas listas numéricas, os extremos indicados estão incluídos. Leia “ou” no sentido inclusivo, salvo indicação em contrário. Em uma sequência como VFV, os valores seguem a ordem das letras indicadas.

Ao propor uma construção, confira todas as exigências. Ao afirmar que algo é impossível, explique por que nenhuma escolha resolve o problema. Se mudar de ideia, registre qual caso ou argumento fez você rever a resposta.

### I — Ler, interpretar e formular

#### 1. Seis escritas, uma conta

Classifique cada escrita e dê seu valor numérico ou lógico quando couber. A letra $n$ percorre os inteiros, sem valor fixado.

(a) $6\cdot7-2$ (b) $6\cdot7-2=41$ (c) $6n-2$ (d) $6n-2=40$ (e) “Calcule $6n-2$.” (f) “Quanto vale $n$?”

Transforme (c) em uma afirmação verdadeira e outra falsa, ambas sobre $n=3$.

#### 2. O resultado que ninguém viu

Um contador foi parado e seu visor coberto. Um segundo contador ainda receberá um valor inteiro à escolha do leitor. Em que sentido “o registro é zero” já tem valor lógico no primeiro caso? Represente o segundo caso mantendo a escolha livre. Explique o que muda ao descobrir o primeiro registro e ao atribuir $-1$ ao segundo.

#### 3. O que uma linha registra

Para $x$ e $y$ em $\{0,1,2\}$, complete a tabela. Acrescente todas as duplas ausentes que tornam a última coluna verdadeira.

| $x$ | $y$ | $2x+y$ | $x<y$ | $2x+y=4$ |
|---|---|---|---|---|
| 0 | 2 | | | |
| 1 | 1 | | | |
| 2 | 0 | | | |

Alguém fez $2x+y=x+x+y=0+2+2$ na primeira linha. Localize o erro. Que informação da tabela se perderia se registrássemos apenas a soma $x+y$?

#### 4. Dois tipos de mudança

Em $D=\{-2,0,2\}$, interprete $R(a,b)$ como $a<b$. Avalie $R(-2,0)$ e $R(0,-2)$. Agora mantenha a dupla $(-2,0)$ e leia $R(a,b)$ como “$a+b$ é positivo”. O que mudou em cada teste? Dê uma dupla que satisfaça as duas leituras.

#### 5. Aberta até quando?

Em $D=\{1,3,5\}$, escreva três sentenças com $x$ livre, uma sempre verdadeira, uma sempre falsa e uma que varie. Exija que as duas primeiras passem a variar ao acrescentar **um mesmo** inteiro a $D$. Mostre os resultados antes e depois. Alguma sentença se fechou?

#### 6. A distância entre duas leituras

“Escolha dois inteiros de 1 a 4, com o primeiro menor ou igual ao segundo. Um deles é par.” Escreva duas versões inequívocas da última frase, uma que admita dois números pares e outra que os exclua. Liste as duplas que separam as leituras. Como fica a lista se for proibido repetir?

### II — Construir e transformar condições

#### 7. Uma tabela em duas linguagens

Para $n$ de 1 a 6, use $p$ para “$n$ é par” e $q$ para “$n>3$”. Construa uma tabela por número com $p,q,\neg q,p\land q,p\lor q$ e “exatamente uma”. Converta-a em tabela-verdade de quatro linhas, indicando quais números representam cada linha. O que muda ao retirar 5 e 6 do domínio?

#### 8. Ordem de construção

Considere $A=\neg((p\lor\neg q)\land r)$ e $B=\neg(p\lor\neg q)\land r$. Identifique o conectivo principal de cada uma e descreva em palavras como construir $A$ a partir das letras. Calcule ambas para $(p,q,r)=(F,V,V)$. Determine **todas** as valorações em que discordam, sem montar a tabela completa.

#### 9. Uma instrução ambígua

Uma máquina aceita um número “negativo ou par e menor que 6”. Dê os dois agrupamentos possíveis e tente separá-los nos inteiros. Depois substitua “menor que 6” por “maior que 6” e repita. A coincidência de resultados no primeiro teste autorizaria uma lei geral de reagrupamento?

#### 10. Da seleção à fórmula

Uma regra tem a coluna abaixo. Construa uma fórmula usando $\neg,\land,\lor$. Depois escreva outra sem usar $\lor$. Verifique ambas nas quatro linhas e descreva a regra em palavras.

| $p$ | $q$ | Aceita |
|---|---|---|
| V | V | V |
| V | F | F |
| F | V | V |
| F | F | V |

#### 11. Negar sem perder a fronteira

Nos inteiros, negue as condições abaixo sem deixar negações externas. Confira (a) em $-2,0,3$ e (b) em $0,1,4$.

(a) $(-2\le x<3)\land(x\ne0)$.

(b) $(x<1)\lor((x\ge4)\land(x\text{ é par}))$.

(c) $\neg(p\lor q)\land\neg r$. Dê também uma forma simplificada da própria condição (c).

#### 12. Três sinais

Uma lâmpada acende se, e somente se, pelo menos dois dos três sinais $p,q,r$ estão ativos. Construa a regra de duas maneiras, uma como disjunção de conjunções e outra como conjunção de disjunções, só com as letras sem negação. Faça uma tabela completa para comparar as duas e acrescente uma coluna para “exatamente dois”. Que alteração na primeira fórmula produz essa coluna?

#### 13. Reescritas econômicas

Reduza cada fórmula a uma escrita em que cada letra restante apareça uma só vez. Justifique as passagens e indique se alguma letra deixou de influir.

(a) $(q\land p)\lor(p\land r)\lor(p\land q)$.

(b) $(q\lor p)\land(p\lor\neg q)$.

(c) $(p\land(q\land p))\lor((r\land p)\land p)$.

Expanda o resultado de (a) novamente. Se um colega alega que basta conferir (b) com $p$ verdadeira, que parte da verificação ele omitiu?

#### 14. Uma correção que custa uma letra

Alguém escreveu $(p\lor q)\land(p\lor r)\equiv p\lor(q\land p)$. Encontre uma linha que desminta a igualdade. Corrija a direita trocando uma ocorrência de letra. Explique por que testar apenas linhas com $p$ verdadeira jamais revelaria o erro.

#### 15. O que a forma decide

Classifique como tautologia, contradição ou contingência. Dê uma razão geral ou duas linhas decisivas, conforme o caso.

(a) $(p\land q)\lor\neg p\lor\neg q$.

(b) $(p\lor q)\land\neg p\land\neg q$.

(c) $(p\land\neg q)\lor r$.

Em (c), substitua $r$ por uma fórmula só de $p,q$ para obter uma tautologia. Seria possível obter uma contradição alterando apenas $r$?

#### 16. Um painel com uma entrada desconhecida

Uma caixa calcula $(p\land X)\lor(\neg p\land q)$, onde $X$ pode ser qualquer fórmula de $p,q$. Queremos que a saída indique exatamente uma entrada verdadeira entre $p,q$. Determine o que se pode descobrir sobre a coluna de $X$. Produza duas soluções não equivalentes e decida se $X$ poderia depender só de $p$.

### III — Investigar relações e consequências

#### 17. A ficha que derruba a regra

Para uma ficha, $p$ significa “tem selo” e $q$ significa “foi conferida”. Traduza e descreva exatamente o que viola cada frase.

(a) A ficha foi conferida se tem selo.

(b) A ficha foi conferida somente se tem selo.

(c) É falso que, se tem selo, foi conferida.

Monte as colunas das três frases e de $p\to\neg q$. Qual delas expressa que a ficha tem selo e não foi conferida? Sabendo apenas que falta o selo, o que se sabe sobre (a) e sobre a conferência?

#### 18. Três veredictos

Sejam $p$ “$n$ é ímpar” e $q$ “$n+1$ é par”. Julgue $p\to q$ em $n=4$, depois em todos os inteiros. Por fim, decida se $p\models q$ quando se conservam apenas as letras independentes. Repita os três testes trocando $q$ por “$n+1$ é múltiplo de 6”. Indique em que etapa as respostas mudam.

#### 19. Quatro direções, duas falhas possíveis

Para inteiros $a,b$, considere “se $a$ e $b$ são ímpares, então a soma é par”. Escreva a recíproca, a inversa e a contrapositiva em palavras, sem deixar a expressão “não são ambos ímpares” sem explicação. Julgue as quatro regras. Agrupe as que têm a mesma condição de violação.

#### 20. Uma garantia com três caminhos

Julgue cada consequência para letras independentes. Quando falhar, dê uma valoração completa. Quando valer, explique por que nenhuma violação é possível.

(a) $((p\lor q)\land(p\to r))\models r$.

(b) $((p\lor q)\land(p\to r)\land(q\to r))\models r$.

(c) $((p\to r)\land(q\to r)\land r)\models(p\lor q)$.

(d) $(p\land\neg p)\models q$.

Qual das conclusões válidas continua garantida sem que haja sequer uma valoração que satisfaça a hipótese? Explique a diferença em relação a (b).

#### 21. Construir garantias

Nos inteiros de 1 a 10, o objetivo $T$ é “ser par e maior que 4”. Construa quatro condições, cada qual satisfeita por algum número. Uma deve ser suficiente e não necessária, outra necessária e não suficiente, outra necessária e suficiente e a última nem necessária nem suficiente. Não repita a redação de $T$. Dê evidências para cada classificação.

#### 22. Concordar em todas as fichas

Em $D=\{1,2,3,4\}$, sejam $P(n)$ “$n$ é par” e $Q(n)$ “$n$ é 2 ou 4”. Calcule $P(n)\leftrightarrow Q(n)$ para cada ficha e encontre um inteiro que mude o resultado ao ampliar $D$. Avalie a conclusão “portanto $p\equiv q$ para letras independentes”. Construa, em contraste, duas fórmulas sintaticamente diferentes cujo bicondicional seja tautológico.

#### 23. Definir um termo, verificar um critério

Chame de **equilibrada** uma dupla de inteiros cuja soma é par. Um colega propõe verificar apenas se a diferença entre o primeiro e o segundo é par. Outro exige que os dois sejam pares. Determine o papel de cada uma das três frases. Justifique quais testes podem substituir a definição, inclusive para números negativos.

#### 24. Uma conclusão sem vencedor identificado

Três caixas contêm quantidades inteiras não negativas de peças. No total há 25 peças. É garantido que alguma caixa tenha pelo menos 9? É garantido que alguma tenha pelo menos 10? Determine o maior limite que se pode prometer e diga se é possível indicar de antemão uma caixa que o alcance ou supere. Refaça o argumento com total $3k+1$, para $k$ inteiro não negativo.

#### 25. Quais registros são indispensáveis?

Três sensores registram valores lógicos $p,q,r$. Quatro informações são verdadeiras.

1. $p\lor q$
2. $p\to r$
3. $q\to r$
4. $\neg p$

Descubra todos os valores. Depois determine **todos** os grupos mínimos de informações que garantem $r$. Um grupo é mínimo quando a retirada de qualquer informação dele destrói a garantia. Quais valores ficam em aberto se apenas o registro 4 for perdido?

#### 26. Três registros incompatíveis

Sobre inteiros positivos $a,b,c$, uma folha registra

$$
A:\ a=b+3,\qquad B:\ b=2c,\qquad C:\ a=20.
$$

É possível que os três registros estejam corretos? Sabendo que exatamente um está errado, descubra se é possível identificá-lo. Se, além disso, $c=8$, a resposta muda? Justifique sem presumir que um registro específico é confiável.

### IV — Controlar generalidade, existência e dependência

#### 27. De uma lista a uma afirmação

Tome $D=\{-1,0,1\}$ e $P(x)$ como $x^2=x$. Expanda $\forall x\in D\,P(x)$ e $\exists x\in D\,P(x)$ sem quantificadores. Avalie as duas e determine quantos testemunhos há. Escreva com quantificadores, igualdade e conectivos que há exatamente um testemunho. Torne essa última frase verdadeira retirando apenas um elemento de $D$. Dê todas as opções.

#### 28. As três ocorrências de uma letra

Em $D=\{1,2,3\}$, leia

$$
F(x,y)=\bigl(\exists x\,((x<y)\land(x<3))\bigr)\lor(x=y).
$$

Nas comparações, marque cada ocorrência livre ou ligada e indique o alcance do quantificador. Renomeie a variável ligada. Avalie para $(x,y)=(1,1),(2,1),(3,2)$. Por que trocar o $x$ ligado por $y$ compromete a leitura? Mostre uma atribuição que detecte o erro.

#### 29. A fronteira do quantificador

No domínio dos inteiros, compare

$$
A=(\forall x\,(x\le y))\lor(y<x),\qquad
B=\forall x\,((x\le y)\lor(y<x)).
$$

Quais variáveis permanecem livres em cada escrita? Para $y=2$, determine quando cada uma é verdadeira. Feche $A$ de duas maneiras, uma verdadeira e outra falsa, apenas acrescentando quantificadores à frente.

#### 30. O alcance de quatro verificações

Nos inteiros, julgue e negue cada frase. Escreva as negações com quantificadores, sem uma negação antes deles. Para cada veredicto explique por que o alcance da evidência basta.

(a) Todo inteiro tem quadrado maior ou igual a zero.

(b) Algum inteiro tem quadrado menor que ele próprio.

(c) Todo inteiro ímpar tem quadrado maior que 1.

(d) Algum inteiro negativo tem quadrado igual a 16.

Para (b), um estudante testou de $-100$ a 100. Avalie o argumento mesmo que concorde com a conclusão.

#### 31. Um filtro vazio

Para inteiros de 1 a 9, $A(n)$ significa “múltiplo de 3” e $B(n)$ significa “maior que 5”. Traduza “todo múltiplo de 3 é maior que 5” e “há um múltiplo de 3 maior que 5”. Construa três domínios de dois elementos cada, escolhidos entre esses inteiros, nos quais os valores das duas frases sejam, respectivamente, VV, VF e FV. É possível obter FF? No caso VF, avalie também $\exists n\,(A(n)\to B(n))$ e explique o perigo dessa tradução.

#### 32. Quantos números podem ficar?

Escolha o maior domínio possível entre os inteiros de 1 a 12 de modo que todo par do domínio seja maior que 5 e que exista nele um ímpar menor que 4. Dê a negação simbólica da exigência conjunta, com as negações levadas até as propriedades elementares. Se alguém retirar todos os ímpares de sua solução, qual parte da negação passará a valer?

#### 33. Uma mesma testemunha?

Em um domínio não vazio, compare

$$
A=\exists x\,(P(x)\land Q(x)),\qquad
B=(\exists x\,P(x))\land(\exists x\,Q(x)).
$$

Qual direção é sempre válida? Crie o menor domínio que separe as frases, com propriedades numéricas. Depois substitua as duas conjunções por disjunções e decida se ainda há separação. Justifique para propriedades quaisquer.

#### 34. Linhas, colunas e uma lacuna

Uma marca indica que a ferramenta $y$ resolve a tarefa $x$. Um ponto indica falha.

| $x$ | A | B | C | D |
|---|---|---|---|---|
| 1 | ✓ | ✓ | · | · |
| 2 | · | ✓ | ✓ | · |
| 3 | ✓ | · | ✓ | · |

Escreva com quantificadores e avalie “cada tarefa tem ferramenta”, “alguma ferramenta serve para tudo”, “toda ferramenta serve para alguma tarefa” e “alguma tarefa aceita todas as ferramentas”. Negue as duas primeiras em símbolos e em palavras. Uma única marca nova pode tornar simultaneamente verdadeiras as três primeiras? Determine o mínimo de marcas a acrescentar e exiba uma solução.

#### 35. Desenhe a relação

Para $x$ em $\{1,2,3\}$ e $y$ em $\{1,2\}$, crie uma tabela de $R(x,y)$ com exatamente uma resposta por linha, nenhuma coluna completa e pelo menos uma marca por coluna. Dê uma regra aritmética que produza sua tabela. É possível manter as exigências com apenas uma linha? E com duas? A regra pode mudar.

#### 36. Permutar sem trocar os argumentos

Fixe $X=\{1,2\}$, $Y=\{3,4\}$ e interprete $R(a,b)$ como $a<b$ para quaisquer inteiros. Escreva $\forall x\in X\,\forall y\in Y\,R(x,y)$ com os quantificadores permutados. Compare com a troca de $R(x,y)$ por $R(y,x)$ mantendo os domínios. Repita com dois existenciais. Explique o que se conserva para uma relação qualquer e dê um caso em que a permutação de quantificadores diferentes altera a verdade.

#### 37. Uma resposta que pode mudar

Nos inteiros positivos, investigue

$$
A=\forall x\,\exists y\,((y>x)\land(y\text{ é par})),\qquad
B=\exists y\,\forall x\,((y>x)\land(y\text{ é par})).
$$

Escreva as negações sem negar blocos inteiros. Dê uma regra que resolva cada escolha ou derrote cada candidato, de acordo com o veredicto. Reavalie $A,B$ se apenas $x$ ficar restrito aos inteiros de 1 a 20 e, depois, se apenas $y$ sofrer essa restrição.

#### 38. Uma conclusão que não aponta o lugar

Uma sequência de seis sinais começa em V e termina em F. Os quatro sinais internos estão encobertos. É garantido que em algum lugar um V seja seguido imediatamente por F? Existe uma posição fixa em que a queda seja garantida? Traduza as duas perguntas com quantificadores sobre sequências admissíveis $s$ e posições $i$ de 1 a 5. Decida ainda se o número de quedas pode ser dois.

### V — Investigar, caracterizar e generalizar

#### 39. O relatório incompleto

Cada uma de três oficinas produz uma peça por dia. Há dois testes, $P$ e $Q$. O relatório informa que, em certo dia, todas as peças passaram em pelo menos um teste, alguma falhou em $P$ e alguma falhou em $Q$. Um supervisor diz que consegue concluir que exatamente uma passou nos dois.

Determine todos os valores possíveis para a quantidade que passou nos dois. Qual é o menor número de peças que precisam ter seus dois resultados revelados para que, **no pior caso**, você saiba a quantidade exata? Você pode decidir qual peça olhar a seguir com base no que já viu.

#### 40. Até onde vale o teste?

Uma etiqueta traz um inteiro positivo escrito em base dez. Para decidir se é múltiplo de 4, alguém olha só o último algarismo. Investigue se algum teste que receba apenas essa informação pode acertar sempre. Descubra então se os dois últimos algarismos bastam e formule um critério preciso. Trate também as etiquetas de um algarismo. O que muda se a pergunta for sobre múltiplos de 3?

#### 41. Um intervalo de silêncio

Em uma fileira de $N$ casas numeradas de 1 a $N$, com $N$ inteiro positivo, uma luz está em uma casa $x$. Escolhe-se uma casa $y$ da mesma fileira. O alarme fica em silêncio quando há **exatamente uma casa entre** $x$ e $y$. A luz pode estar em qualquer casa.

Investigue para quais tamanhos de fileira é sempre possível evitar o alarme depois de localizar a luz. Registre seus primeiros testes, formule uma conjectura e justifique uma classificação completa. Em quais tamanhos seria possível escolher a casa antes de localizar a luz?

#### 42. Consertar uma regra universal

Um programa aceita uma dupla de inteiros $(a,b)$ sempre que $a<b$ e promete que haverá um inteiro estritamente entre eles. Descubra exatamente quais duplas aceitas quebram a promessa. Substitua a condição de entrada por outra que aceite **todas e somente** as duplas para as quais existe um inteiro $t$ com $a<t<b$. Depois caracterize as duplas para as quais existe exatamente um tal inteiro. Expresse os dois resultados em símbolos.

#### 43. O que se pode apagar?

Um quadro finito com pelo menos uma linha e uma coluna tem algumas casas marcadas. Cada linha possui ao menos uma marca e nenhuma coluna está completa. Um jogador apaga marcas, uma por vez, mantendo essas duas condições. Ele para quando nenhum apagamento permitido resta.

Em que casos a posição final depende das escolhas? E a quantidade final de marcas? Caracterize todos os quadros nos quais o jogo já começa terminado, sob as condições iniciais. Investigue também para quais números positivos de linhas e colunas é possível montar um quadro inicial.

#### 44. Quando uma única resposta basta?

Uma lista finita e não vazia contém inteiros distintos. Para cada número $x$ da lista, é permitido escolher qualquer número $y$ da mesma lista, inclusive o próprio $x$. A resposta vence quando $x+y$ é ímpar **ou** $y>x$.

Um jogador afirma que, se consegue vencer sempre vendo $x$, então também consegue vencer sempre escrevendo um único $y$ antes da partida. Investigue a afirmação. Caracterize as listas em que cada modalidade permite vitória garantida. Descubra ainda em quais listas é possível preparar **duas** respostas, podendo usar a que convier depois de ver $x$. Justifique todas as impossibilidades e construções.

## Gabarito comentado

### I — Ler, interpretar e formular

#### 1. Seis escritas, uma conta

(a) Expressão de valor 40. (b) Proposição falsa, pois $40\ne41$. (c) Expressão cujo valor depende de $n$. (d) Sentença aberta, satisfeita por 7, por exemplo. (e) Ordem. (f) Pergunta. As duas últimas não recebem V ou F. Para $n=3$, temos $6\cdot3-2=16$ (V) e $6\cdot3-2<16$ (F). Qualquer comparação com os valores pedidos serve.

#### 2. O resultado que ninguém viu

O primeiro registro já está fixado. Descobri-lo altera nosso conhecimento. No segundo caso, $x=0$ conserva a posição livre. A atribuição $x=-1$ produz a instância falsa $-1=0$. Se o segundo valor já estivesse fixado em segredo, seria como o primeiro.

#### 3. O que uma linha registra

| $x$ | $y$ | $2x+y$ | $x<y$ | $2x+y=4$ |
|---|---|---|---|---|
| 0 | 2 | 2 | V | F |
| 1 | 1 | 3 | F | F |
| 2 | 0 | 4 | F | V |
| 1 | 2 | 4 | V | V |

Para $x=0,1,2$, a igualdade exige respectivamente $y=4,2,0$. O primeiro é inadmissível. Na primeira linha as duas ocorrências de $x$ valem 0. As três linhas iniciais têm soma 2, que não distingue a ordem nem determina $2x+y$.

#### 4. Dois tipos de mudança

V e F com a primeira interpretação. Mudaram os valores nas posições. Com a segunda interpretação, $-2+0=-2$ dá F para a mesma dupla inicial. Mudou o significado de $R$. Serve $(0,2)$, pois $0<2$ e $0+2>0$. São essas as duas verificações exigidas.

#### 5. Aberta até quando?

Use “$x$ é ímpar”, “$x$ é par” e $x>1$. Na ordem $1,3,5$, obtemos VVV, FFF e FVV. Acrescentando 2, as novas entradas são F, V e V. A posição de $x$ permanece livre em todas. Outras respostas precisam inverter os dois valores constantes no novo objeto e já apresentar variação na terceira coluna original.

#### 6. A distância entre duas leituras

“Pelo menos um é par” e “exatamente um é par”. A diferença ocorre quando ambos são pares. Com os pares 2 e 4 em ordem não decrescente, temos $(2,2),(2,4),(4,4)$. Sem repetição sobra $(2,4)$. A restrição de ordem elimina $(4,2)$.

### II — Construir e transformar condições

#### 7. Uma tabela em duas linguagens

| $n$ | $p$ | $q$ | $\neg q$ | $p\land q$ | $p\lor q$ | Exatamente uma |
|---|---|---|---|---|---|---|
| 1 | F | F | V | F | F | F |
| 2 | V | F | V | F | V | V |
| 3 | F | F | V | F | F | F |
| 4 | V | V | F | V | V | F |
| 5 | F | V | F | F | V | V |
| 6 | V | V | F | V | V | F |

| $p$ | $q$ | $\neg q$ | $p\land q$ | $p\lor q$ | Exatamente uma | Representantes |
|---|---|---|---|---|---|---|
| V | V | F | V | V | F | 4, 6 |
| V | F | V | F | V | V | 2 |
| F | V | F | F | V | V | 5 |
| F | F | V | F | F | F | 1, 3 |

A linha FV perde seu único representante. VV conserva 4. O comportamento dos conectivos permanece o mesmo.

#### 8. Ordem de construção

Em $A$ a negação é principal. Negue $q$, una o resultado a $p$ por “ou”, faça a conjunção com $r$ e negue tudo. Em $B$ a conjunção é principal. Na linha dada, $p\lor\neg q$ vale F, logo ambas dão V. Para $r$ verdadeira, ambas negam a mesma disjunção. Para $r$ falsa, $A$ dá V e $B$ dá F quaisquer que sejam $p,q$. São quatro discordâncias.

#### 9. Uma instrução ambígua

Escreva $p$ para negativo, $q$ para par e $r$ para a comparação. Em $p\lor(q\land r)$ um negativo basta. Em $(p\lor q)\land r$ exige-se a comparação em qualquer caso. Todo negativo já é menor que 6 e, para os demais, ambas exigem $q\land r$. Com “maior que 6”, $-1$ passa na primeira e falha na segunda. A valoração FF para $q,r$ com $p$ verdadeira refuta a suposta lei.

#### 10. Da seleção à fórmula

Só se rejeita $p$ verdadeira com $q$ falsa. Servem $\neg p\lor q$ e $\neg(p\land\neg q)$. Na ordem dada, $\neg p$ fornece FFVV e $q$ fornece VFVF, cuja disjunção é VFVV. A conjunção proibida fornece FVFF, que negada dá VFVV. Aceita-se qualquer construção com a coluna pedida e o vocabulário permitido.

#### 11. Negar sem perder a fronteira

(a) $(x<-2)\lor(x\ge3)\lor(x=0)$. Basta falhar uma exigência. A negação dá F, V, V.

(b) $(x\ge1)\land((x<4)\lor(x\text{ é ímpar}))$. É preciso excluir a primeira alternativa e impedir a conjunção. Resultados F, V, F.

(c) Pela lei de De Morgan, a negação é $\neg\neg(p\lor q)\lor\neg\neg r$, isto é, $(p\lor q)\lor r$. A própria condição equivale a $\neg((p\lor q)\lor r)$.

#### 12. Três sinais

Uma dupla ativa basta. Por outro lado, nenhuma dupla pode estar inteiramente desligada. Essas leituras dão

$$
A=(p\land q)\lor(p\land r)\lor(q\land r),\qquad
B=(p\lor q)\land(p\lor r)\land(q\lor r).
$$

| $p$ | $q$ | $r$ | $A$ | $B$ | Exatamente dois |
|---|---|---|---|---|---|
| V | V | V | V | V | F |
| V | V | F | V | V | V |
| V | F | V | V | V | V |
| V | F | F | F | F | F |
| F | V | V | V | V | V |
| F | V | F | F | F | F |
| F | F | V | F | F | F |
| F | F | F | F | F | F |

Use $A\land\neg(p\land q\land r)$. A coluna comum nas oito linhas e a forma de composição solicitada permitem avaliar outras soluções.

#### 13. Reescritas econômicas

(a) Comute $q,p$, reagrupe os termos repetidos e use idempotência. Resta $(p\land q)\lor(p\land r)\equiv p\land(q\lor r)$ por distributividade. A expansão devolve as duas conjunções distintas.

(b) $(p\lor q)\land(p\lor\neg q)\equiv p\lor(q\land\neg q)\equiv p$. A segunda distributividade põe $p$ em evidência e a contradição nada acrescenta. Só aqui $q$ perde influência.

(c) Por associatividade e comutatividade, reúna $p\land p$ em cada parcela. A idempotência dá $(p\land q)\lor(p\land r)$, que se reduz como em (a). Nos dois casos $p$ decide quando $q$ é V, e com $p$ V cada uma das outras decide quando sua companheira é F.

Na conferência de (b) com $p$ falsa, é preciso verificar que $q$ e $\neg q$ não podem valer juntos. As linhas com $p$ verdadeira ocultam essa exigência.

#### 14. Uma correção que custa uma letra

Com $p$ F e $q,r$ V, a esquerda vale V e a direita F. Troque o último $p$ por $r$. Para $p$ falsa ambos os lados corrigidos dão $q\land r$. Para $p$ verdadeira até a versão errada dá V, assim como a esquerda. Qualquer correção de uma ocorrência deve passar nesses dois casos gerais.

#### 15. O que a forma decide

(a) Tautologia, pois as duas últimas parcelas juntas negam a primeira. (b) Contradição, pois as duas últimas condições juntas negam a primeira. (c) Contingência, V em VFF e F em FFF. Use $r=\neg(p\land\neg q)$, ou qualquer fórmula verdadeira nas três linhas em que a primeira parcela falha. Em VF a primeira parcela já basta, por isso nenhuma substituição produz contradição.

#### 16. Um painel com uma entrada desconhecida

Com $p$ F, sai $q$ independentemente de $X$, como desejado. Com $p$ V, sai $X$, que deve valer $\neg q$. Na ordem VV, VF, FV, FF, a coluna é F, V, livre, livre. Servem $\neg q$ e $p\land\neg q$, distintas em FF. Toda coluna com as duas primeiras entradas fixadas serve. Só $p$ não distingue as duas primeiras linhas.

### III — Investigar relações e consequências

#### 17. A ficha que derruba a regra

(a) $p\to q$, violada por $p\land\neg q$. (b) $q\to p$, violada por $q\land\neg p$. (c) $\neg(p\to q)\equiv p\land\neg q$, que falha se falta selo ou houve conferência.

| $p$ | $q$ | (a) | (b) | (c) | $p\to\neg q$ |
|---|---|---|---|---|---|
| V | V | V | V | F | F |
| V | F | F | V | V | V |
| F | V | V | F | F | V |
| F | F | V | V | F | V |

A terceira frase afirma a violação da primeira. Sem selo, (a) é verdadeira nas duas últimas linhas e a conferência continua indeterminada.

#### 18. Três veredictos

Em 4, $p$ é F e ambas as condicionais são V. Para qualquer ímpar $n=2k+1$, $n+1=2(k+1)$ é par. A segunda regra falha já em 1, pois 2 não é múltiplo de 6. Só o veredicto sobre o domínio muda. Em ambos os testes formais a linha VF refuta $p\models q$. Para os significados iniciais ela é aritmeticamente impossível.

#### 19. Quatro direções, duas falhas possíveis

Ponha $P$ para ambos ímpares e $Q$ para soma par. A original vale, pois $(2u+1)+(2v+1)=2(u+v+1)$. A contrapositiva diz que, se a soma é ímpar, pelo menos um é par. Ambas falhariam exatamente com dois ímpares de soma ímpar.

A recíproca diz que soma par garante dois ímpares. A inversa diz que, havendo pelo menos um par, a soma é ímpar. Ambas falham precisamente com soma par e pelo menos um par, como em $(2,4)$, de soma 6.

#### 20. Uma garantia com três caminhos

(a) FVF na ordem $p,q,r$ satisfaz a hipótese e falha em $r$.

(b) Se $r$ fosse F, as duas condicionais só seriam V com $p,q$ falsas, o que viola a disjunção. A conclusão decorre.

(c) FFV torna as condicionais e $r$ verdadeiras, mas a disjunção falsa.

(d) Vale porque nenhuma linha satisfaz $p\land\neg p$. Assim não há linha de violação, mesmo com $q$ F. Em (b) há linhas que satisfazem os dados, por exemplo VVV. Em (d) os dados são incompatíveis.

#### 21. Construir garantias

$T$ seleciona 6, 8, 10. “Ser 8” basta e deixa de fora 6. “Ser par” é exigida e aceita indevidamente 2. “Ser o dobro de 3, 4 ou 5” seleciona exatamente os três. “Ser maior que 7” aceita 9 e perde 6. Para outras soluções, confira respectivamente uma seleção estritamente menor contida na de $T$, uma estritamente maior que a contém, a mesma seleção e uma com perdas e acréscimos.

#### 22. Concordar em todas as fichas

As duplas são FF, VV, FF, VV. O bicondicional dá V nas quatro. Em 6, VF dá F. A linha VF é admitida para letras independentes mesmo antes da ampliação. A equivalência lógica exige todas as linhas. Servem $p\to q$ e $\neg p\lor q$, pois ambas só falham em VF. Qualquer par de escritas diferentes com colunas idênticas em todas as valorações serve.

#### 23. Definir um termo, verificar um critério

A primeira frase fixa o termo. O primeiro teste é uma caracterização. Se $a+b=2k$, então $a-b=2(k-b)$. Se $a-b=2m$, então $a+b=2(m+b)$. Os fatores entre parênteses são inteiros mesmo com negativos. O segundo teste basta, já que $2u+2v=2(u+v)$, mas perde $(-3,1)$, de soma $-2$. Não é necessário.

#### 24. Uma conclusão sem vencedor identificado

Se todas tivessem no máximo 8, o total seria no máximo 24. Logo alguma tem pelo menos 9. A distribuição $(9,8,8)$ impede prometer 10. Permutar a caixa com 9 impede nomear uma caixa garantida. Em geral, três quantidades de no máximo $k$ somam no máximo $3k$. Alguma atinge $k+1$, e $(k+1,k,k)$ impede um limite maior e uma indicação fixa, inclusive para $k=0$.

#### 25. Quais registros são indispensáveis?

De 4 vem $p$ F, de 1 vem $q$ V e de 3 vem $r$ V. Os grupos mínimos são $\{1,2,3\}$ e $\{1,3,4\}$. Para ver a exaustão, tente manter $r$ F. Sem 1, FFF é possível. Sem 3, FVF é possível. Com 1 e 3, a falsidade de $r$ força $q$ F e $p$ V, isto é, VFF. Tanto 2 quanto 4 eliminam essa última linha e cada um basta. Sem 4, restam VVV, VFV e FVV. Só $r$ fica fixo.

#### 26. Três registros incompatíveis

$A$ e $B$ dão $a=2c+3$, ímpar, incompatível com 20. Na ordem $(a,b,c)$, $(20,16,8)$ erra só $A$, $(20,17,8)$ erra só $B$ e $(19,16,8)$ erra só $C$. Assim qualquer registro pode ser o único errado, mesmo depois de saber $c=8$. A incompatibilidade localiza uma falha no conjunto dos dados, sem identificar sua posição.

### IV — Controlar generalidade, existência e dependência

#### 27. De uma lista a uma afirmação

A conjunção $P(-1)\land P(0)\land P(1)$ é F e a disjunção $P(-1)\lor P(0)\lor P(1)$ é V. Os quadrados são 1, 0, 1, portanto 0 e 1 servem. Com ambas as variáveis no domínio considerado, use

$$
\exists x\,\bigl(P(x)\land\forall y\,(P(y)\to y=x)\bigr).
$$

A primeira parte garante existência, a segunda impede um testemunho diferente. Retire 0 ou 1. Retirar $-1$ preservaria os dois testemunhos.

#### 28. As três ocorrências de uma letra

Os dois $x$ dentro da conjunção são ligados. O último é livre. Ambos os $y$ são livres. A versão segura é $(\exists t\,((t<y)\land(t<3)))\lor(x=y)$. Com $y=1$ nenhum $t$ serve, então decide a igualdade, dando V e F nas duas primeiras duplas. Com $y=2$, $t=1$ dá V. A troca indevida transforma $x<y$ em $y<y$ sob $\exists y$, capturando o $y$ livre dessa comparação. A terceira dupla agora dá F.

#### 29. A fronteira do quantificador

Em $A$, $y$ está livre em ambas as comparações e o último $x$ está livre. Em $B$ só $y$ fica livre. Para qualquer $y$, o número $y+1$ derruba a universal interna de $A$. Resta $y<x$, ou $x>2$ no teste. Em $B$ toda dupla satisfaz uma das alternativas. Podemos usar $\forall y\,\exists x\,A$ (V, escolha $x=y+1$) e $\exists x\,\forall y\,A$ (F, tome $y=x$). Aqui os prefixos ligam apenas ocorrências ainda livres. Pode-se antes renomear o $x$ interno para $t$ para facilitar a leitura. Outros prefixos fechados servem se tiverem os valores pedidos.

#### 30. O alcance de quatro verificações

(a) V. Um produto de fatores iguais é positivo quando ambos são positivos ou ambos negativos, e zero se o fator é zero. Negação $\exists x\,(x^2<0)$.

(b) F. Para $x\le0$, $x^2\ge0\ge x$. Para $x\ge1$, há $x$ parcelas positivas iguais a $x$ em $x^2$, portanto $x^2\ge x$. Não há inteiro entre 0 e 1. Isso estabelece a negação $\forall x\,(x^2\ge x)$. O teste finito deixa infinitos casos em aberto.

(c) F, pois $1^2=1$. Negação $\exists x\,((x\text{ é ímpar})\land(x^2\le1))$. Uma só exceção basta.

(d) V pelo testemunho $-4$. Negação $\forall x\,((x\ge0)\lor(x^2\ne16))$. A existência não pede verificar todos os demais.

#### 31. Um filtro vazio

Use $\forall n\,(A(n)\to B(n))$ e $\exists n\,(A(n)\land B(n))$. VV em $\{1,6\}$, VF em $\{1,2\}$ por vacuidade, FV em $\{3,6\}$ e FF em $\{1,3\}$. Só 3 viola a universal e só 6 ou 9 testemunham a existência. Isso caracteriza todas as respostas admissíveis. No caso VF, qualquer elemento satisfaz a condicional por antecedente falso. A existência da condicional não exige sequer um múltiplo.

#### 32. Quantos números podem ficar?

Elimine 2 e 4, que são exatamente as violações da primeira regra. Restam $\{1,3,5,6,7,8,9,10,11,12\}$, com dois testemunhos da segunda. Nenhum domínio admissível pode incluir um dos dois excluídos, logo o maior é único. Com variáveis no domínio escolhido, a negação é

$$
(\exists n\,((n\text{ é par})\land(n\le5)))\lor
(\forall n\,((n\text{ é par})\lor(n\ge4))).
$$

Sem ímpares, a segunda alternativa torna-se verdadeira e a primeira continua falsa.

#### 33. Uma mesma testemunha?

Uma testemunha comum serve para as duas existências, logo $A$ garante $B$. Em $\{1,2\}$ tome par e ímpar. Cada propriedade ocorre, nunca juntas. Um objeto só obrigaria coincidência. Qualquer exemplo mínimo deve distribuir as propriedades entre objetos distintos sem sobreposição. Com “ou”, um objeto que satisfaça a disjunção testemunha pelo menos uma existência e uma testemunha de qualquer lado satisfaz a disjunção. As frases passam a ser equivalentes.

#### 34. Linhas, colunas e uma lacuna

Use $R(x,y)$ para sucesso, $x$ nas três tarefas e $y$ nas quatro ferramentas.

| Fórmula | Resultado | Evidência |
|---|---|---|
| $\forall x\,\exists y\,R(x,y)$ | V | Cada linha tem marca |
| $\exists y\,\forall x\,R(x,y)$ | F | Cada coluna tem falha |
| $\forall y\,\exists x\,R(x,y)$ | F | D está vazia |
| $\exists x\,\forall y\,R(x,y)$ | F | D falha em toda linha |

As negações são $\exists x\,\forall y\,\neg R(x,y)$, alguma tarefa fica sem ferramenta, e $\forall y\,\exists x\,\neg R(x,y)$, cada ferramenta falha em alguma tarefa. É preciso marcar D. Uma única marca ali não completa coluna alguma. Duas bastam, por exemplo $(1,D)$ e $(2,A)$. Em toda solução mínima preenche-se uma posição de D e completa-se A, B ou C. Há três escolhas de linha para D e três de coluna a completar, portanto nove reparos mínimos.

#### 35. Desenhe a relação

Uma regra é “$x+y$ é par”.

| $x$ | 1 | 2 |
|---|---|---|
| 1 | ✓ | · |
| 2 | · | ✓ |
| 3 | ✓ | · |

Uma linha só produz uma marca e faltaria uma coluna atendida. Com duas, bastam as duas primeiras linhas. Qualquer distribuição com uma marca por linha e ambas as colunas usadas já impede uma coluna completa. A regra proposta precisa reproduzir inclusive as ausências.

#### 36. Permutar sem trocar os argumentos

A permutação dá $\forall y\in Y\,\forall x\in X\,R(x,y)$, ainda V. Todas as quatro duplas satisfazem $x<y$ e nenhuma satisfaz $y<x$. Para $\exists x\in X\,\exists y\in Y\,R(x,y)$ e $\exists y\in Y\,\exists x\in X\,R(x,y)$, ambas V, basta $(1,3)$. A troca dos argumentos dá F também aqui. Percorrer as mesmas duplas em outra ordem preserva tanto “todas” como “alguma”. Para a mistura, use $x=y$ com ambos em $\{1,2\}$. Cada $x$ admite resposta, mas nenhuma resposta é igual a 1 e 2. Vale qualquer relação com todas as linhas atendidas e sem coluna completa para essa direção.

#### 37. Uma resposta que pode mudar

$\neg A$ equivale a $\exists x\,\forall y\,((y\le x)\lor(y\text{ é ímpar}))$. Já $\neg B$ equivale a $\forall y\,\exists x\,((y\le x)\lor(y\text{ é ímpar}))$. Com ambos positivos, $y=2x$ é par e supera $x$, logo $A$ vale. Contra qualquer resposta fixa use $x=y$, provando $\neg B$.

Limitando só $x$, a resposta uniforme 22 estabelece ambas. Limitando só $y$, $x=20$ deixa uma linha inteira sem saída e derruba ambas. A diferença entre os dois testes vem de qual escolha foi restringida.

#### 38. Uma conclusão que não aponta o lugar

Seja $Q(s,i)$ a ocorrência de V na posição $i$ e F na seguinte. Vale $\forall s\,\exists i\,Q(s,i)$. O primeiro F existe e tem um V imediatamente antes, pois a sequência começa por V. Falha $\exists i\,\forall s\,Q(s,i)$. VFFFFF só cai em 1 e VVVVVF só em 5. A sequência VFVVFF cai em 1 e 4, mostrando que a existência também não assegura unicidade.

### V — Investigar, caracterizar e generalizar

#### 39. O relatório incompleto

Quem falhou em $P$ passou em $Q$ e vice-versa. Essas falhas exigem peças distintas. Sobrou no máximo uma aprovação dupla. As listas VF, FV, VF e VF, FV, VV mostram que 0 e 1 são possíveis.

Três inspeções bastam e podem ser necessárias. Qualquer que seja a ordem, as duas primeiras respostas podem ser VF e FV. O relatório então admite tanto VF quanto VV para a última peça, com totais distintos. A possibilidade de escolher a ordem não elimina essa situação.

#### 40. Até onde vale o teste?

12 e 22 terminam em 2, mas só 12 é múltiplo de 4. Nenhuma regra que veja apenas o 2 consegue separá-los. Escreva $n=100a+b$, com $b$ o número de 0 a 99 formado pelos dois últimos algarismos, completando à esquerda com zero se necessário. Assim, $104$ dá $b=4$ e $7$ dá $b=7$.

Se $b=4k$, então $n=4(25a+k)$. Se $n=4m$, então $b=4(m-25a)$. Logo basta e é necessário que $b$ seja múltiplo de 4. Para 3 nem os dois últimos bastam. 102 e 202 terminam em 02, mas $102=3\cdot34$ e $202=3\cdot67+1$. O mesmo par exclui o teste de um algarismo.

#### 41. Um intervalo de silêncio

Uma resposta deve ser $x-2$ ou $x+2$. Para $N=1,2$ nenhuma dupla serve. Para 3, as pontas se atendem e o centro fica isolado. Para 4, as duplas 1 com 3 e 2 com 4 cobrem a fileira. Para 5, a nova casa 5 pode usar 3. A conjectura é $N\ge4$.

Para todo $N\ge4$, se $x$ é 1 ou 2, use $x+2\le4$. Se $x\ge3$, use $x-2\ge1$. Ambas as respostas estão na fileira e deixam uma casa entre as posições. Os três fracassos iniciais cobrem todos os tamanhos menores. Nenhum tamanho admite resposta fixa, pois a luz pode estar na própria casa anunciada.

#### 42. Consertar uma regra universal

O primeiro inteiro acima de $a$ é $a+1$. Entre as duplas aceitas falham exatamente aquelas com $b=a+1$. Para quaisquer inteiros $a,b$,

$$
(\exists t\,(a<t<b))\leftrightarrow(b\ge a+2).
$$

Se há $t$, temos $a+1\le t$ e $t+1\le b$. Se $b\ge a+2$, serve $a+1$. Para a unicidade,

$$
\bigl(\exists t\,((a<t<b)\land\forall u\,((a<u<b)\to u=t))\bigr)
\leftrightarrow(b=a+2).
$$

Com essa distância, $a+1$ é a única possibilidade. Para $b\ge a+3$ servem $a+1$ e $a+2$, e abaixo de $a+2$ já excluímos a existência. Isso inclui extremos iguais, invertidos ou negativos.

#### 43. O que se pode apagar?

Apagar marcas nunca completa uma coluna. Assim pode-se apagar em qualquer linha com duas ou mais marcas e nunca em uma linha com uma só. O jogo termina exatamente com uma marca por linha, logo a quantidade final é o número de linhas. A posição é única se já havia uma por linha. Se havia duas em alguma linha, podemos preservar qualquer uma delas e apagar as demais nessa linha, sem afetar as escolhas nas outras.

Por exemplo, com três linhas e duas colunas, marque ambas na primeira, só a esquerda na segunda e só a direita na terceira. Há dois finais. Com uma linha, toda marca completaria uma coluna. Com uma coluna, atender todas as linhas a completaria. Com pelo menos duas de cada, marque a primeira coluna só na primeira linha e a segunda em todas as demais. Deixe as outras vazias. Nenhuma coluna fica completa.

#### 44. Quando uma única resposta basta?

Para uma escolha fixa $y$, o adversário pode jogar $x=y$. A soma $2y$ é par e $y>x$ falha. Logo nenhuma lista admite vitória com uma resposta fixa.

Para vencer depois de ver $x$, listas como $\{2,5\}$ já refutam o jogador, pois basta usar o outro número. Em geral, se há um par e um ímpar, guarde um de cada e responda com a paridade oposta. A soma $2u+(2v+1)=2(u+v)+1$ é ímpar. Essas duas respostas previamente escolhidas também bastam.

Se todos têm a mesma paridade, duas escolhas somam $2(u+v)$ ou $2(u+v+1)$, sempre par. Como a lista é finita e não vazia, podemos comparar seus elementos e tomar o maior como $x$. Nenhum $y$ o supera. Falham até as respostas livres, portanto também falha qualquer par preparado. Assim as duas modalidades com escolha posterior funcionam exatamente nas listas com ambas as paridades. Uma lista unitária já está entre os casos impossíveis.

## Referências e proveniência

A referência curricular é o *Texto Teórico experimental do Tópico 1.1*, V5.0, Partes I a IV. A questão 40 retoma o argumento decimal da Parte III e investiga seus limites. As questões 31 e 32 reelaboram as propostas de variação e construção de domínios dos exercícios 34 e 29 do protótipo prático anterior.

A questão 26 foi inspirada no problema [Alguém Mentiu](https://clubes.obmep.org.br/blog/probleminha-alguem-mentiu/), dos Clubes de Matemática da OBMEP. A investigação sobre a possibilidade de localizar o erro foi acrescentada nesta versão. As demais questões têm redação e elaboração próprias. Nenhum enunciado externo foi reproduzido integralmente.

Para aprofundar a leitura sobre tabelas e quantificação, consulte Richard Hammack, *Book of Proof*, 3ª edição, versão 3.4, §2.5, Donna Kirk e colaboradores, *Contemporary Mathematics*, OpenStax, §2.3, e Oscar Levin, [*Discrete Mathematics: An Open Introduction*, §3.3](https://discrete.openmathbooks.org/dmoi2/sec_quantifiers.html), especialmente os exercícios 1 e 2.
