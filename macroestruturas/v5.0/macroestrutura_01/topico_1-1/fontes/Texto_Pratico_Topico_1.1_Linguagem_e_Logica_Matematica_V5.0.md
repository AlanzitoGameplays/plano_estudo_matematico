# 1.1 — Linguagem e Lógica Matemática

**Plano de Estudo Matemático V5.0 · Programa de Formação Matemática Fundamental**

Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático

**Texto Mestre Prático · Definitivo e congelado · Aprovado em 28 de dezembro de 2026**

## Exercícios

Trabalhe com domínios não vazios. Nas listas de inteiros, os extremos indicados estão incluídos. Leia “ou” no sentido inclusivo, salvo indicação em contrário. Em uma sequência como VFV, os valores seguem a ordem das letras indicadas.

Antes de consultar o gabarito, registre sua tentativa. Ao construir um exemplo, confira cada exigência. Quando afirmar que algo é impossível, explique por que nenhuma escolha serve. Se revisar uma resposta, anote o caso ou o argumento que mudou sua conclusão.

### I — Ler, interpretar e formular

#### 1. Seis escritas, uma conta

Classifique cada escrita e dê seu valor numérico ou lógico quando couber. A letra $n$ percorre os inteiros, sem valor fixado.

(a) $6\cdot7-2$ (b) $6\cdot7-2=41$ (c) $6n-2$ (d) $6n-2=40$ (e) “Calcule $6n-2$.” (f) “Quanto vale $n$?”

Transforme (c) em uma afirmação verdadeira e outra falsa, ambas sobre $n=3$.

Que diferença há entre o numeral $40$, a escrita (a) e o número que ambos representam? Construa uma expressão com $n$ que também designe esse número em $n=3$, mas deixe de fazê-lo em $n=4$.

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

Para $n$ inteiro de 1 a 6, use $p$ para “$n$ é par” e $q$ para “$n>3$”. Construa uma tabela por número com $p,q,\neg q,p\land q,p\lor q$ e “exatamente uma”. Converta-a em tabela-verdade de quatro linhas, indicando quais números representam cada linha. O que muda ao retirar 5 e 6 do domínio?

#### 8. Ordem de construção

Considere $A=\neg((p\lor\neg q)\land r)$ e $B=\neg(p\lor\neg q)\land r$. Identifique o conectivo principal de cada uma e descreva em palavras como construir $A$ a partir das letras. Calcule ambas para $(p,q,r)=(F,V,V)$. Determine **todas** as valorações em que discordam, sem montar a tabela completa.

#### 9. Da raiz às folhas

Os recuos indicam filhos imediatos, na ordem da esquerda para a direita. Uma letra encerra o ramo.

- $\lor$
    - $\neg$
        - $\land$
            - $p$
            - $q$
    - $\land$
        - $p$
        - $\neg$
            - $r$

Identifique a raiz e seus dois ramos. Reconstrua a fórmula $F$. Desenhe a árvore de $G=\neg((p\land q)\lor(p\land\neg r))$. Marque nas duas árvores o caminho de cada ocorrência de $p$ até a raiz.

Quantas linhas distintas teria uma tabela completa das duas fórmulas juntas? Explique como enumerá-las sem omissões. Descubra em que linhas $F$ e $G$ discordam.

#### 10. Uma instrução ambígua

Uma máquina aceita um número “negativo ou par e menor que 6”. Dê os dois agrupamentos possíveis e tente separá-los nos inteiros. Depois substitua “menor que 6” por “maior que 6” e repita. Que conclusão sobre o reagrupamento é autorizada pelos dois testes?

#### 11. Da seleção à fórmula

Uma regra tem a coluna abaixo. Construa uma fórmula usando $\neg,\land,\lor$. Depois escreva outra sem usar $\lor$. Verifique ambas nas quatro linhas e descreva a regra em palavras.

| $p$ | $q$ | Aceita |
|---|---|---|
| V | V | V |
| V | F | F |
| F | V | V |
| F | F | V |

#### 12. Negar sem perder a fronteira

Em (a) e (b), tome $x$ inteiro. Negue as condições abaixo sem deixar negações externas. Confira (a) em $-2,0,3$ e (b) em $0,1,4$.

(a) $(-2\le x<3)\land(x\ne0)$.

(b) $(x<1)\lor((x\ge4)\land(x\text{ é par}))$.

(c) $\neg(p\lor q)\land\neg r$. Dê também uma forma simplificada da própria condição (c).

#### 13. Três sinais

Uma lâmpada acende se, e somente se, pelo menos dois dos três sinais $p,q,r$ estão ativos. Construa a regra de duas maneiras, uma como disjunção de conjunções e outra como conjunção de disjunções, só com as letras sem negação. Faça uma tabela completa para comparar as duas e acrescente uma coluna para “exatamente dois”. Que alteração na primeira fórmula produz essa coluna?

#### 14. Reescritas econômicas

Reduza cada fórmula a uma escrita em que cada letra restante apareça uma só vez. Justifique as passagens e indique se alguma letra deixou de influir.

(a) $(q\land p)\lor(p\land r)\lor(p\land q)$.

(b) $(q\lor p)\land(p\lor\neg q)$.

(c) $(p\land(q\land p))\lor((r\land p)\land p)$.

Expanda o resultado de (a) novamente. Se um colega alega que basta conferir (b) com $p$ verdadeira, que parte da verificação ele omitiu?

#### 15. Troca dentro de uma fórmula

Considere $H=\neg((p\land q)\lor(\neg p\land q))\land r$. Substitua somente a disjunção interna por uma letra já presente, preservando o valor de $H$ em toda linha. Justifique a substituição e a preservação do resultado externo.

Uma colega testou $p$ e $q$ com o mesmo valor e concluiu que também poderia usar a outra letra da disjunção. Determine quando o restante da fórmula esconde o erro e quando o denuncia.

#### 16. Uma correção que custa uma letra

Alguém escreveu $(p\lor q)\land(p\lor r)\equiv p\lor(q\land p)$. Encontre uma linha que desminta a igualdade. Corrija a direita trocando uma ocorrência de letra. Explique por que testar apenas linhas com $p$ verdadeira jamais revelaria o erro.

#### 17. O que a forma decide

Classifique como tautologia, contradição ou contingência. Dê uma razão geral ou duas linhas decisivas, conforme o caso.

(a) $(p\land q)\lor\neg p\lor\neg q$.

(b) $(p\lor q)\land\neg p\land\neg q$.

(c) $(p\land\neg q)\lor r$.

Em (c), substitua $r$ por uma fórmula só de $p,q$ para obter uma tautologia. Seria possível obter uma contradição alterando apenas $r$?

#### 18. Um painel com uma entrada desconhecida

Uma caixa calcula $(p\land X)\lor(\neg p\land q)$, onde $X$ pode ser qualquer fórmula de $p,q$. Queremos que a saída indique exatamente uma entrada verdadeira entre $p,q$. Determine o que se pode descobrir sobre a coluna de $X$. Produza duas soluções não equivalentes e decida se $X$ poderia depender só de $p$.

### III — Investigar relações e consequências

#### 19. A ficha que derruba a regra

Para uma ficha, $p$ significa “tem selo” e $q$ significa “foi conferida”. Traduza e descreva exatamente o que viola cada frase.

(a) A ficha foi conferida se tem selo.

(b) A ficha foi conferida somente se tem selo.

(c) É falso que, se tem selo, foi conferida.

Monte as colunas das três frases e de $p\to\neg q$. Qual delas expressa que a ficha tem selo e não foi conferida? Sabendo apenas que falta o selo, o que se sabe sobre (a) e sobre a conferência?

#### 20. Três veredictos

Sejam $p$ “$n$ é ímpar” e $q$ “$n+1$ é par”. Julgue $p\to q$ em $n=4$, depois em todos os inteiros. Por fim, decida se $p\models q$ quando se conservam apenas as letras independentes. Repita os três testes trocando $q$ por “$n+1$ é múltiplo de 6”. Indique em que etapa as respostas mudam.

#### 21. Quatro direções

Para inteiros $a,b$, considere “se $a$ e $b$ são ímpares, então a soma é par”. Escreva a recíproca, a inversa e a contrapositiva em palavras, sem deixar a expressão “não são ambos ímpares” sem explicação. Julgue as quatro regras. Agrupe as que têm a mesma condição de violação.

#### 22. Quando há consequência?

Julgue cada consequência para letras independentes. Quando falhar, dê uma valoração completa. Quando valer, explique por que nenhuma violação é possível.

(a) $((p\lor q)\land(p\to r))\models r$.

(b) $((p\lor q)\land(p\to r)\land(q\to r))\models r$.

(c) $((p\to r)\land(q\to r)\land r)\models(p\lor q)$.

(d) $(p\land\neg p)\models q$.

Qual das conclusões válidas continua garantida sem que haja sequer uma valoração que satisfaça a hipótese? Explique a diferença em relação a (b).

Escreva a condicional correspondente a (b). Explique por que, para quaisquer fórmulas $A,B$, testar $A\models B$ equivale a decidir se $A\to B$ é tautologia. Em (d), alguém conclui que $q$ é uma tautologia. Examine essa conclusão.

#### 23. Construir garantias

Entre os inteiros de 1 a 10, o objetivo $T$ é “ser par e maior que 4”. Construa quatro condições, cada qual satisfeita por algum número. Uma deve ser suficiente e não necessária, outra necessária e não suficiente, outra necessária e suficiente e a última nem necessária nem suficiente. Não repita a redação de $T$. Dê evidências para cada classificação.

#### 24. Concordar em todas as fichas

Em $D=\{1,2,3,4\}$, sejam $P(n)$ “$n$ é par” e $Q(n)$ “$n$ é 2 ou 4”. Calcule $P(n)\leftrightarrow Q(n)$ para cada ficha e encontre um inteiro que mude o resultado ao ampliar $D$. Avalie a conclusão “portanto $p\equiv q$ para letras independentes”. Construa, em contraste, duas fórmulas sintaticamente diferentes cujo bicondicional seja tautológico.

#### 25. Definir um termo, verificar um critério

Chame de **equilibrada** uma dupla de inteiros cuja soma é par. Um colega propõe verificar apenas se a diferença entre o primeiro e o segundo é par. Outro exige que os dois sejam pares. Determine o papel de cada uma das três frases. Justifique quais testes podem substituir a definição, inclusive para números negativos.

#### 26. Uma conclusão sem vencedor identificado

Três caixas contêm quantidades inteiras não negativas de peças. No total há 25 peças. É garantido que alguma caixa tenha pelo menos 9? É garantido que alguma tenha pelo menos 10? Determine o maior limite que se pode prometer e diga se é possível indicar de antemão uma caixa que o alcance ou supere. Refaça o argumento com total $3k+1$, para $k$ inteiro não negativo.

#### 27. Quais registros são indispensáveis?

Três sensores registram valores lógicos $p,q,r$. Quatro informações são verdadeiras.

1. $p\lor q$
2. $p\to r$
3. $q\to r$
4. $\neg p$

Descubra todos os valores. Depois determine **todos** os grupos de informações que garantem $r$ e perdem essa garantia quando se retira qualquer informação do grupo. Quais valores ficam em aberto se apenas o registro 4 for perdido?

#### 28. O custo de uma garantia

Uma peça tem três sinais $p,q,r$, cada qual ligado ou desligado. Cada laudo abaixo custa uma unidade e afirma que sua fórmula é verdadeira. Os sinais podem assumir qualquer combinação compatível com os laudos adquiridos.

| Laudo | Informação |
|---|---|
| A | $p$ |
| B | $p\to r$ |
| C | $q$ |
| D | $q\to p$ |

Queremos garantir que $r$ está ligado. Encontre todos os grupos suficientes que deixam de ser suficientes ao perder qualquer um de seus laudos. Quais têm o menor custo possível? Qual laudo é indispensável em qualquer compra suficiente? Explique como um laudo pode ser indispensável em uma compra e dispensável em outra.

#### 29. Os registros da folha

Sobre inteiros positivos $a,b,c$, uma folha registra

$$
A:\ a=b+3,\qquad B:\ b=2c,\qquad C:\ a=20.
$$

É possível que os três registros estejam corretos? Supondo que exatamente um esteja errado, descubra se é possível identificá-lo. Se, além disso, $c=8$, a resposta muda? Justifique sem presumir que um registro específico é confiável.

### IV — Controlar generalidade, existência e dependência

#### 30. Quantas testemunhas?

Em $D=\{-2,-1,0,1,2\}$, considere $P_a(x)$ dada por $x^2=a$, com $a$ fixado em cada teste. Para $a=-1,0,1,4$, liste as testemunhas e complete uma tabela com as cinco afirmações seguintes.

| Símbolo | Afirmação sobre $P_a$ |
|---|---|
| E | Existe pelo menos uma testemunha. |
| M | Existe no máximo uma. |
| U | Existe exatamente uma. |
| $D_2$ | Existem pelo menos duas distintas. |
| N | É falso que exista exatamente uma. |

Escreva as cinco afirmações com quantificadores. Em U, dê também uma versão sem $\exists!$. Em N, deixe a negação apenas diante do predicado. Explique por que M não basta para U e por que $D_2$ não esgota N.

Para $a=1$, retire um único elemento do domínio de modo que U passe a valer. Dê todas as opções.

Restrinja agora o domínio a $\{-1,0,1\}$. Para $a=1$, expanda $\exists x\,P_1(x)$ e $\forall x\,P_1(x)$ sem quantificadores e julgue ambas.

#### 31. Os três envelopes

Três envelopes A, B e C contêm, cada um, uma quantidade positiva e inteira de fichas. São sete fichas ao todo. A e B contêm quantidades iguais. Considere a propriedade “conter um número ímpar de fichas”.

Um leitor diz que há exatamente um envelope com essa propriedade. Verifique. Se for acrescentado que A contém um número par, o que se pode garantir sobre a existência, a unicidade e a identidade do envelope ímpar?

Por fim, mantenha o total de sete e esqueça os outros dados. Sabe-se apenas que **dois** envelopes têm a mesma quantidade par. Ainda é possível identificar o envelope ímpar? E sua quantidade?

#### 32. As três ocorrências de uma letra

Em $D=\{1,2,3\}$, leia

$$
F(x,y)=\bigl(\exists x\,((x<y)\land(x<3))\bigr)\lor(x=y).
$$

Nas comparações, marque cada ocorrência livre ou ligada e indique o alcance do quantificador. Renomeie a variável ligada. Avalie para $(x,y)=(1,1),(2,1),(3,2)$. Por que trocar o $x$ ligado por $y$ compromete a leitura? Mostre uma atribuição que detecte o erro.

#### 33. A fronteira do quantificador

No domínio dos inteiros, compare

$$
A=(\forall x\,(x\le y))\lor(y<x),\qquad
B=\forall x\,((x\le y)\lor(y<x)).
$$

Quais variáveis permanecem livres em cada escrita? Para $y=2$, determine quando cada uma é verdadeira. Feche $A$ de duas maneiras, uma verdadeira e outra falsa, apenas acrescentando quantificadores à frente.

#### 34. O alcance de quatro verificações

Nos inteiros, julgue e negue cada frase. Escreva as negações com quantificadores, sem uma negação antes deles. Para cada veredicto explique por que o alcance da evidência basta.

(a) Todo inteiro tem quadrado maior ou igual a zero.

(b) Algum inteiro tem quadrado menor que ele próprio.

(c) Todo inteiro ímpar tem quadrado maior que 1.

(d) Algum inteiro negativo tem quadrado igual a 16.

Para (b), um estudante testou todos os inteiros de $-100$ a 100 e concluiu que não existe tal inteiro. Avalie o argumento mesmo que concorde com a conclusão.

#### 35. Um filtro vazio

Para inteiros de 1 a 9, $A(n)$ significa “múltiplo de 3” e $B(n)$ significa “maior que 5”. Traduza “todo múltiplo de 3 é maior que 5” e “há um múltiplo de 3 maior que 5”. Construa três domínios de dois elementos cada, escolhidos entre esses inteiros, nos quais os valores das duas frases sejam, respectivamente, VV, VF e FV. É possível obter FF? No caso VF, avalie também $\exists n\,(A(n)\to B(n))$ e explique o perigo dessa tradução.

#### 36. Quantos números podem ficar?

Escolha o maior domínio possível entre os inteiros de 1 a 12 de modo que todo par do domínio seja maior que 5 e que exista nele um ímpar menor que 4. Dê a negação simbólica da exigência conjunta, com as negações levadas até as propriedades elementares. Se alguém retirar todos os ímpares de sua solução, como ficam as duas partes da negação?

#### 37. Uma mesma testemunha?

Em um domínio não vazio, compare

$$
A=\exists x\,(P(x)\land Q(x)),\qquad
B=(\exists x\,P(x))\land(\exists x\,Q(x)).
$$

Qual direção é sempre válida? Crie o menor domínio que separe as frases, com propriedades numéricas. Depois substitua as duas conjunções por disjunções e decida se ainda há separação. Justifique para propriedades quaisquer.

Uma segunda proposta é trocar $\exists$ por $\forall$ nas duas escritas originais, mantendo as conjunções. Julgue a equivalência para toda interpretação admissível. O que é preciso verificar a mais quando as propriedades também dependem de uma variável livre $z$?

#### 38. Linhas, colunas e uma lacuna

As linhas são tarefas $x$ de 1 a 3 e as colunas são ferramentas $y$ de A a D. Uma marca indica que a ferramenta $y$ resolve a tarefa $x$. Um ponto indica falha.

| $x$ | A | B | C | D |
|---|---|---|---|---|
| 1 | ✓ | ✓ | · | · |
| 2 | · | ✓ | ✓ | · |
| 3 | ✓ | · | ✓ | · |

Escreva com quantificadores e avalie “cada tarefa tem ferramenta”, “alguma ferramenta serve para tudo”, “toda ferramenta serve para alguma tarefa” e “alguma tarefa aceita todas as ferramentas”. Negue as duas primeiras em símbolos e em palavras. Uma única marca nova pode tornar simultaneamente verdadeiras as três primeiras? Determine o mínimo de marcas a acrescentar e exiba uma solução.

#### 39. Desenhe a relação

Para $x$ em $\{1,2,3\}$ e $y$ em $\{1,2\}$, usando linhas para $x$, colunas para $y$, ✓ para verdade e · para falsidade, crie uma tabela de $R(x,y)$ com exatamente uma resposta por linha, nenhuma coluna completa e pelo menos uma marca por coluna. Dê uma regra aritmética que produza sua tabela. É possível manter as exigências com $x$ limitado a $\{1\}$? E a $\{1,2\}$? A regra pode mudar.

#### 40. As chaves do laboratório

A relação $R(x,y)$ diz que a chave $y$ abre a porta $x$. As linhas são as portas 1, 2 e 3. As colunas são as chaves A, B e C. Uma marca ✓ significa que a chave abre a porta e um ponto · indica que não abre.

| $x$ | A | B | C |
|---|---|---|---|
| 1 | ✓ | ✓ | · |
| 2 | ✓ | · | ✓ |
| 3 | ✓ | ✓ | · |

Traduza e avalie as quatro afirmações no quadro.

$$
\begin{aligned}
I&:\quad \forall x\,\exists y\,R(x,y)\\
II&:\quad \forall x\,\exists!y\,R(x,y)\\
III&:\quad \exists y\,\forall x\,R(x,y)\\
IV&:\quad \exists!y\,\forall x\,R(x,y).
\end{aligned}
$$

Partindo sempre do quadro original, construa uma tabela para cada sequência de valores na ordem I, II, III, IV. Uma alteração inverte exatamente uma casa. Use o menor número de alterações possível e justifique o custo em cada caso.

(a) V, F, V, F. (b) V, V, F, F. (c) F, F, F, F.

Seria possível obter V, V, V, F? Justifique para qualquer número positivo de portas e chaves.

#### 41. A ordem no registro

Os valores de $x$ são 1, 2 e 3. Os de $y$ são 2 e 4. Para quaisquer inteiros $a,b$, leia $R(a,b)$ como $b=2a$.

Avalie $\exists x\,\exists y\,R(x,y)$ e $\forall x\,\forall y\,R(x,y)$. Em cada uma, permute os quantificadores conservando os domínios de cada letra e avalie novamente. Depois volte às fórmulas iniciais e troque apenas os argumentos de $R$. O que muda?

Uma pessoa afirma que, se as respostas de duas avaliações coincidirem, as escritas testadas serão equivalentes para toda relação. Avalie essa justificativa. Por fim, retire um único valor do domínio de $x$ para que $\forall x\,\exists y\,R(x,y)$ seja verdadeira e $\exists y\,\forall x\,R(x,y)$ seja falsa. Justifique se há mais de uma solução.

#### 42. Uma resposta que pode mudar

Nos inteiros positivos, investigue

$$
A=\forall x\,\exists y\,((y>x)\land(y\text{ é par})),\qquad
B=\exists y\,\forall x\,((y>x)\land(y\text{ é par})).
$$

Escreva as negações sem negar blocos inteiros. Dê uma regra que resolva cada escolha ou derrote cada candidato, de acordo com o veredicto. Reavalie $A,B$ se apenas $x$ ficar restrito aos inteiros de 1 a 20 e, depois, se apenas $y$ sofrer essa restrição.

Um leitor raciocina que, se cada $x$ admite uma resposta e há mais de um $x$, nenhuma resposta fixa pode servir, como no jogo dos complementos da teoria. Localize a falha comparando as respostas possíveis para $x=1$ e $x=2$ nos dois problemas. No jogo, use os números de 1 a 9 e alvo 10, com repetição permitida.

#### 43. Uma conclusão que não aponta o lugar

Uma sequência de seis sinais começa em V e termina em F. Os quatro sinais internos estão encobertos. É garantido que em algum lugar um V seja seguido imediatamente por F? Existe uma posição fixa em que a queda seja garantida? Traduza as duas perguntas com quantificadores sobre sequências admissíveis $s$ e posições $i$ de 1 a 5. Decida ainda se o número de quedas pode ser dois.

### V — Investigar, caracterizar e generalizar

#### 44. O relatório incompleto

Cada uma de três oficinas produz uma peça por dia. Há dois testes, $P$ e $Q$. O relatório informa que, em certo dia, todas as peças passaram em pelo menos um teste, alguma falhou em $P$ e alguma falhou em $Q$. Um supervisor diz que consegue concluir que exatamente uma passou nos dois.

Determine todos os valores possíveis para a quantidade que passou nos dois. Qual é o menor número de peças que precisam ter seus dois resultados revelados para que, **no pior caso**, você saiba a quantidade exata? Você pode decidir qual peça olhar a seguir com base no que já viu.

#### 45. Até onde vale o teste?

Uma etiqueta traz um inteiro positivo escrito em base dez. Para decidir se é múltiplo de 4, alguém olha só o último algarismo. Investigue se algum teste que receba apenas essa informação pode acertar sempre. Descubra então se os dois últimos algarismos bastam e formule um critério preciso. Trate também as etiquetas de um algarismo. O que muda se a pergunta for sobre múltiplos de 3?

#### 46. Um intervalo de silêncio

Em uma fileira de $N$ casas numeradas de 1 a $N$, com $N$ inteiro positivo, uma luz está em uma casa $x$. Escolhe-se uma casa $y$ da mesma fileira. O alarme fica em silêncio quando há **exatamente uma casa entre** $x$ e $y$. A luz pode estar em qualquer casa.

Investigue para quais tamanhos de fileira é sempre possível evitar o alarme depois de localizar a luz. Registre seus primeiros testes, formule uma conjectura e justifique uma classificação completa. Em quais tamanhos seria possível escolher a casa antes de localizar a luz?

#### 47. Consertar uma regra universal

Um programa aceita uma dupla de inteiros $(a,b)$ se, e somente se, $a<b$. Para cada dupla aceita, promete que haverá um inteiro estritamente entre eles. Descubra exatamente quais duplas aceitas quebram a promessa. Substitua a condição de entrada por outra que aceite **todas e somente** as duplas para as quais existe um inteiro $t$ com $a<t<b$. Depois caracterize as duplas para as quais existe exatamente um tal inteiro. Expresse os dois resultados em símbolos.

#### 48. O que se pode apagar?

Um quadro finito com pelo menos uma linha e uma coluna tem algumas casas marcadas. Cada linha possui ao menos uma marca e nenhuma coluna está completa. Um jogador apaga marcas, uma por vez, mantendo essas duas condições. Ele para quando nenhum apagamento permitido resta.

Em que casos a posição final depende das escolhas? E a quantidade final de marcas? Caracterize todos os quadros nos quais o jogo já começa terminado, sob as condições iniciais. Investigue também para quais números positivos de linhas e colunas é possível montar um quadro inicial.

#### 49. Quando uma única resposta basta?

Uma lista finita e não vazia contém inteiros distintos. Para cada número $x$ da lista, é permitido escolher qualquer número $y$ da mesma lista, inclusive o próprio $x$. A resposta vence quando $x+y$ é ímpar **ou** $y>x$.

Um jogador afirma que, se consegue vencer sempre vendo $x$, então também consegue vencer sempre escrevendo um único $y$ antes da partida. Investigue a afirmação. Caracterize as listas em que cada modalidade permite vitória garantida. Descubra ainda em quais listas é possível preparar **duas** respostas, podendo usar a que convier depois de ver $x$. Justifique todas as impossibilidades e construções.

#### 50. Uma inspeção sem aviso

Uma fileira tem $N$ casas, numeradas de 1 a $N$, com $N$ inteiro positivo. Uma peça ocupa uma casa desconhecida. Um inspetor pode consultar uma casa e recebe apenas “sim” ou “não” à pergunta “a peça está nesta casa ou numa das suas vizinhas imediatas?”. Nas pontas só contam casas da fileira.

Antes de receber qualquer resposta, ele anota quais casas vai consultar. Depois de receber todas as respostas, na ordem das consultas, precisa identificar sem erro a posição da peça. Consultas repetidas são permitidas.

Investigue para quais tamanhos de fileira a identificação é possível, mesmo que seja preciso consultar todas as casas. Para $N=5$, determine o menor número de consultas e apresente um plano que permita interpretar cada resultado possível.

Um colega defende que basta garantir que toda posição possível produza algum “sim”. Essa condição é suficiente? É necessária? Formule e justifique um critério que permita decidir se uma lista de consultas funciona em qualquer fileira, sem conhecer a posição real da peça.

## Gabarito comentado

### I — Ler, interpretar e formular

#### 1. Seis escritas, uma conta

(a) Expressão de valor 40. (b) Proposição falsa, pois $40\ne41$. (c) Expressão cujo valor depende de $n$. (d) Sentença aberta, satisfeita por 7, por exemplo. (e) Ordem. (f) Pergunta. As duas últimas não recebem V ou F. Para $n=3$, temos $6\cdot3-2=16$ (V) e $6\cdot3-2<16$ (F). Qualquer comparação com os valores pedidos serve.

O número é o objeto. O numeral decimal $40$ o representa diretamente e (a) o representa por operações. Serve $10n+10$, com valores 40 e 50. Basta obter 40 na primeira atribuição e qualquer outro valor na segunda.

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

#### 9. Da raiz às folhas

A raiz é $\lor$. À esquerda temos $\neg(p\land q)$ e à direita $p\land\neg r$. Assim $F=\neg(p\land q)\lor(p\land\neg r)$. A árvore de $G$ é

- $\neg$
    - $\lor$
        - $\land$
            - $p$
            - $q$
        - $\land$
            - $p$
            - $\neg$
                - $r$

Em $F$, o primeiro $p$ sobe por $\land,\neg,\lor$ e o segundo por $\land,\lor$. Em $G$, ambos sobem por $\land,\lor,\neg$, o primeiro pelo ramo esquerdo da disjunção e o segundo pelo direito.

São três letras distintas. Para cada valor de $p$, percorra VV, VF, FV e FF de $q,r$. Há oito linhas, pois repetir $p$ não abre uma escolha nova. Se $p\land\neg r$ é F, ambas dão $\neg(p\land q)$. Se é V, $F$ vale V e $G$ vale F. As discordâncias são VVF e VFF na ordem $p,q,r$.

#### 10. Uma instrução ambígua

Escreva $p$ para negativo, $q$ para par e $r$ para a comparação. Em $p\lor(q\land r)$ um negativo basta. Em $(p\lor q)\land r$ exige-se a comparação em qualquer caso. Todo negativo já é menor que 6 e, para os demais, ambas exigem $q\land r$. Com “maior que 6”, $-1$ passa na primeira e falha na segunda. A valoração FF para $q,r$ com $p$ verdadeira refuta a suposta lei.

#### 11. Da seleção à fórmula

Só se rejeita $p$ verdadeira com $q$ falsa. Servem $\neg p\lor q$ e $\neg(p\land\neg q)$. Na ordem dada, $\neg p$ fornece FFVV e $q$ fornece VFVF, cuja disjunção é VFVV. A conjunção proibida fornece FVFF, que negada dá VFVV. Aceita-se qualquer construção com a coluna pedida e o vocabulário permitido.

#### 12. Negar sem perder a fronteira

(a) $(x<-2)\lor(x\ge3)\lor(x=0)$. Basta falhar uma exigência. A negação dá F, V, V.

(b) $(x\ge1)\land((x<4)\lor(x\text{ é ímpar}))$. É preciso excluir a primeira alternativa e impedir a conjunção. Resultados F, V, F.

(c) Pela lei de De Morgan, a negação é $\neg\neg(p\lor q)\lor\neg\neg r$, isto é, $(p\lor q)\lor r$. A própria condição equivale a $\neg((p\lor q)\lor r)$.

#### 13. Três sinais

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

#### 14. Reescritas econômicas

(a) Comute $q,p$, reagrupe os termos repetidos e use idempotência. Resta $(p\land q)\lor(p\land r)\equiv p\land(q\lor r)$ por distributividade. A expansão devolve as duas conjunções distintas.

(b) $(p\lor q)\land(p\lor\neg q)\equiv p\lor(q\land\neg q)\equiv p$. A segunda distributividade põe $p$ em evidência e a contradição nada acrescenta. Só aqui $q$ perde influência.

(c) Por associatividade e comutatividade, reúna $p\land p$ em cada parcela. A idempotência dá $(p\land q)\lor(p\land r)$, que se reduz como em (a). Nos dois casos $p$ decide quando $q$ é V, e com $p$ V cada uma das outras decide quando sua companheira é F.

Na conferência de (b) com $p$ falsa, é preciso verificar que $q$ e $\neg q$ não podem valer juntos. As linhas com $p$ verdadeira ocultam essa exigência.

#### 15. Troca dentro de uma fórmula

A disjunção é $(p\lor\neg p)\land q$ pela distributividade, logo vale $q$. A negação recebe a mesma entrada e a conjunção final também. Obtemos $\neg q\land r$. Usar $p$ daria $\neg p\land r$. Com $r$ falsa ambas falham. Com $r$ verdadeira, discordam precisamente quando $p,q$ diferem. Os testes da colega eliminaram justamente essas linhas.

#### 16. Uma correção que custa uma letra

Com $p$ F e $q,r$ V, a esquerda vale V e a direita F. Troque o último $p$ por $r$. Para $p$ falsa ambos os lados corrigidos dão $q\land r$. Para $p$ verdadeira até a versão errada dá V, assim como a esquerda. Qualquer correção de uma ocorrência deve passar nesses dois casos gerais.

#### 17. O que a forma decide

(a) Tautologia, pois as duas últimas parcelas juntas negam a primeira. (b) Contradição, pois as duas últimas condições juntas negam a primeira. (c) Contingência, V em VFF e F em FFF. Use $r=\neg(p\land\neg q)$, ou qualquer fórmula verdadeira nas três linhas em que a primeira parcela falha. Em VF a primeira parcela já basta, por isso nenhuma substituição produz contradição.

#### 18. Um painel com uma entrada desconhecida

Com $p$ F, sai $q$ independentemente de $X$, como desejado. Com $p$ V, sai $X$, que deve valer $\neg q$. Na ordem VV, VF, FV, FF, a coluna é F, V, livre, livre. Servem $\neg q$ e $p\land\neg q$, distintas em FF. Toda coluna com as duas primeiras entradas fixadas serve. Só $p$ não distingue as duas primeiras linhas.

### III — Investigar relações e consequências

#### 19. A ficha que derruba a regra

(a) $p\to q$, violada por $p\land\neg q$. (b) $q\to p$, violada por $q\land\neg p$. (c) $\neg(p\to q)\equiv p\land\neg q$, que falha se falta selo ou houve conferência.

| $p$ | $q$ | (a) | (b) | (c) | $p\to\neg q$ |
|---|---|---|---|---|---|
| V | V | V | V | F | F |
| V | F | F | V | V | V |
| F | V | V | F | F | V |
| F | F | V | V | F | V |

A terceira frase afirma a violação da primeira. Sem selo, (a) é verdadeira nas duas últimas linhas e a conferência continua indeterminada.

#### 20. Três veredictos

Em 4, $p$ é F e ambas as condicionais são V. Para qualquer ímpar $n=2k+1$, $n+1=2(k+1)$ é par. A segunda regra falha já em 1, pois 2 não é múltiplo de 6. Só o veredicto sobre o domínio muda. Em ambos os testes formais a linha VF refuta $p\models q$. Para os significados iniciais ela é aritmeticamente impossível.

#### 21. Quatro direções

Ponha $P$ para ambos ímpares e $Q$ para soma par. A original vale, pois $(2u+1)+(2v+1)=2(u+v+1)$. A contrapositiva diz que, se a soma é ímpar, pelo menos um é par. Ambas falhariam exatamente com dois ímpares de soma ímpar.

A recíproca diz que soma par garante dois ímpares. A inversa diz que, havendo pelo menos um par, a soma é ímpar. Ambas falham precisamente com soma par e pelo menos um par, como em $(2,4)$, de soma 6.

#### 22. Quando há consequência?

(a) FVF na ordem $p,q,r$ satisfaz a hipótese e falha em $r$.

(b) Se $r$ fosse F, as duas condicionais só seriam V com $p,q$ falsas, o que viola a disjunção. A conclusão decorre.

(c) FFV torna as condicionais e $r$ verdadeiras, mas a disjunção falsa.

(d) Vale porque nenhuma linha satisfaz $p\land\neg p$. Assim não há linha de violação, mesmo com $q$ F. Em (b) há linhas que satisfazem os dados, por exemplo VVV. Em (d) os dados são incompatíveis.

A condicional é $((p\lor q)\land(p\to r)\land(q\to r))\to r$. A única maneira de falsificar $A\to B$ é ter $A$ verdadeira e $B$ falsa, precisamente a linha que refuta a consequência. Em (d) é a condicional inteira que é tautológica. Podemos escolher $q$ falsa, pois o antecedente continuará falso.

#### 23. Construir garantias

$T$ seleciona 6, 8, 10. “Ser 8” basta e deixa de fora 6. “Ser par” é exigida e aceita indevidamente 2. “Ser o dobro de 3, 4 ou 5” seleciona exatamente os três. “Ser maior que 7” aceita 9 e perde 6. Para outras soluções, confira respectivamente uma seleção estritamente menor contida na de $T$, uma estritamente maior que a contém, a mesma seleção e uma com perdas e acréscimos.

#### 24. Concordar em todas as fichas

As duplas são FF, VV, FF, VV. O bicondicional dá V nas quatro. Em 6, VF dá F. A linha VF é admitida para letras independentes mesmo antes da ampliação. A equivalência lógica exige todas as linhas. Servem $p\to q$ e $\neg p\lor q$, pois ambas só falham em VF. Qualquer par de escritas diferentes com colunas idênticas em todas as valorações serve.

#### 25. Definir um termo, verificar um critério

A primeira frase fixa o termo. O primeiro teste é uma caracterização. Se $a+b=2k$, então $a-b=2(k-b)$. Se $a-b=2m$, então $a+b=2(m+b)$. Os fatores entre parênteses são inteiros mesmo com negativos. O segundo teste basta, já que $2u+2v=2(u+v)$, mas perde $(-3,1)$, de soma $-2$. Não é necessário.

#### 26. Uma conclusão sem vencedor identificado

Se todas tivessem no máximo 8, o total seria no máximo 24. Logo alguma tem pelo menos 9. A distribuição $(9,8,8)$ impede prometer 10. Permutar a caixa com 9 impede nomear uma caixa garantida. Em geral, três quantidades de no máximo $k$ somam no máximo $3k$. Alguma atinge $k+1$, e $(k+1,k,k)$ impede um limite maior e uma indicação fixa, inclusive para $k=0$.

#### 27. Quais registros são indispensáveis?

De 4 vem $p$ F, de 1 vem $q$ V e de 3 vem $r$ V. Os grupos que satisfazem as duas exigências são $\{1,2,3\}$ e $\{1,3,4\}$. Para ver a exaustão, tente manter $r$ F. Sem 1, FFF é possível. Sem 3, FVF é possível. Com 1 e 3, a falsidade de $r$ força $q$ F e $p$ V, isto é, VFF. Tanto 2 quanto 4 eliminam essa última linha e cada um basta. Sem 4, restam VVV, VFV e FVV. Só $r$ fica fixo.

#### 28. O custo de uma garantia

Sem B, a linha VVF satisfaz todos os demais laudos e deixa $r$ desligado. Com B e $r$ falso, $p$ precisa ser falso. A elimina essa possibilidade. Se A faltar, C e D juntos também a eliminam, pois C exige $q$ e D então exige $p$.

Não há outra maneira. Sem A nem C, FFF satisfaz B e D. Sem A nem D, FVF satisfaz B e C. Assim os grupos em que nenhum laudo pode ser retirado são $\{A,B\}$ e $\{B,C,D\}$. Só o primeiro tem custo mínimo, 2. B pertence a toda compra suficiente. C é indispensável no trio, mas pode ser retirado da compra A, B, C. A retirada de um laudo de um grupo específico e a comparação entre todas as compras respondem a perguntas distintas.

#### 29. Os registros da folha

$A$ e $B$ dão $a=2c+3$, ímpar, incompatível com 20. Na ordem $(a,b,c)$, $(20,16,8)$ erra só $A$, $(20,17,8)$ erra só $B$ e $(19,16,8)$ erra só $C$. Assim qualquer registro pode ser o único errado, mesmo depois de saber $c=8$. A incompatibilidade localiza uma falha no conjunto dos dados, sem identificar sua posição.

### IV — Controlar generalidade, existência e dependência

#### 30. Quantas testemunhas?

Na ordem dos elementos de $D$, os quadrados são 4, 1, 0, 1, 4. A enumeração é completa.

| $a$ | Testemunhas | E | M | U | $D_2$ | N |
|---|---|---|---|---|---|---|
| $-1$ | nenhuma | F | V | F | F | V |
| $0$ | $0$ | V | V | V | F | F |
| $1$ | $-1,1$ | V | F | F | V | V |
| $4$ | $-2,2$ | V | F | F | V | V |

Escrevendo $P$ para $P_a$ e quantificando em $D$, temos

- E — $\exists x\,P(x)$.
- M — $\forall x\,\forall y\,((P(x)\land P(y))\to x=y)$.
- U — $\exists!x\,P(x)$, ou $\exists x\,(P(x)\land\forall y\,(P(y)\to y=x))$.
- $D_2$ — $\exists x\,\exists y\,(P(x)\land P(y)\land x\ne y)$.
- N — $(\forall x\,\neg P(x))\lor\exists x\,\exists y\,(P(x)\land P(y)\land x\ne y)$.

M impede duas testemunhas distintas. Sem nenhuma, a hipótese interna de M nunca ocorre. Essa linha satisfaz M sem satisfazer U e satisfaz N sem satisfazer $D_2$. U exige E e M juntas. Para $a=1$, retire $-1$ ou $1$. Qualquer outra retirada conserva as duas testemunhas.

No domínio reduzido, $P_1(-1)\lor P_1(0)\lor P_1(1)$ dá V e $P_1(-1)\land P_1(0)\land P_1(1)$ dá F. As três entradas são V, F, V.

#### 31. Os três envelopes

Se A e B têm $k$ fichas cada, C tem $7-2k$, ímpar. Em $(1,1,5)$ os três são ímpares e em $(2,2,3)$ só C é. A primeira afirmação não está garantida.

Com A par, B também é par e só C é ímpar. Como $2k<7$ e $k$ é positivo e par, necessariamente $k=2$, logo C tem 3.

Na última situação, o mesmo cálculo vale para a dupla desconhecida. A quantidade ímpar é unicamente 3 e há exatamente um envelope que a contém. As distribuições $(3,2,2),(2,3,2),(2,2,3)$ são todas possíveis. Nem mesmo saber a quantidade identifica o envelope.

#### 32. As três ocorrências de uma letra

Os dois $x$ dentro da conjunção são ligados. O último é livre. Ambos os $y$ são livres. A versão segura é $(\exists t\,((t<y)\land(t<3)))\lor(x=y)$. Com $y=1$ nenhum $t$ serve, então decide a igualdade, dando V e F nas duas primeiras duplas. Com $y=2$, $t=1$ dá V. A troca indevida transforma $x<y$ em $y<y$ sob $\exists y$, capturando o $y$ livre dessa comparação. A terceira dupla agora dá F.

#### 33. A fronteira do quantificador

Em $A$, $y$ está livre em ambas as comparações e o último $x$ está livre. Em $B$ só $y$ fica livre. Para qualquer $y$, o número $y+1$ derruba a universal interna de $A$. Resta $y<x$, ou $x>2$ no teste. Em $B$ toda dupla satisfaz uma das alternativas. Podemos usar $\forall y\,\exists x\,A$ (V, escolha $x=y+1$) e $\exists x\,\forall y\,A$ (F, tome $y=x$). Aqui os prefixos ligam apenas ocorrências ainda livres. Pode-se antes renomear o $x$ interno para $t$ para facilitar a leitura. Outros prefixos fechados servem se tiverem os valores pedidos.

#### 34. O alcance de quatro verificações

(a) V. Um produto de fatores iguais é positivo quando ambos são positivos ou ambos negativos, e zero se o fator é zero. Negação $\exists x\,(x^2<0)$.

(b) F. Para $x\le0$, $x^2\ge0\ge x$. Para $x\ge1$, há $x$ parcelas positivas iguais a $x$ em $x^2$, portanto $x^2\ge x$. Não há inteiro entre 0 e 1. Isso estabelece a negação $\forall x\,(x^2\ge x)$. O teste finito deixa infinitos casos em aberto.

(c) F, pois $1^2=1$. Negação $\exists x\,((x\text{ é ímpar})\land(x^2\le1))$. Uma só exceção basta.

(d) V pela testemunha $-4$. Negação $\forall x\,((x\ge0)\lor(x^2\ne16))$. A existência não pede verificar todos os demais.

#### 35. Um filtro vazio

Use $\forall n\,(A(n)\to B(n))$ e $\exists n\,(A(n)\land B(n))$. VV em $\{1,6\}$, VF em $\{1,2\}$ por vacuidade, FV em $\{3,6\}$ e FF em $\{1,3\}$. Só 3 viola a universal e só 6 ou 9 testemunham a existência. Isso caracteriza todas as respostas admissíveis. No caso VF, qualquer elemento satisfaz a condicional por antecedente falso. A existência da condicional não exige sequer um múltiplo.

#### 36. Quantos números podem ficar?

Elimine 2 e 4, que são exatamente as violações da primeira regra. Restam $\{1,3,5,6,7,8,9,10,11,12\}$, com duas testemunhas da segunda. Nenhum domínio admissível pode incluir um dos dois excluídos, logo o maior é único. Com variáveis no domínio escolhido, a negação é

$$
(\exists n\,((n\text{ é par})\land(n\le5)))\lor
(\forall n\,((n\text{ é par})\lor(n\ge4))).
$$

Sem ímpares, a segunda alternativa torna-se verdadeira e a primeira continua falsa.

#### 37. Uma mesma testemunha?

Uma testemunha comum serve para as duas existências, logo $A$ garante $B$. Em $\{1,2\}$ tome par e ímpar. Cada propriedade ocorre, nunca juntas. Um objeto só obrigaria coincidência. Qualquer exemplo mínimo deve distribuir as propriedades entre objetos distintos sem sobreposição. Com “ou”, um objeto que satisfaça a disjunção testemunha pelo menos uma existência e uma testemunha de qualquer lado satisfaz a disjunção. As frases passam a ser equivalentes.

Se cada objeto cumpre ambas, todos cumprem $P$ e todos cumprem $Q$. Reciprocamente, dadas as duas universais, qualquer objeto cumpre ambas. Logo $\forall x\,(P(x)\land Q(x))\equiv(\forall x\,P(x))\land(\forall x\,Q(x))$. Havendo $z$ livre, fixe a mesma atribuição de $z$ em ambos os lados. O argumento deve funcionar para cada atribuição e em toda interpretação admissível. A demonstração anterior continua válida porque nenhuma etapa depende do valor escolhido para $z$.

#### 38. Linhas, colunas e uma lacuna

Use $R(x,y)$ para sucesso, $x$ nas três tarefas e $y$ nas quatro ferramentas.

| Fórmula | Resultado | Evidência |
|---|---|---|
| $\forall x\,\exists y\,R(x,y)$ | V | Cada linha tem marca |
| $\exists y\,\forall x\,R(x,y)$ | F | Cada coluna tem falha |
| $\forall y\,\exists x\,R(x,y)$ | F | D está vazia |
| $\exists x\,\forall y\,R(x,y)$ | F | D falha em toda linha |

As negações são $\exists x\,\forall y\,\neg R(x,y)$, alguma tarefa fica sem ferramenta, e $\forall y\,\exists x\,\neg R(x,y)$, cada ferramenta falha em alguma tarefa. É preciso marcar D. Uma única marca ali não completa coluna alguma. Duas bastam, por exemplo $(1,D)$ e $(2,A)$. Em toda solução mínima preenche-se uma posição de D e completa-se A, B ou C. Há três escolhas de linha para D e três de coluna a completar, portanto nove reparos mínimos.

#### 39. Desenhe a relação

Uma regra é “$x+y$ é par”.

| $x$ | 1 | 2 |
|---|---|---|
| 1 | ✓ | · |
| 2 | · | ✓ |
| 3 | ✓ | · |

Uma linha só produz uma marca e faltaria uma coluna atendida. Com duas, bastam as duas primeiras linhas. Qualquer distribuição com uma marca por linha e ambas as colunas usadas já impede uma coluna completa. A regra proposta precisa reproduzir inclusive as ausências.

#### 40. As chaves do laboratório

I exige ao menos uma chave por porta. II exige exatamente uma por porta. III pede alguma chave que abra tudo. IV pede exatamente uma chave que abra tudo. No quadro original, cada linha tem duas marcas e só A tem a coluna completa. Os valores são V, F, V, V.

A tabela compacta abaixo registra, em cada casa, as três entradas nas colunas A, B, C, nessa ordem.

| Porta | (a) | (b) | (c) |
|---|---|---|---|
| 1 | ✓ ✓ · | · ✓ · | · · · |
| 2 | ✓ ✓ ✓ | · · ✓ | ✓ · ✓ |
| 3 | ✓ ✓ · | ✓ · · | ✓ ✓ · |

(a) Com uma alteração, B também abre a porta 2. Há duas colunas completas. Sem alteração IV permaneceria verdadeira.

(b) Cada linha precisa perder pelo menos uma marca. Três retiradas bastam, deixando B, C e A respectivamente. Nenhuma coluna é completa.

(c) I só falha com uma linha vazia. É preciso apagar pelo menos duas marcas e basta esvaziar a primeira linha. Isso impede também II, III e IV.

Em qualquer quadro com pelo menos uma porta, se III vale, escolha uma chave comum. Sob II ela já é a única que abre cada porta. Uma segunda chave comum daria duas respostas em qualquer linha, contrariando II. Logo IV é forçada. Em outras construções, confira linhas, colunas e custo separadamente.

#### 41. A ordem no registro

As únicas duplas favoráveis na ordem $(x,y)$ são $(1,2)$ e $(2,4)$. A existencial dupla é V e a universal dupla é F, por exemplo pela dupla $(1,4)$. Em $\exists y\,\exists x\,R(x,y)$ e $\forall y\,\forall x\,R(x,y)$ os resultados continuam V e F. Percorrem-se as mesmas seis duplas. Procurar alguma ou exigir todas independe da ordem, argumento válido para qualquer relação.

Já $R(y,x)$ exige $x=2y\ge4$, impossível. As duas frases passam a ter valor F. A coincidência das duas universais neste teste não estabelece equivalência geral. Por exemplo, para a relação “$a\le3$”, todas as duplas satisfazem $R(x,y)$, mas $y=4$ impede a universal com $R(y,x)$.

Só retirar 3 resolve a última tarefa, pois 3 exigiria 6. Restam 1 e 2, com respostas forçadas e distintas, 2 e 4. Assim cada linha tem resposta e nenhuma resposta é comum.

#### 42. Uma resposta que pode mudar

$\neg A$ equivale a $\exists x\,\forall y\,((y\le x)\lor(y\text{ é ímpar}))$. Já $\neg B$ equivale a $\forall y\,\exists x\,((y\le x)\lor(y\text{ é ímpar}))$. Com ambos positivos, $y=2x$ é par e supera $x$, logo $A$ vale. Contra qualquer resposta fixa use $x=y$, provando $\neg B$.

Limitando só $x$, a resposta uniforme 22 estabelece ambas. Limitando só $y$, $x=20$ deixa uma linha inteira sem saída e derruba ambas. A diferença entre os dois testes vem de qual escolha foi restringida.

No jogo, as únicas respostas são respectivamente 9 e 8, incompatíveis entre si. Na desigualdade, 4 atende a 1 e a 2, assim como qualquer par maior que 2. A resposta poder variar não a obriga a variar. Mesmo uma resposta comum a essas duas entradas não garante uma para todas. Para o domínio infinito foi preciso derrotar cada candidato, e para $x$ limitado vimos que a escolha fixa pode funcionar.

#### 43. Uma conclusão que não aponta o lugar

Seja $Q(s,i)$ a ocorrência de V na posição $i$ e F na seguinte. Vale $\forall s\,\exists i\,Q(s,i)$. O primeiro F existe e tem um V imediatamente antes, pois a sequência começa por V. Falha $\exists i\,\forall s\,Q(s,i)$. VFFFFF só cai em 1 e VVVVVF só em 5. A sequência VFVVFF cai em 1 e 4, mostrando que a existência também não assegura unicidade.

### V — Investigar, caracterizar e generalizar

#### 44. O relatório incompleto

Quem falhou em $P$ passou em $Q$ e vice-versa. Essas falhas exigem peças distintas. Sobrou no máximo uma aprovação dupla. As listas VF, FV, VF e VF, FV, VV mostram que 0 e 1 são possíveis.

Três inspeções bastam e podem ser necessárias. Qualquer que seja a ordem, as duas primeiras respostas podem ser VF e FV. O relatório então admite tanto VF quanto VV para a última peça, com totais distintos. A possibilidade de escolher a ordem não elimina essa situação.

#### 45. Até onde vale o teste?

12 e 22 terminam em 2, mas só 12 é múltiplo de 4. Nenhuma regra que veja apenas o 2 consegue separá-los. Escreva $n=100a+b$, com $b$ o número de 0 a 99 formado pelos dois últimos algarismos, completando à esquerda com zero se necessário. Assim, $104$ dá $b=4$ e $7$ dá $b=7$.

Se $b=4k$, então $n=4(25a+k)$. Se $n=4m$, então $b=4(m-25a)$. Logo basta e é necessário que $b$ seja múltiplo de 4. Para 3 nem os dois últimos bastam. 102 e 202 terminam em 02, mas $102=3\cdot34$ e $202=3\cdot67+1$. O mesmo par exclui o teste de um algarismo.

#### 46. Um intervalo de silêncio

Uma resposta deve ser $x-2$ ou $x+2$. Para $N=1,2$ nenhuma dupla serve. Para 3, as pontas se atendem e o centro fica isolado. Para 4, as duplas 1 com 3 e 2 com 4 cobrem a fileira. Para 5, a nova casa 5 pode usar 3. A conjectura é $N\ge4$.

Para todo $N\ge4$, se $x$ é 1 ou 2, use $x+2\le4$. Se $x\ge3$, use $x-2\ge1$. Ambas as respostas estão na fileira e deixam uma casa entre as posições. Os três fracassos iniciais cobrem todos os tamanhos menores. Nenhum tamanho admite resposta fixa, pois a luz pode estar na própria casa anunciada.

#### 47. Consertar uma regra universal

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

#### 48. O que se pode apagar?

Apagar marcas nunca completa uma coluna. Assim pode-se apagar em qualquer linha com duas ou mais marcas e nunca em uma linha com uma só. O jogo termina exatamente com uma marca por linha, logo a quantidade final é o número de linhas. A posição é única se já havia uma por linha. Se havia duas em alguma linha, podemos preservar qualquer uma delas e apagar as demais nessa linha, sem afetar as escolhas nas outras.

Por exemplo, com três linhas e duas colunas, marque ambas na primeira, só a esquerda na segunda e só a direita na terceira. Há dois finais. Com uma linha, toda marca completaria uma coluna. Com uma coluna, atender todas as linhas a completaria. Com pelo menos duas de cada, marque a primeira coluna só na primeira linha e a segunda em todas as demais. Deixe as outras vazias. Nenhuma coluna fica completa.

#### 49. Quando uma única resposta basta?

Para uma escolha fixa $y$, o adversário pode jogar $x=y$. A soma $2y$ é par e $y>x$ falha. Logo nenhuma lista admite vitória com uma resposta fixa.

Para vencer depois de ver $x$, listas como $\{2,5\}$ já refutam o jogador, pois basta usar o outro número. Em geral, se há um par e um ímpar, guarde um de cada e responda com a paridade oposta. A soma $2u+(2v+1)=2(u+v)+1$ é ímpar. Essas duas respostas previamente escolhidas também bastam.

Se todos têm a mesma paridade, duas escolhas somam $2(u+v)$ ou $2(u+v+1)$, sempre par. Como a lista é finita e não vazia, podemos comparar seus elementos e tomar o maior como $x$. Nenhum $y$ o supera. Falham até as respostas livres, portanto também falha qualquer par preparado. Assim as duas modalidades com escolha posterior funcionam exatamente nas listas com ambas as paridades. Uma lista unitária já está entre os casos impossíveis.

#### 50. Uma inspeção sem aviso

Comece comparando as respostas de posições distintas. Para $N=1$ já se conhece a posição. Para $N=2$, qualquer consulta dá “sim” nas duas posições, mesmo repetida. A identificação é impossível.

Para $N\ge3$, consulte todas as casas em ordem. Se a peça está na primeira casa, só as casas 1 e 2 respondem “sim”. Na última, só $N-1$ e $N$ respondem “sim”. Esses dois pares são distintos, inclusive para $N=3$. Em qualquer posição interna, aparecem três “sim” consecutivos, e a posição é a do meio. Isso cobre todos os tamanhos exceto 2.

Para cinco casas, duas consultas dão no máximo as quatro sequências SS, SN, NS e NN, com S para “sim” e N para “não”. Se cada uma identificasse no máximo uma posição, cobriríamos no máximo quatro casas. Portanto precisamos de pelo menos três consultas. Consulte 2, 3 e 4.

| Posição da peça | Consulta 2 | Consulta 3 | Consulta 4 |
|---|---|---|---|
| 1 | S | N | N |
| 2 | S | S | N |
| 3 | S | S | S |
| 4 | N | S | S |
| 5 | N | N | S |

Cada sequência observável aponta uma única linha. O custo 3 é atingido. Qualquer outra lista de três consultas com cinco linhas distintas também é ótima.

Consultar apenas 2 e 4 já garante algum “sim” para todas as posições, mas 1 e 2 produzem ambas SN. Também é possível identificar uma posição por respostas exclusivamente negativas. Em cinco casas, as consultas 1, 2 e 3 dão, para as posições de 1 a 5, SSN, SSS, NSS, NNS e NNN. Só a última posição produz três negativas.

O critério exato é que, para quaisquer duas posições distintas, exista pelo menos uma consulta da lista que responda “sim” para uma e “não” para a outra. Se faltar essa consulta, as duas posições geram a mesma sequência e nenhuma leitura resolve a dúvida. Se ela existir para cada par, duas posições jamais produzem a mesma sequência. Como a peça está na fileira, a sequência obtida tem uma origem e, pelo critério, só uma. Isso prova as duas direções, inclusive quando há uma única posição possível.

## Referências e proveniência

**Base curricular.** Plano de Estudo Matemático V5.0, *Linguagem e Lógica Matemática*, Texto Mestre Teórico, Partes I–IV, revisão de 27 de dezembro de 2026. A questão 42 recupera o jogo dos complementos e a 45 investiga os limites do critério decimal.

**Origem das atividades.** Esta edição retoma, com revisão, o Texto Prático Experimental do Tópico 1.1 de 20 de dezembro de 2026. As questões 1–8, 10–14, 16–27, 29–30, 32–39 e 41–49 correspondem, na ordem, às 44 questões do experimento. As questões 30 e 41 foram reconstruídas. As questões 9, 15, 28, 31, 40 e 50 são novas e de elaboração própria.

A questão 29 é uma adaptação interna inspirada em [Alguém Mentiu](https://clubes.obmep.org.br/blog/probleminha-alguem-mentiu/), dos Clubes de Matemática da OBMEP. A versão do Plano altera os dados e investiga se é possível localizar o erro. As demais atividades são de elaboração do projeto. Não há reprodução integral de questão externa.

**Leituras de apoio.** Para composição de condições e tabelas, Richard Hammack, *Book of Proof*, 3ª edição, §2.5, e Donna Kirk e colaboradores, *Contemporary Mathematics*, OpenStax, §2.3. Para negação e ordem dos quantificadores, Oscar Levin, [*Discrete Mathematics: An Open Introduction*, §3.3.4](https://discrete.openmathbooks.org/dmoi2/sec_quantifiers.html). Para exploração de casos particulares e extremos, SFBA ARML, [*Problem Solving Heuristics*](https://math.berkeley.edu/~moorxu/oldsite/misc/heuristics.pdf), 2010.
