# 1.2 — Argumentação, Demonstração e Refutação

*Plano de Estudo Matemático V5.0 — Programa de Formação Matemática Fundamental*  
*Macroestrutura 1 — Linguagem, Lógica e Raciocínio Matemático*

**Texto Mestre Teórico · Definitivo e congelado · Aprovado em 1 de janeiro de 2027**

## Parte I — Das afirmações aos argumentos

No jogo dos complementos, bastou examinar duas escolhas extremas para descobrir qual soma poderia funcionar. Por que, então, tivemos o trabalho de construir uma resposta para cada escolha? As duas pontas nos disseram que **nenhuma outra soma serviria**. Ainda devíamos ao leitor uma razão para aceitar que **aquela soma serviria**. Uma parte da investigação podia estar inteiramente correta e a conclusão ainda exigir trabalho.

Como saber, diante de uma conclusão matemática, se as razões apresentadas bastam para sustentá-la?

### Três verdades e um passo em falso

> Todo múltiplo de 4 é par.  
> O número 12 é par.  
> Portanto, 12 é múltiplo de 4.

Podemos conferir cada frase. Um múltiplo de 4 tem a forma $4k=2(2k)$, com $k$ inteiro, e por isso é par. Temos também $12=2\cdot6$ e $12=4\cdot3$. As três afirmações passaram pela conferência. Ficou por examinar uma palavra.

**Portanto** indica que as duas primeiras razões bastam para sustentar a última afirmação. Para testar essa passagem, cubra o número 12. De um inteiro escondido sabemos que é par. Sabemos também que todo múltiplo de 4 é par. Já podemos garantir que o número escondido é múltiplo de 4?

Ele poderia ser 6. As duas razões continuariam verdadeiras, mas a conclusão seria falsa. O 6 fica estritamente entre dois múltiplos consecutivos de 4, o 4 e o 8. Saber que o número é par ainda deixa abertas possibilidades que a conclusão exclui.

Substituir 12 por 6 testa a **forma do raciocínio**. A substituição muda a afirmação particular sobre o número. Em especial, não temos como tornar falsa a igualdade $12=4\cdot3$ conservando a aritmética usual. Foi justamente essa igualdade, uma informação adicional, que resolveu a questão particular. A propriedade de ser par, sozinha, não fez esse trabalho.

Chamamos de **premissas** as afirmações apresentadas como razões e de **conclusão** a afirmação que se pretende sustentar. A passagem das razões ao que delas se extrai é uma **inferência**. Um **argumento** pode conter uma só inferência ou várias, de modo que uma conclusão intermediária passe a servir de premissa em outra etapa.

Uma **hipótese** é uma condição que tomamos como dada para investigar o que decorre dela. Pode ser um dado do problema ou uma suposição introduzida apenas em parte da solução. Quando supomos que um inteiro é múltiplo de 4 para investigar sua paridade, a afirmação obtida depende dessa hipótese. Ao final podemos afirmar sobre qualquer inteiro que, **se** ele for múltiplo de 4, **então** será par. A condição acompanha a conclusão.

### O que é preciso conservar numa inferência

Conservamos a lógica clássica de 1.1. Cada proposição tem um dos dois valores, verdadeiro ou falso, e os domínios de quantificação são não vazios. Mesmo assim, pode acontecer que nenhum objeto do domínio satisfaça certa condição.

Um argumento é **válido** quando não existe interpretação admissível em que todas as premissas sejam verdadeiras e a conclusão seja falsa. A validade protege a passagem da verdade das premissas à verdade da conclusão. Para usar essa proteção, ainda precisamos saber se as premissas são verdadeiras. Um argumento válido com premissas verdadeiras é **sólido**.

Compare quatro raciocínios. Em cada linha examinamos a regra de passagem usada com um inteiro, sem recorrer a outras informações sobre o número para completar o argumento.

| Regra apresentada | Dado | Conclusão proposta | Exame da passagem |
|---|---|---|---|
| Todo múltiplo de 4 é par | 12 é múltiplo de 4 | 12 é par | Válida, com premissas verdadeiras |
| Todo par é múltiplo de 4 | 6 é par | 6 é múltiplo de 4 | Válida, com a primeira premissa falsa |
| Todo múltiplo de 4 é par | 12 é par | 12 é múltiplo de 4 | Forma inválida, conclusão verdadeira |
| Todo múltiplo de 4 é par | 6 é par | 6 é múltiplo de 4 | Forma inválida, conclusão falsa |

A segunda e a quarta linhas chegam ao mesmo erro. Na segunda, o raciocínio aplicou fielmente uma regra falsa. Na quarta, a regra é verdadeira e foi percorrida na direção errada. Para corrigir o primeiro argumento, precisamos rever o que ele admite. Para corrigir o segundo, precisamos rever o que ele infere.

No Tópico 1.1, examinamos quando uma fórmula $A$ garante outra fórmula $B$. Com várias premissas, interessam as linhas em que **todas** são verdadeiras ao mesmo tempo. Para uma lista finita de $k$ premissas, com $k\ge 1$, escrevemos

$$
A_1,\ldots,A_k\models B.
$$

No contexto proposicional, essa relação vale precisamente quando a fórmula

$$
(A_1\land\cdots\land A_k)\to B
$$

é uma tautologia. Se houver uma valoração que desminta a condicional, a conjunção inteira será verdadeira e $B$ será falsa. Teremos exatamente uma falha da inferência. Reciprocamente, qualquer falha da inferência fornece uma linha falsa para a condicional. Para uma única premissa, o antecedente é simplesmente $A_1$.

Isso explica por que há tanto interesse em encontrar uma única linha. Quem sustenta a validade se compromete com todas as valorações. Quem a contesta pode concentrar a busca nas que tornam falsa a conclusão e tentar preservar nelas as premissas.

É preciso decidir o que pode variar. Na aritmética usual, $12>7$ é uma verdade particular. Para qualquer inteiro $n$, de $n>7$ podemos concluir $n>2$ porque $7>2$ e a ordem é transitiva. Se representarmos as duas comparações por letras independentes $p$ e $q$, a linha V, F impede afirmar $p\models q$. Essa linha é admissível para as letras e irrealizável para as comparações dadas. A justificação matemática usou uma propriedade da ordem que a simples substituição por letras deixou de registrar.

Há um modo peculiar de passar pelo teste de validade. Considere as premissas $p\lor q$, $\neg p$ e $\neg q$. As duas últimas exigem que ambas as letras sejam falsas, o que derruba a primeira. Por isso,

$$
p\lor q,\ \neg p,\ \neg q\models r
$$

para qualquer letra $r$. Nenhuma linha preserva as três premissas, muito menos uma que ainda torne $r$ falsa. A consequência vale por vacuidade. Pela mesma razão, poderíamos concluir $\neg r$ sob essas premissas. A letra $r$, isoladamente, continua admitindo os dois valores. Antes de extrair uma conclusão sobre uma situação concreta, convém verificar se é possível que os dados descrevam uma mesma situação.

### Como as razões se combinam

Voltemos ao primeiro argumento. Escreva $p$ para “o inteiro é múltiplo de 4” e $q$ para “o inteiro é par”. Aplicar a regra geral ao inteiro em exame fornece $p\to q$. Compare o que acontece conforme o segundo dado seja $p$ ou $q$.

| $p$ | $q$ | $p\to q$ | $(p\to q)\land p$ | $(p\to q)\land q$ |
|:---:|:---:|:---:|:---:|:---:|
| V | V | V | V | V |
| V | F | F | F | F |
| F | V | V | F | V |
| F | F | V | F | F |

Na penúltima coluna, só a primeira linha conserva as duas premissas. Nela, $q$ é verdadeira. A inferência $p\to q,\ p\ \therefore q$ recebe o nome de *modus ponens*. O sinal $\therefore$ lê-se “portanto” e introduz a conclusão proposta. É o exame da passagem que decide se ela procede.

A última coluna admite também a terceira linha. A tentativa $p\to q,\ q\ \therefore p$ é a **afirmação do consequente**. A terceira linha a invalida e, com os significados escolhidos, o inteiro 6 a realiza.

Imagine agora que recebemos uma informação negativa. Se sabemos $\neg q$, a única linha que conserva $p\to q$ é a última. Dela obtemos $\neg p$. É o *modus tollens*. A razão é simples. Se $p$ ocorresse, exigiria justamente o $q$ que sabemos ter falhado. Já a **negação do antecedente**, $p\to q,\ \neg p\ \therefore\neg q$, falha na mesma terceira linha que a afirmação do consequente. Excluir uma razão suficiente para $q$ deixa abertas outras maneiras de obter $q$.

As inferências começam a mostrar sua utilidade quando se encadeiam. Considere um painel com duas entradas, $p$ e $q$, e uma luz $r$. Cada letra significa que o sinal correspondente está ativo. O painel obedece às regras $p\to r$ e $q\to r$. Sabemos que $p\lor q$. É possível decidir o estado da luz sem descobrir qual entrada está ativa?

Se a luz estivesse apagada, por *modus tollens* a primeira regra excluiria $p$ e a segunda excluiria $q$. Isso é incompatível com a disjunção. Portanto, a luz está acesa. É possível também seguir adiante a partir dos dados. Se $p$ estiver ativa, a primeira regra resolve. Se $q$ estiver ativa, a segunda resolve. A possibilidade de ambas estarem ativas está coberta pelas duas razões.

Altere agora a informação disponível. A segunda regra foi perdida, mas sabemos que $p$ está inativa. O quadro mostra até onde podemos ir.

| Passo | Afirmação | De onde vem |
|---|---|---|
| 1 | $p\lor q$ | Leitura do painel |
| 2 | $\neg p$ | Teste da primeira entrada |
| 3 | $q$ | 1 e 2. A alternativa $p$ foi excluída |
| 4 | $p\to r$ | Regra conservada |

O passo 3 é o **silogismo disjuntivo**. Se pelo menos uma alternativa vale e a primeira falha, resta a segunda. O passo 4 não permite avançar até $r$. Tanto $(F,V,V)$ quanto $(F,V,F)$, na ordem $p,q,r$, satisfazem todos os registros. O quadro explica por que sabemos mais sobre as entradas do que sobre a luz.

Podemos reunir 2 e 3 em $\neg p\land q$ pela **introdução da conjunção**. Essa operação exige que as duas informações valham na mesma situação. Pela **eliminação da conjunção**, recuperamos qualquer uma das partes, pois uma conjunção verdadeira exige ambas. De $q$ podemos ainda passar a $q\lor r$ pela **introdução da disjunção**. Basta que $q$ seja verdadeira para que pelo menos uma parte seja verdadeira. A nova afirmação diz menos que $q$ e nada decide, por si só, sobre $r$.

Por que desejar uma afirmação mais fraca? Suponha que o manual assegure que, se $q\lor r$, um alarme $s$ está ativo. O que parecia perda de informação fornece exatamente a entrada da regra seguinte. De $q$ chegamos a $q\lor r$ e daí a $s$. Esse é o mecanismo do **encadeamento de condicionais**. De $A\to B$ e $B\to C$ segue $A\to C$, pois qualquer ocorrência de $A$ obriga primeiro $B$ e depois $C$. Se $A$ não ocorre, a condicional final já está satisfeita.

### Escolher um objeto e responder por todos

Na modalidade de resposta dependente com repetição do jogo dos complementos de 1.1, alguém prometia, para cada inteiro $x$ de 1 a $N$, uma resposta $y$ na mesma lista que completasse a soma $s$. Se a promessa vale, podemos pedir a resposta a 1 e a resposta a $N$. Ambos pertencem ao domínio porque $N$ é inteiro positivo. Com 1, a soma não ultrapassa $N+1$. Com $N$, a soma não fica abaixo de $N+1$. Logo $s=N+1$.

Por que bastou examinar os extremos, que até coincidem quando $N=1$? Estávamos **extraindo consequências** de uma universal já admitida como hipótese. De $\forall x\,P(x)$ podemos obter $P(a)$ para qualquer $a$ admissível. Para fazer o caminho de volta, conferir apenas as extremidades deixaria sem resposta o que se passa no interior. Uma propriedade como “ser 1 ou ser $N$” vale nas duas pontas e falha em 2 se $N\ge3$.

A construção $y=N+1-x$ tinha outra força. Ao verificar $1\le y\le N$ e $x+y=N+1$, usamos apenas que $x$ era um inteiro com $1\le x\le N$. Qualquer escolha permitida poderia ocupar seu lugar. É isso que chamamos de tomar um **objeto arbitrário**. A letra por si só não dá generalidade ao argumento. O que importa é quais propriedades da escolha foram usadas.

Há uma assimetria semelhante na existência. De $P(a)$, com $a$ admissível, podemos concluir $\exists x\,P(x)$. Se recebemos a existência como dado, podemos dar um nome novo, digamos $u$, a uma testemunha e raciocinar com $P(u)$. O nome guarda o lugar de um objeto que serve. Não nos dá licença para escolhê-lo à vontade.

Se uma lista de inteiros contém um múltiplo de 4, chamemos um deles de $u$. Como $u=4k$ para algum inteiro $k$, ele é par. Concluímos que a lista contém um par. A conclusão já dispensa o nome provisório. Seria indevido afirmar que o primeiro termo da lista é par. Em $(3,8,5)$, a testemunha ocupa a segunda posição. E se a existência veio depois de fixar um $x$, como no jogo, a testemunha pode depender desse $x$. Guardar o mesmo nome ao mudar a primeira escolha não garante que o objeto continue servindo.

### Onde uma demonstração começa

Uma **definição** fixa um significado. Podemos chamar de central um cartão de uma fileira que tenha tantos cartões à sua esquerda quanto à sua direita. A definição permite reconhecer um cartão central. Em uma fileira de dois cartões, nenhum satisfaz a exigência. Para afirmar que o objeto definido existe, precisamos de uma razão adicional.

Uma **demonstração** estabelece a afirmação em todo o alcance declarado, ligando definições, hipóteses e conhecimentos disponíveis por inferências válidas. Uma cadeia de razões precisa de pontos de partida. Um **axioma** ou **postulado** é uma afirmação adotada como ponto de partida de uma teoria. Um **resultado admitido** pode ter demonstração em outro lugar e ser usado aqui sem refazê-la. A distinção diz respeito ao papel que a afirmação desempenha.

Usaremos as propriedades usuais da aritmética inteira. Somas, diferenças e produtos de inteiros continuam sendo inteiros. Podemos reagrupar e permutar parcelas ou fatores e distribuir a multiplicação sobre uma soma. Podemos substituir iguais por iguais e somar ou subtrair a mesma quantidade nos dois membros de uma igualdade. A ordem é preservada ao somar o mesmo número aos dois lados de uma desigualdade. Admitimos essas propriedades no domínio indicado. Quando uma operação exigir outra condição, teremos de verificá-la.

Um resultado demonstrado pode ser apresentado como **teorema**. Quando a função principal de um resultado é abrir caminho para outro, é comum chamá-lo de **lema**. Uma consequência que se obtém com pouco trabalho de um resultado anterior é um **corolário**. Os nomes indicam a organização das ideias. Todos exigem justificação.

Ao desenhar fileiras de três e cinco cartões, observamos um cartão central. Ao variar deliberadamente o comprimento, fazemos uma experiência. Podemos verificar posição por posição que quatro cartões não admitem centro e propor a **conjectura** de que os comprimentos ímpares são exatamente os que o admitem. A experiência indicou até uma maneira de atacar o problema. Se retirarmos o cartão central, o que deve sobrar de cada lado? Essa pergunta, feita a partir do que gostaríamos de provar, pode ajudar a descobrir uma demonstração.


## Parte II — A construção das demonstrações

### Procurar uma ponte entre os dados e o objetivo

Numa fileira de 17 cartões há um caminho rápido para o centro. Reserve um cartão e divida os 16 restantes igualmente entre os dois lados. O cartão reservado ocupará a nona posição. Mas o problema geral começa um pouco antes dessa divisão. Quem garante que, depois de reservar um cartão, será possível repartir os demais igualmente?

Se o comprimento $N$ é ímpar e positivo, podemos escrevê-lo como $2k+1$ com $k$ inteiro não negativo. A expressão já contém uma instrução de montagem. Coloque $k$ cartões à esquerda, um no meio e $k$ à direita. Foram usados $k+1+k=2k+1=N$ cartões. Na fileira já montada, isso significa escolher a posição $k+1$. A construção vale até para $k=0$, quando não há cartões de nenhum dos lados.

Essa prova foi descoberta imaginando o resultado pronto. Se houvesse um centro, os dois lados teriam o mesmo tamanho. Na justificação, porém, começamos com o comprimento ímpar e produzimos uma posição que funciona. São duas direções de pensamento. Confundi-las pode transformar uma boa ideia de descoberta em uma prova incompleta.

Para demonstrar diretamente

$$
\forall x\,\bigl(P(x)\to Q(x)\bigr),
$$

tomamos $x$ arbitrário no domínio e admitimos $P(x)$. Sob essa hipótese buscamos $Q(x)$. Ao conseguir isso, excluímos a única maneira de a condicional falhar. Podemos encerrar a suposição de $P(x)$ e conservar a conclusão condicional $P(x)\to Q(x)$. Como o argumento não usou nenhuma particularidade indevida de $x$, alcançamos a universal. Se a hipótese não for satisfeita por objeto algum, a condicional geral vale por vacuidade e continua em aberto qualquer pretensão de construir um exemplo da hipótese.

No problema da fileira, a hipótese de paridade fornece um inteiro $k$. A conclusão exige uma posição. O passo decisivo foi perceber que $k$ contava os cartões que deveriam ficar antes dessa posição. Vejamos uma situação em que o número auxiliar de que precisamos está menos visível.

### Como fabricar uma testemunha

Queremos provar que a soma de dois inteiros ímpares é par. O que teríamos de exibir para convencer alguém de que uma soma $a+b$ é par? Pela definição, um inteiro $h$ para o qual

$$
a+b=2h.
$$

Escrever essa igualdade como **meta** ajuda a procurar $h$. Tratá-la como fato e dizer que basta escolher a metade da soma deixaria pendente exatamente a pergunta. Que razão temos para saber que essa metade é inteira?

Olhemos agora para o que já temos. No Tópico 1.1 usamos a separação dos inteiros em pares e ímpares. Admitimos a propriedade elementar de que, ao agrupar uma quantidade não negativa em pares, sobra zero ou uma unidade. Obtemos assim $2k$ ou $2k+1$. A classificação alcança os negativos porque o oposto de $2k$ é $2(-k)$ e o oposto de $2k+1$ é $2(-k-1)+1$. As formas não se confundem. O número $2k+1$ está estritamente entre $2k$ e $2(k+1)$, dois dobros consecutivos, sem outro dobro inteiro entre eles.

Sejam então $a$ e $b$ inteiros ímpares quaisquer. Existem inteiros $k$ e $m$ tais que

$$
a=2k+1,\qquad b=2m+1.
$$

Por que duas letras? Se usássemos $2k+1$ para ambos, teríamos imposto $a=b$. A soma $5+3$ já escaparia à prova. Letras distintas deixam as escolhas independentes e continuam permitindo que, em certas somas, os dois números coincidam.

Substituímos cada parcela pela representação que a hipótese fornece. As duas unidades soltas formam um novo par.

$$
\begin{aligned}
a+b&=(2k+1)+(2m+1)\\
   &=2k+2m+2\\
   &=2(k+m+1).
\end{aligned}
$$

Na última linha usamos a distributividade em sentido inverso. Encontramos o inteiro procurado, $h=k+m+1$. Ele é inteiro porque $k$ e $m$ são inteiros e a soma permanece nesse domínio. A igualdade final satisfaz a definição de par. Nenhuma etapa exigiu positividade, ordem entre as parcelas ou valores particulares. Isso conclui a prova.

O argumento deixa uma imagem útil. Para duas quantidades positivas, cada par de pontos entre parênteses representa um grupo já formado. A última coluna separa o que sobrou.

| Parcela | Pares completos | Unidade restante |
|---|---|:---:|
| 5 | (● ●) (● ●) | ● |
| 3 | (● ●) | ● |
| Total após reunir as sobras | (● ●) (● ●) (● ●) (● ●) | nenhuma |

O arranjo verifica $5+3=8$. Para usá-lo numa prova geral sobre quantidades positivas ímpares, imagine qualquer número de grupos completos em cada linha. A quantidade de grupos pode variar livremente. O que permanece é uma unidade em cada linha, e as duas sempre formam um par. A figura participa da prova quando sabemos justificar por que a operação independe do tamanho das linhas. Para $-5+3$, a leitura por contagem de pontos já não se aplica diretamente. A igualdade com $k=-3$ e $m=1$ continua funcionando e dá $2(-3+1+1)=-2$.

Há uma escolha de representação por trás das duas provas. Para descobrir o mecanismo, separar as unidades é esclarecedor. Para alcançar todos os inteiros sem distinguir sinais, a representação literal custa pouco e faz mais trabalho.

### Até onde podemos raciocinar de trás para a frente?

Se a meta é $Q$, encontrar uma condição $R$ tal que $R\to Q$ nos dá uma nova meta útil. Podemos tentar demonstrar $R$. Já uma consequência $Q\to S$ nos informa o que teria de ocorrer se estivéssemos certos. Se $S$ falhar, temos uma objeção decisiva. Se $S$ valer, talvez ainda estejamos longe de $Q$.

Para ver essa diferença com uma questão de ordem, suponha que $a$ e $b$ sejam inteiros e que $a+b>20$. Queremos garantir que um deles seja pelo menos 11. Podemos começar pelo fim. Bastaria saber que o maior dos dois é pelo menos 11. Como obter informação sobre o maior quando recebemos apenas a soma?

Chame de $M$ o maior valor entre $a$ e $b$, tomando o valor comum em caso de empate. Cada parcela é no máximo $M$. Somando essas duas comparações, obtemos

$$
20<a+b\le M+M=2M.
$$

Se $M$ fosse no máximo 10, o dobro seria no máximo 20. Assim $M>10$ e, sendo inteiro, $M\ge11$. Como $M$ é uma das parcelas, temos a garantia. A escolha de qual parcela usar foi adiada até o ponto em que bastava saber que uma delas realizava o maior valor.

Uma tentativa tentadora seria provar que as duas parcelas são pelo menos 11. Isso certamente bastaria, mas é demais. Com $a=20$ e $b=1$ a hipótese vale e a meta intermediária falha. A objeção atingiu o caminho escolhido. A conclusão original sobre uma das parcelas sobreviveu. Uma pista para descobrir provas é perguntar se o obstáculo veio do próprio problema ou de uma exigência que nós acrescentamos.

Essa distinção ajuda a escolher experiências. Se quisermos testar a garantia sobre **uma** parcela, a dupla $(20,1)$ é pouco exigente. O 20 sozinho ultrapassa a garantia por nove unidades. Tentemos repartir a menor soma permitida, 21, de maneira tão equilibrada quanto possível. Duas parcelas iguais não servem, pois a soma seria o dobro de um inteiro e, portanto, par. Sobram, como vizinhos do ponto de equilíbrio, 10 e 11. O teste foi escolhido para pôr a garantia em risco. Seu êxito ainda não substituiria a prova com $M$.

Podemos ainda perguntar se 11 é a melhor garantia inteira. A dupla $(10,11)$ satisfaz a hipótese e impede prometer 12. A mesma demonstração que deu uma garantia, acompanhada de um exemplo cuidadosamente escolhido, agora determina seu limite.

### Casos que cobrem o problema

Para um inteiro $n$, o produto $n(n+1)$ reúne dois consecutivos. Ao experimentar $4\cdot5$ e $5\cdot6$, obtemos produtos pares por razões ligeiramente diferentes. No primeiro, o fator à esquerda é par. No segundo, é o da direita. Há motivo para acreditar que essas duas possibilidades cobrem o problema inteiro?

Primeiro isolemos um **lema**. Um produto de inteiros com um fator par é par. De fato, se esse fator é $2u$ e o outro é $v$, o produto é $(2u)v=2(uv)$, com $uv$ inteiro. A ordem dos fatores pode ser trocada.

Agora, se $n$ é par, o lema se aplica ao primeiro fator. Se $n$ é ímpar, escrevemos $n=2k+1$. Segue que $n+1=2k+2=2(k+1)$, e o lema se aplica ao segundo fator. Todo inteiro é par ou ímpar. Portanto, $n(n+1)$ é par para todo inteiro $n$.

O produto pode inclusive ser zero, como para $n=-1$ e $n=0$. O lema os alcança porque $0=2\cdot0$. Como **corolário**, $n^2+n$ é par para todo inteiro $n$, pois a distributividade dá $n(n+1)=n^2+n$.

O que distinguiu os dois produtos calculados no início dos dois casos da prova? Os produtos particulares mostraram onde procurar a razão. Cada caso da prova acolheu todos os inteiros de uma classe. Em linguagem proposicional, se temos $A\lor B$ e estabelecemos tanto $A\to C$ quanto $B\to C$, a conclusão $C$ está garantida. Se ela fosse falsa, por *modus tollens* seriam falsas as duas alternativas.

Nada exige que os casos se excluam. Para comparar dois inteiros $a,b$, podemos examinar $a\le b$ e $b\le a$. O empate aparece nos dois casos. Se usássemos apenas $a<b$ e $b<a$, o empate desapareceria. Uma conclusão verdadeira em ambos os casos estritos, como “os números são distintos”, pode falhar precisamente na fronteira esquecida.

Isso esclarece a expressão **sem perda de generalidade**. No problema da soma maior que 20, poderíamos supor $a\le b$. Se recebêssemos os números na ordem contrária, trocar os nomes preservaria a soma e a conclusão de que pelo menos um deles é maior que 10. A troca transforma qualquer caso restante em um caso tratado. Se o pedido fosse provar que *a segunda parcela* é maior que 10, a troca mudaria o pedido. A dupla $(20,1)$ mostra o preço dessa redução indevida.

### As duas direções de uma caracterização

Retomemos as fileiras. Já demonstramos que todo comprimento positivo ímpar admite cartão central. E se partirmos de uma fileira em que existe um centro? Conte $k$ cartões à esquerda dele. Pela definição, há $k$ à direita. Logo o comprimento é $k+1+k=2k+1$, ímpar. Temos agora uma caracterização completa.

A distinção entre as direções ganha força quando a propriedade a investigar também envolve uma escolha. Considere o enunciado

> Um inteiro é ímpar se e somente se pode ser escrito como soma de dois inteiros consecutivos.

Num sentido, recebemos a representação pronta. Se $n=k+(k+1)$ para algum inteiro $k$, então $n=2k+1$ é ímpar. Isso prova que toda soma desse tipo tem a propriedade anunciada.

No outro sentido, recebemos um inteiro ímpar $n$. Precisamos **produzir** os consecutivos. Da definição vem um inteiro $k$ com $n=2k+1$. Escolhemos $k$ e $k+1$. São consecutivos e sua soma é $n$. Por exemplo, para $-7$ a escolha é $-4$ e $-3$. Não há restrição de sinal.

O cálculo central é quase idêntico nas duas passagens. O que se faz com ele muda. Numa direção, verificamos o que qualquer representação garante. Na outra, mostramos que ninguém com a propriedade fica sem representação. Demonstrar $P\leftrightarrow Q$ exige ambas as garantias. Em 1.3, esse mesmo movimento permitirá mostrar que duas descrições selecionam exatamente os mesmos objetos, investigando primeiro se uma delas deixa escapar algum objeto da outra e depois invertendo seus papéis.

### Uma solução, no máximo uma, exatamente uma

Poderia $-7$ ter outra representação por consecutivos? Para evitar contar a troca de ordem como novidade, escrevamos sempre o menor primeiro. Se duas representações do mesmo inteiro começam em $k$ e $j$, temos

$$
2k+1=2j+1.
$$

Subtraindo 1, obtemos $2k=2j$. Se $k<j$, somar duas cópias da comparação daria $2k<2j$. Se $j<k$, teríamos a desigualdade contrária. Resta $k=j$, o que determina também o segundo termo. A mesma comparação mostra que nenhum inteiro admite duas representações distintas dessa forma.

Observe a diferença de alcance. O último argumento vale inclusive para 8. Ele mostra que 8 tem **no máximo uma** representação. Da caracterização anterior sabemos que 8 não tem nenhuma. Para um ímpar, somamos ao argumento de unicidade a construção que assegura existência. Com $P(k)$ significando $n=k+(k+1)$, as duas obrigações são

$$
\exists k\,P(k)
\qquad\text{e}\qquad
\forall k\,\forall j\,\bigl((P(k)\land P(j))\to k=j\bigr).
$$

Juntas estabelecem $\exists! k\,P(k)$. A comparação de duas testemunhas começa admitindo que ambas atendem ao pedido. Não precisamos supor que sejam distintas, nem que uma delas já seja conhecida.

Uma construção pode ainda fornecer um procedimento. Para um ímpar dado, subtraia 1, tome a metade inteira do resultado par e use o número obtido como primeiro termo. Sabemos por que o procedimento é admissível. A primeira operação deixa $2k$ e a metade recupera $k$.

Compare com os três cartões de 1.1. Cada cartão esconde um inteiro. Se os dois primeiros têm a mesma paridade, já temos uma dupla. Se diferem, o terceiro combina com um deles. A prova garante a existência em toda distribuição. Para qualquer dupla apontada de antemão, porém, podemos escrever 2 num de seus cartões e 3 no outro. Nenhuma dupla fixa é garantida. Com os três números pares, até há várias escolhas possíveis.

A diferença pode ser expressa com $R(c,u)$ significando que, na distribuição $c$, a dupla de posições $u$ tem paridades iguais. Provamos $\forall c\,\exists u\,R(c,u)$ e refutamos $\exists u\,\forall c\,R(c,u)$. Se pudermos ver os cartões, a própria análise de casos ensina a escolher a dupla. O limite anterior vinha da informação disponível antes de olhar. Essa distinção entre garantir e identificar não classifica por si só todos os modos matemáticos de provar existência.

Um argumento de existência é **construtivo** quando fornece uma testemunha ou um meio de obtê-la a partir dos dados. Já uma prova que exclua a possibilidade de não haver solução pode estabelecer a existência sem fornecer, por esse raciocínio, um modo de encontrar a solução. Nesse sentido falamos de uma prova **não construtiva**. A forma de redigir a prova pode esconder uma construção recuperável. Nos três cartões, basta revelar as paridades para executar as escolhas que o argumento descreve.

### Quando só resta uma possibilidade

Há um perigo na direção contrária. Podemos saber exatamente como uma solução teria de ser e ainda não saber se existe alguma. Uma adaptação da questão 1 da OBMEP de 2025, segunda fase, nível 2, permite separar os dois momentos. Reunimos os itens em uma pergunta e traduzimos as declarações das participantes em restrições diretas.

Há nove figuras. Cada um dos três formatos — estrela, círculo e triângulo — aparece em preto, cinza e branco. Ana, Bia e Carla escolheram uma figura cada uma, sem repetir formato nem cor.

| Pessoa | O que sabemos do formato | O que sabemos da cor |
|---|---|---|
| Ana | Estrela | Diferente de preto |
| Bia | Diferente de triângulo | Cinza |
| Carla | Diferente de círculo | Diferente de branco |

Qual escolha coube a cada uma? Experimente decidir primeiro o que cabe a Bia sem tentar completar as três escolhas ao mesmo tempo.

Bia não escolheu o triângulo e Ana já ocupou a estrela. Resta o círculo. Assim o triângulo fica para Carla. Quanto às cores, Ana não escolheu preto e o cinza já pertence a Bia. Logo Ana escolheu branco e Carla ficou com preto.

Se houver solução, terá de ser esta. Mas repare que ainda nem usamos a informação de que Carla não escolheu um círculo. O que aconteceria se o dado fosse que ela **escolheu** um círculo? Os passos de eliminação continuariam forçando um triângulo para Carla e, dessa vez, nenhuma solução seria possível.

Voltemos aos dados reais. A estrela branca satisfaz as duas condições de Ana, o círculo cinza atende às de Bia e o triângulo preto atende às de Carla. Os três formatos são distintos e as três cores também. A conferência estabelece existência. As escolhas forçadas já haviam estabelecido unicidade. Juntas, essas razões respondem à pergunta.

Nas provas que acabamos de construir, soubemos aproveitar o que estava à vista. Em outras ocasiões, a hipótese descreve uma propriedade do resultado de uma operação, e gostaríamos de recuperar algo sobre o objeto de partida. É aí que uma mudança de direção pode economizar uma busca difícil.


## Parte III — Demonstrações indiretas

### Quando a negação fornece uma representação melhor

Se o quadrado de um inteiro é par, o próprio inteiro é par?

Tomemos um inteiro $n$. Saber que $n^2$ é par nos dá $n^2=2h$ para algum inteiro $h$. Gostaríamos de escrever $n=2k$ com $k$ inteiro. O fator 2 está visível no quadrado. Como saber se já estava presente no número que multiplicamos por si mesmo?

O lema do produto par, usado na Parte II, permite ir de um fator par ao produto par. Usá-lo ao contrário exigiria outra justificativa. Podemos procurar essa justificativa investigando o que aconteceria se $n$ não fosse par. A pergunta mudou de qualidade. Antes tínhamos uma representação para $n^2$ e queríamos uma para $n$. Agora temos uma representação para $n$ e podemos calcular o quadrado.

Chamemos de $P$ a afirmação “$n^2$ é par” e de $Q$ a afirmação “$n$ é par”. Tanto $P\to Q$ quanto $\neg Q\to\neg P$ falham precisamente quando $P$ é verdadeira e $Q$ é falsa. Essa equivalência, estabelecida em 1.1, permite provar a **contrapositiva** no mesmo domínio.

Se $n$ não é par, é ímpar. Escrevemos $n=2k+1$ com $k$ inteiro. Para multiplicar por $2k+1$, podemos multiplicar por $2k$ e somar uma cópia do próprio fator. Aplicando a distributividade duas vezes, obtemos

$$
\begin{aligned}
n^2&=(2k+1)(2k+1)\\
   &=(2k+1)\cdot 2k+(2k+1)\cdot1\\
   &=4k^2+2k+2k+1\\
   &=2(2k^2+2k)+1.
\end{aligned}
$$

O número dentro dos parênteses na última linha é inteiro. Portanto $n^2$ é ímpar. Ficou excluída a possibilidade de um inteiro ímpar ter quadrado par. Isso demonstra a condicional original.

Neste problema há uma armadilha especial. A recíproca também é verdadeira. Um inteiro par tem quadrado par pelo lema do produto. Seria fácil demonstrar uma afirmação correta e encerrar a prova com a pergunta inicial ainda em aberto.

| Escrita | O que ela exige para o inteiro em exame |
|---|---|
| Original $P\to Q$ | Se o quadrado é par, o número é par |
| Contrapositiva $\neg Q\to\neg P$ | Se o número é ímpar, o quadrado é ímpar |
| Recíproca $Q\to P$ | Se o número é par, o quadrado é par |
| Inversa $\neg P\to\neg Q$ | Se o quadrado é ímpar, o número é ímpar |
| Negação $P\land\neg Q$ | O quadrado é par e o número é ímpar |

A tabela se refere a $n$ fixado. Para negar a afirmação geral precisaríamos acrescentar que **existe** um inteiro na situação da última linha. Para provar a caracterização completa, reunimos dois argumentos distintos, o do quadrado ímpar e o do fator par.

### Uma segunda prova que explica outra coisa

Há uma maneira de evitar a expansão do quadrado. Sabemos que $n^2+n$ é par, pelo resultado sobre consecutivos. O que isso diz sobre $n$ quando $n^2$ é par?

A soma $n^2+n$ e a parcela conhecida $n^2$ são ambas pares. Escrevendo-as como $2u$ e $2v$, obtemos

$$
n=(n^2+n)-n^2=2u-2v=2(u-v).
$$

Como $u-v$ é inteiro, $n$ é par. Esta é uma prova direta da mesma afirmação. O quadrado que parecia difícil de desfazer desapareceu numa subtração.

A prova por contraposição funciona assim que dispomos da classificação dos inteiros e da distributividade. A prova direta ganha brevidade por reutilizar um resultado mais rico. Ela revela uma relação aproveitável em outros problemas. Se conhecemos a paridade de uma soma e de uma das parcelas, vale investigar a parcela restante pela diferença. Para comparar o custo das duas provas, precisamos contar também o que foi demonstrado antes. Se tivéssemos justificado o resultado sobre consecutivos por meio do próprio teorema do quadrado que agora queremos provar, o atalho fecharia um círculo.

### Admitir por um instante aquilo que se quer excluir

Em uma fileira de cartões numerados, os valores aumentam estritamente da esquerda para a direita. Alguém afirma que dois cartões da fileira podem ter o mesmo número. Para testar a proposta, podemos tentar realizá-la. Se houver dois cartões distintos com o mesmo valor, um estará à esquerda do outro. O primeiro deverá ter valor estritamente menor que o segundo. Por hipótese, os valores são iguais. Chegamos a duas exigências incompatíveis sobre a mesma dupla.

A **demonstração por contradição** usa essa incompatibilidade para encerrar uma suposição. Sob as hipóteses mantidas do problema, queremos provar $A$. Admitimos temporariamente $\neg A$. Se por inferências válidas chegamos a uma afirmação $R$ e também a $\neg R$, nenhuma situação que respeite as hipóteses pode satisfazer $\neg A$. No regime clássico, excluir $\neg A$ estabelece $A$ sob aquelas hipóteses.

É importante saber o que se mantém ao sair do argumento. No exemplo, os dois cartões com valores iguais foram introduzidos por uma suposição que acabamos de excluir. Não podemos voltar a falar deles como se a fileira realmente contivesse a dupla. Conservamos a conclusão de que, sob a ordem estrita dada, os valores são todos distintos.

Para demonstrar uma condicional por contradição, o que se admite é a sua violação inteira,

$$
\neg(P\to Q)\equiv P\land\neg Q.
$$

Na contraposição, partimos de $\neg Q$ e temos a incumbência de obter $\neg P$. Na contradição, dispomos temporariamente de $P$ e de $\neg Q$ e buscamos uma incompatibilidade. Às vezes os cálculos coincidem quase por completo. No exemplo do quadrado, podemos admitir que $n^2$ seja par e $n$ ímpar. O cálculo do quadrado de um ímpar dá $n^2$ ímpar, em conflito com a primeira suposição. A contraposição usou a mesma conta para obter uma propriedade de todo quadrado de ímpar. A apresentação por contradição pôs em primeiro plano a impossibilidade de uma combinação.

### Um resultado de existência obtido pela ausência de saída

Considere uma lista finita de inteiros com pelo menos dois termos. A primeira entrada é menor que a última. Sem conhecer as intermediárias, podemos garantir que em algum lugar um termo é estritamente menor que o termo imediatamente seguinte?

A lista $(2,1,1,7,4)$ mostra que o aumento pode ficar cercado por descidas e empates. Em $(2,4,4,4,4)$ ele ocorre logo no início. Por que a comparação dada entre os extremos bastaria para garantir um aumento, mesmo quando não podemos localizá-lo?

Escrevamos $a_1,a_2,\ldots,a_N$ para os termos em ordem. O índice indica a posição. A hipótese é $a_1<a_N$, com $N\ge2$. O objetivo é

$$
\exists i\in\{1,\ldots,N-1\}\,(a_i<a_{i+1}).
$$

A última posição possível para começar uma comparação é $N-1$, pois ainda precisamos da entrada seguinte. A negação do objetivo reúne todas as comparações de que necessitamos,

$$
\forall i\in\{1,\ldots,N-1\}\,(a_i\ge a_{i+1}).
$$

Admitamos essa negação. Lendo as comparações consecutivamente, temos

$$
a_1\ge a_2\ge\cdots\ge a_N.
$$

A ordem é transitiva. Se o primeiro valor é pelo menos o segundo e o segundo é pelo menos o terceiro, o primeiro é pelo menos o terceiro. Na cadeia finita, podemos eliminar assim cada comparação intermediária até obter $a_1\ge a_N$. Quando $N=2$, essa já era a única comparação. O resultado contradiz $a_1<a_N$. Logo existe um aumento entre vizinhos.

O ganho foi poder usar **todas** as consequências da ausência de um aumento. Nenhuma candidata à posição do aumento foi escolhida na prova. E a cadeia decrescente em sentido amplo, que permitia empates, deixa de estar disponível quando encerramos a suposição.

Experimente ler F como 0 e V como 1. Numa lista que começa em F e termina em V, um aumento entre vizinhos só pode ser a passagem de F para V. O argumento que acabamos de construir explica também esse caso lógico. A comparação com os extremos basta por causa da transitividade. A recíproca merece cuidado. Saber apenas que $a_1\ge a_N$ não exclui aumentos internos, como se vê em $(5,8,3)$.

### Uma contradição que só aparece ao fechar a volta

Disponha cinco cartões em círculo. Cada cartão mostra uma entre duas cores, azul ou branca. O último está ao lado do primeiro. Queremos provar que há dois vizinhos da mesma cor. Se os cartões estivessem em linha, bastaria alternar as cores para escapar à conclusão. Que papel desempenha a ligação entre as pontas?

Admitamos que **nenhum** par de vizinhos tenha a mesma cor. Escolha qualquer cartão como primeiro e chame sua cor de $A$. Chame a outra de $B$. Assim evitamos supor uma cor específica para o início. Como só há duas cores, a suposição determina a cor de cada novo cartão.

| Posição na volta | 1 | 2 | 3 | 4 | 5 | Retorno a 1 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Cor exigida pela alternância | $A$ | $B$ | $A$ | $B$ | $A$ | $B$ |

A última coluna não representa um sexto cartão. Ela registra o que o quinto exige do primeiro. A mesma posição teria de ter cor $A$ e cor $B$, que são distintas. A suposição de que todos os pares vizinhos diferem é impossível. Portanto algum par vizinho tem a mesma cor.

Seria um erro concluir que o par procurado é sempre o quinto com o primeiro. A igualdade entre essas duas cores foi deduzida sob a suposição de alternância nos quatro primeiros encontros. Por exemplo, a disposição azul, azul, branca, azul, branca tem a repetição entre o primeiro e o segundo e nenhuma entre o último e o primeiro. O conflito derrubou uma suposição global. As cores provisórias da tabela não se tornaram dados da configuração real.

### Quando a própria suposição produz o objeto que a desmente

Em 1.1, para contestar a existência de um maior inteiro positivo, tomamos um candidato $y$ qualquer e construímos $y+1$. Agora vamos mudar a situação de modo que esse recurso deixe de resolver a questão.

Suponha que se pretenda escrever numa lista finita, não vazia, **todos** os inteiros positivos que aparecem como soma de dois inteiros positivos iguais. A lista precisa conter 2, 4, 6 e assim por diante. Somar 1 ao maior termo produziria um número maior, mas ele poderia ficar legitimamente fora da lista. Precisamos criar um termo maior que continue satisfazendo a condição de entrada.

Queremos provar que nenhuma lista finita dessa espécie é completa. Admitamos que exista uma lista completa. Podemos escolher seu maior termo $M$. Para encontrá-lo, guardamos o primeiro, comparamos com o segundo e conservamos o maior dos dois. Em cada comparação, um valor descartado é menor ou igual ao conservado, que dali em diante só pode aumentar ou permanecer igual. Terminada a lista, nenhum valor supera o que ficou.

Como $M$ pertence à lista, $M=u+u$ para algum inteiro positivo $u$. Então

$$
(u+1)+(u+1)=M+2.
$$

O novo número satisfaz a regra de entrada. Pela suposta completude, pertence à lista. Pela escolha do maior termo, $M+2\le M$. Pela ordem dos inteiros, $M+2>M$. A incompatibilidade exclui a existência da lista completa.

O maior termo foi extraído de uma lista hipotética. A prova não deixou como resultado um maior número da forma $u+u$. O que ela nos deu, além da impossibilidade, foi um modo de encontrar uma omissão em qualquer tentativa finita de listar apenas esses números. A demonstração pode ser reorganizada diretamente como essa construção.

A escolha do método depende do recurso que procuramos. Uma hipótese que já fornece uma representação convida à prova direta. Uma conclusão cuja negação fornece a representação pode favorecer a contraposição. Uma existência difícil de localizar pode ser alcançada excluindo a ausência de todos os candidatos. Quando há comportamentos distintos, a divisão em casos pode participar de qualquer um desses caminhos. Para decidir entre eles, vale examinar qual informação cada tentativa realmente produziu e o que ainda falta para concluir.


## Parte IV — Refutação, reconstrução e investigação matemática

### Onde uma objeção acerta

Considere a afirmação de que todo inteiro positivo cujo dobro é maior que 10 é maior que 6. A primeira pergunta de quem procura refutá-la é o que teria de apresentar. A negação de uma universal condicional, com o domínio conservado, é

$$
\neg\bigl(\forall x\,(P(x)\to Q(x))\bigr)
\equiv
\exists x\,\bigl(P(x)\land\neg Q(x)\bigr).
$$

O mesmo objeto precisa entrar no domínio, atender à hipótese e violar a conclusão. O número 4 é um não exemplo de inteiro com dobro maior que 10. Ele falha na hipótese e nada decide contra a regra. Uma quantidade como cinco e meio até satisfaria as duas desigualdades procuradas, mas está fora do domínio inteiro. O número 6 resolve as três exigências. É inteiro positivo, seu dobro é 12 e ele não é maior que 6.

A falha está na fronteira. Se $2x>10$, então $x>5$, pois $x\le5$ daria $2x\le10$. Para inteiros, isso garante $x\ge6$. A afirmação corrigida inclui precisamente o valor que a primeira perdeu. Podemos até demonstrar a volta, pois $x\ge6$ implica $2x\ge12>10$. Encontramos uma caracterização ao investigar um enunciado falso.

**Refutar uma afirmação é estabelecer sua negação.** Se a afirmação é existencial, a tarefa muda de tamanho. Para refutar “existe um inteiro positivo cujo dobro é 11”, experimentar 5 e obter 10 deixa todos os outros candidatos em aberto. A experiência se torna decisiva quando percebemos que qualquer inteiro ou é no máximo 5, caso em que o dobro não supera 10, ou é pelo menos 6, caso em que o dobro alcança no mínimo 12. A cobertura dos dois casos exclui todas as testemunhas.

Quando há escolhas alternadas, o alcance da objeção importa ainda mais. Alguém propõe que, para cada inteiro positivo $x$, existe um inteiro positivo $y$ com $x+y=10$. A dupla $(7,2)$ fracassa, mas $(7,3)$ salva essa primeira escolha. A refutação precisa de um $x$ que derrote todos os $y$. Tome $x=10$. Para qualquer $y$ positivo, $10+y>10$. Se a promessa fosse, em vez disso, dar um único $y$ que servisse a todo $x$, seria permitido construir uma objeção diferente para cada $y$ anunciado. A ordem das escolhas indica de que liberdade dispõe quem contesta.

### Quando a conclusão sobrevive à queda da prova

> O número 8 é múltiplo de 4 e é par. Logo, todo múltiplo de 4 é par.

O primeiro fato está correto. A passagem para todos os múltiplos usa uma escolha particular sem explicar o que ela tem em comum com as demais. Podemos ver a insuficiência da forma substituindo “é par” por “é maior que 6”. O início continua verdadeiro para 8, mas agora a conclusão universal falha para 4. Essa troca denuncia a generalização indevida. Não fornece um múltiplo de 4 que deixe de ser par.

Para reparar o argumento inicial, mantenha a conclusão e troque a razão. Se $n$ é um múltiplo de 4 arbitrário, há um inteiro $k$ tal que $n=4k$. Então $n=2(2k)$, com $2k$ inteiro. Isso basta. No problema do dobro maior que 10, a situação era outra. Nenhum aperfeiçoamento da prova poderia salvar a conclusão estrita diante de $x=6$. Ali alteramos o enunciado e demonstramos um resultado novo.

Uma tentativa também pode parar sem ter dado nenhum passo falso. Se sabemos que $n^2=2h$ e escrevemos $n\cdot n=2h$, a passagem está correta. Ainda não extraímos dela a paridade de $n$. Antes de encontrar outra via, poderíamos estar sem saber se a conjectura era verdadeira. A inconclusão descreve o nosso trabalho até aquele momento. A afirmação, sob a interpretação fixada, continua tendo um dos dois valores lógicos.

Há, portanto, duas perguntas a fazer diante de uma suposta prova. **A conclusão está estabelecida pelas razões apresentadas? O que sabemos sobre a própria conclusão?** Uma prova suficiente resolve ambas. Um passo ilegítimo resolve a primeira negativamente e pode deixar a segunda intacta.

### Localizar a primeira passagem sem justificativa

É fácil desconfiar de uma conta quando o resultado é $2=1$. A dificuldade é localizar em que ponto se perdeu o direito de continuar. Tome $a=b=1$. Como $a-b=0$, temos a igualdade verdadeira

$$
2(a-b)=1(a-b).
$$

Cancelando o fator comum, obteríamos $2=1$. O problema começa exatamente no cancelamento. Multiplicar por zero apaga a diferença entre quaisquer dois números. Saber que os produtos coincidem já não permite recuperar a igualdade dos fatores.

Para inteiros, por que é lícito cancelar um fator $c\ne0$ em $cu=cv$? Se $c$ é positivo e $u<v$, somar $c$ cópias de cada lado da comparação dá $cu<cv$. O caso $v<u$ dá a desigualdade contrária. A igualdade dos produtos obriga, pois, $u=v$. Se $c$ é negativo, tomar os opostos dos produtos dá $(-c)u=(-c)v$, agora com fator positivo. O caso $c=0$ é justamente aquele em que o argumento deixa de funcionar. Acrescentar $a\ne b$ ao exemplo inicial destruiria a escolha $a=b=1$. Uma condição de aplicação precisa ser satisfeita pelos dados efetivos.

O mesmo risco surge quando uma transformação legítima é lida ao contrário. De $u=v$ segue $u^2=v^2$. Já de $u^2=v^2$ não podemos concluir $u=v$ nos inteiros. Os números 3 e $-3$ dão o mesmo quadrado. Elevar os dois lados ao quadrado preservou uma consequência e perdeu a distinção entre sinais. Ao reconstruir um raciocínio de trás para a frente, é preciso verificar cada volta.

O erro pode estar escondido até em uma sequência de inferências localmente corretas. Imagine que, para justificar que a soma de dois ímpares é par, alguém afirme que ela é o dobro de um inteiro. Perguntado sobre a existência desse inteiro, responde que ele existe porque a soma é par. A definição permite as duas passagens. O argumento é **circular** porque a única razão apresentada para o passo de que precisamos já pressupõe o resultado. Na prova da Parte II, a expressão $k+m+1$ rompeu o círculo ao produzir o inteiro a partir dos dados.

Outro erro de dependência aparece quando mudamos de testemunha sem perceber. Numa lista há um número maior que 10 e há um número menor que 5. Pode-se concluir que há um número da lista com as duas propriedades? A lista $(12,3)$ satisfaz as duas existenciais e nenhum inteiro satisfaz a conjunção. Escrever $u$ para o primeiro testemunho e reutilizar $u$ para o segundo introduz uma igualdade que os dados não forneceram.

A conclusão pode até ser possível e continuar sem garantia. Se uma lista tem um número par e um número maior que 10, talvez tenha um par maior que 10. A lista $(2,11)$ mostra que a conclusão pode falhar e $(2,12)$ mostra que pode valer. São duas objeções diferentes. A primeira lista refuta a garantia. A segunda impede transformar a ausência de garantia numa afirmação de impossibilidade.

### O que um contraexemplo ensina a procurar

Voltemos aos cartões centrais, agora com números escritos nas faces. Considere a conjectura de que, numa fileira de comprimento ímpar com valores estritamente crescentes, o número central é a média dos dois extremos. A média de dois números é a metade de sua soma. Para evitar qualquer questão sobre metades, podemos testar se o dobro do valor central é igual à soma dos extremos.

As fileiras $(1,2,3)$, $(2,5,8)$ e $(1,3,5,7,9)$ favorecem a conjectura. Uma tentativa de prova parece aproveitar o que já demonstramos.

> À esquerda e à direita do centro há o mesmo número de passos até as pontas. Portanto, o valor aumenta tanto da ponta esquerda ao centro quanto do centro à ponta direita.

O número de passos está justificado. A igualdade entre os aumentos precisa de exame. Conserve as três posições de $(1,2,3)$ e troque apenas o último valor por 5. Ainda há um passo de cada lado, mas o primeiro aumento vale 1 e o segundo vale 3. Como $2\cdot2\ne1+5$, a conjectura caiu junto com a passagem que pretendia sustentá-la.

O que os exemplos favoráveis faziam parecer inevitável? Neles, cada passo acrescentava sempre a mesma quantidade. Acrescentemos essa hipótese e vejamos se ela resolve o problema. Se há $k$ passos de cada lado e cada um acrescenta $h$, o aumento de cada lado é $kh$. Denotando os valores esquerdo, central e direito por $L,C,R$, temos

$$
C-L=kh=R-C.
$$

Somando $L+C$ aos dois lados de $C-L=R-C$, obtemos $2C=L+R$. A conjectura revista está demonstrada, inclusive quando há somente um cartão, pois então $L=C=R$.

A prova acabou por sugerir outra pergunta. Em que ponto usamos que **cada** passo tem o mesmo tamanho? Só para garantir a igualdade dos aumentos **totais**. Poderíamos conservar essa igualdade e dispensar a regularidade dos passos?

| Valores na fileira | Aumentos até o centro | Aumentos depois do centro |
|---|---|---|
| $1,2,5,7,9$ | $1+3=4$ | $2+2=4$ |
| $1,2,5,7,10$ | $1+3=4$ | $2+3=5$ |

Na primeira linha, o centro é a média dos extremos apesar da variação dos passos. Na segunda, manter o centro e alterar a última distância destrói a propriedade. Podemos agora provar um critério exato. A soma dos aumentos até o centro é $C-L$, pois cada valor intermediário aparece uma vez somando e uma vez subtraindo. Do centro à direita obtemos $R-C$ pelo mesmo cancelamento de parcelas. A igualdade desses dois totais equivale a $2C=L+R$, já que podemos adicionar ou subtrair $L+C$ reversivelmente.

Podemos até produzir novas fileiras sem adivinhar os valores intermediários. Parta de 10 e reserve um aumento total de 6 para cada lado do centro. À esquerda, distribua-o em passos de 1, 2 e 3. À direita, em passos de 4, 1 e 1. Obtemos $(10,11,13,16,20,21,22)$. Antes de calcular a média, já sabemos por que ela será 16. A condição que serviu para conferir uma fileira passou a servir para fabricar outras.

O primeiro contraexemplo atingiu o enunciado original. O novo exemplo atingiu uma possível exigência excessiva, a de que os passos constantes fossem indispensáveis. Entre os dois, a análise da prova deixou à vista uma condição suficiente mais forte do que o necessário e permitiu substituí-la por uma caracterização. O próximo problema exige descobrir uma condição sem saber de antemão sequer qual quantidade vale a pena acompanhar.

### Investigação integradora — O jogo das duas fichas

Uma fileira tem $N$ fichas, com $N$ inteiro positivo. Cada ficha mostra uma face clara ou escura. Em cada movimento escolhemos exatamente duas fichas distintas, em quaisquer posições, e viramos ambas. Uma ficha pode voltar a ser usada em movimentos posteriores. Podemos fazer qualquer sequência finita de movimentos, inclusive nenhum. O primeiro objetivo é deixar todas as fichas claras.

Escrevamos **C** para clara e **E** para escura. As posições são numeradas da esquerda para a direita e permanecem fixas. Comece por estas duas fileiras.

| Fileira | 1 | 2 | 3 | 4 | 5 |
|---|:---:|:---:|:---:|:---:|:---:|
| A | E | C | E | E | E |
| B | E | C | E | C | E |

Em A, virar as posições 1 e 3 deixa apenas as duas últimas escuras. Podemos terminar na jogada seguinte. Em B, o mesmo início deixa escura apenas a posição 5. O que faria agora? Se virar a quinta ficha junto com uma clara, a escuridão parecerá mudar de lugar. Ainda há a opção de virar duas claras. Talvez seja preciso piorar a situação antes de resolvê-la.

Experimentemos essa ideia. A coluna da esquerda indica as posições viradas para chegar à linha em questão.

| Movimento em B | 1 | 2 | 3 | 4 | 5 | Escuras |
|---|:---:|:---:|:---:|:---:|:---:|---:|
| Início | E | C | E | C | E | 3 |
| 1 e 3 | C | C | C | C | E | 1 |
| 2 e 4 | C | E | C | E | E | 3 |
| 2 e 5 | C | C | C | E | C | 1 |
| 1 e 4 | E | C | C | C | C | 1 |

A última configuração é diferente de todas as anteriores. Se acompanhássemos apenas a posição da ficha escura, poderíamos continuar tentando por bastante tempo. Na última coluna, porém, a variedade é pequena. A quantidade passou de 3 a 1 e voltou a 3. Em algum momento ela poderia passar de 1 a 0? E se fizéssemos uma sequência muito mais longa?

#### O que uma jogada pode mudar

Seja $m$ a quantidade inicial de fichas escuras, com $0\le m\le N$. Durante a partida, essa quantidade pode mudar. Para descobrir como, basta olhar para as duas fichas escolhidas, pois todas as demais conservam suas faces.

| Antes | Depois | Alteração na quantidade de escuras |
|---|---|---:|
| Duas escuras | Duas claras | $-2$ |
| Uma clara e uma escura | Uma escura e uma clara | $0$ |
| Duas claras | Duas escuras | $+2$ |

A tabela cobre os casos porque o par escolhido tem zero, uma ou duas escuras. A ordem dentro do par não altera a contagem. Pode haver linhas inaplicáveis a uma configuração concreta. Quando só resta uma escura, por exemplo, a primeira linha está indisponível.

Em qualquer movimento, a alteração é par. Eis algo que a partida preserva apesar de todos os deslocamentos aparentes. A quantidade de escuras pode variar, mas sua **paridade** permanece. Chamamos de **invariante** uma propriedade ou quantidade que se conserva sob os movimentos permitidos.

Há uma passagem a justificar entre o exame de uma jogada e a afirmação sobre partidas inteiras. Considere qualquer sequência finita. Chame de $a$ o número de jogadas que diminuíram a contagem em dois e de $b$ o número das que a aumentaram em dois. As demais contribuíram com zero. Somar todas as alterações dá a quantidade final

$$
m-2a+2b=m+2(b-a).
$$

Essa conta inclui cada mudança uma vez, mesmo quando a mesma ficha foi virada muitas vezes. Se $m=2k$, o resultado é $2(k+b-a)$. Se $m=2k+1$, o resultado é $2(k+b-a)+1$. Assim, a paridade atravessa a sequência inteira. A ordem das jogadas pode importar para saber quais pares ainda têm duas escuras, mas não altera essa soma das variações já realizadas.

Agora podemos encerrar a partida B sem procurar outras tentativas. Uma solução levaria de 3 escuras, quantidade ímpar, a zero escuras, quantidade par. Isso contradiz a conservação que acabamos de provar.

#### O que a impossibilidade ainda deixa em aberto

O alvo de qualquer partida bem-sucedida tem zero fichas escuras. Logo, para haver solução, é **necessário** que $m$ seja par. Imagine que interrompêssemos aqui e disséssemos que todas as partidas com $m$ par podem ser vencidas. Estaríamos afirmando que, sempre que a obstrução desaparece, surge um caminho. Até agora não construímos tal caminho.

Suponha então $m=2k$. Leia a fileira da esquerda para a direita e anote apenas as posições inicialmente escuras. Junte a primeira posição anotada com a segunda, a terceira com a quarta e assim por diante. Há exatamente $k$ pares completos, sem sobra. Em cada par as posições são distintas e nenhuma posição está em dois pares.

Vire cada par uma vez. Quando chega a vez de um par, nenhuma de suas fichas foi tocada pelos pares anteriores. Ambas continuam escuras e passam a claras. Nenhuma voltará a ser tocada. As posições inicialmente claras ficaram fora da lista. Ao final, todas as fichas estão claras. A construção utiliza o direito de escolher posições quaisquer, mesmo distantes na fileira.

Se $m=0$, a lista de posições é vazia. A construção manda fazer zero movimentos, o que as regras permitem. Se $N=1$, não existe par de posições distintas. Uma ficha clara já está no alvo e uma ficha escura fica para sempre escura. Também nesse extremo o critério se mantém.

As duas direções estão agora justificadas.

$$
\text{É possível clarear a fileira}
\quad\Longleftrightarrow\quad
m\text{ é par}.
$$

A necessidade veio de uma propriedade comum a todos os caminhos. A suficiência veio da descrição de um caminho para cada início admissível. O argumento de impossibilidade podia ignorar quais posições eram escolhidas. O de construção precisou da liberdade de escolhê-las.

Vale comparar a descoberta com uma transformação em que coisa alguma parece ficar parada. Numa versão reduzida de um problema de Fomin, Genkin e Itenberg, escrevemos $2,4,7,9$ num quadro. A cada passo apagamos dois números $u,v$ e escrevemos $u+v-1$. O último número depende das escolhas?

Se juntarmos 2 e 4, ficam $5,7,9$. Se juntarmos 7 e 9, ficam $2,4,15$. São listas diferentes, mas ambas têm soma 21 e três termos. Em qualquer passo a soma diminui uma unidade, pois saem $u+v$ e entra $u+v-1$. A quantidade de termos também diminui uma unidade. Logo a diferença entre a soma e a quantidade de termos permanece igual a $22-4=18$. Quando sobra um número, a diferença entre ele e 1 é 18. O número é 19. Sempre podemos prosseguir enquanto houver pelo menos dois termos, e três passos bastam para chegar a um só.

Nas fichas, as mudanças tinham em comum ser pares. No quadro, duas quantidades sofriam a mesma mudança. Em ambos os problemas descobrimos o que se conserva examinando primeiro o que varia. Há, porém, uma diferença decisiva para quem deseja a solução mais curta. No quadro, cada passo elimina exatamente um termo. Nas fichas, certas jogadas podem até nos afastar do alvo.

#### O menor número de movimentos

Com $m$ par, já temos uma solução em $m/2$ movimentos. Encontrar essa sequência estabelece que o menor custo possível é **no máximo** $m/2$. Para decidir se há uma solução melhor, precisamos de uma afirmação sobre todas as sequências que terminam no alvo.

Uma jogada pode reduzir a quantidade de escuras em no máximo dois. Em $t$ jogadas, a redução total não pode ultrapassar $2t$. Essa conta continua válida se algumas jogadas aumentarem a quantidade de escuras, pois nesse caso elas contam negativamente para a redução. Para chegar de $m$ a zero, precisamos reduzir exatamente $m$. Portanto,

$$
m\le 2t,\qquad t\ge\frac{m}{2}.
$$

A desigualdade é um **limite inferior** para o custo de qualquer solução. Nossa construção atinge o limite. Para $m$ par, portanto,

$$
\boxed{\text{Mínimo de movimentos}=\frac{m}{2}}.
$$

Se $m$ é ímpar, não há solução cujo custo se possa minimizar. Arredondar $m/2$ para cima não corrige essa ausência.

A prova permite dizer algo além do valor ótimo. Se uma única jogada reduzir menos que dois, nem mesmo a redução máxima em todas as outras permitirá atingir $2t$ de redução total. Logo toda solução com exatamente $m/2$ movimentos vira duas escuras a cada passo. Reciprocamente, qualquer solução que só faça isso usa exatamente $m/2$ movimentos. A investigação do custo acabou caracterizando também o comportamento das soluções ótimas.

#### Quando o alvo tem fichas escuras

Agora podemos escolher a configuração final. Ela tem as mesmas $N$ posições da inicial, mas algumas precisam terminar escuras. Considere este exemplo.

| Configuração | 1 | 2 | 3 | 4 | 5 | 6 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Inicial | E | C | E | C | C | E |
| Alvo | C | E | E | E | C | C |
| Situação inicial | difere | difere | coincide | difere | coincide | difere |

Ambas as fileiras têm três escuras. A diferença entre os totais é zero, mas ainda há trabalho. Em particular, clarear a posição 3, que já está correta, seria criar um problema. O que deveria ocupar agora o lugar da quantidade de escuras?

Fixe a configuração final. Para vencer, cada posição deve concordar com ela. Chamemos de $d$ o número de posições em que a configuração inicial **discorda** do alvo. No quadro, $d=4$. Virando 1 e 2, acertamos essas duas posições. Virando 4 e 6, completamos o alvo. Nos dois movimentos viramos uma clara e uma escura. A quantidade de escuras nunca mudou e, ainda assim, progredimos.

O mecanismo é local. Em uma posição que já coincide com o alvo, virar a ficha produz a outra face e cria uma discordância. Em uma posição que difere do alvo, só há uma outra face possível, precisamente a desejada. Virar essa ficha elimina a discordância. Essa inversão depende de haver exatamente duas faces.

Uma jogada sobre duas posições discordantes reduz a contagem em dois. Sobre duas concordantes, aumenta em dois. Sobre uma posição de cada tipo, mantém a contagem. Por isso, em qualquer sequência finita, a variação total é uma soma de alterações pares, novamente da forma $2(b-a)$, agora contando aumentos e reduções das discordâncias. Chegar a zero exige que $d$ seja par.

Se $d$ é par, agrupe as posições inicialmente discordantes em pares sem repetição de posição e vire cada par uma vez. Cada erro é corrigido uma vez e cada acerto inicial é preservado. A construção alcança a configuração desejada em $d/2$ movimentos. Qualquer solução de $t$ movimentos precisa eliminar $d$ discordâncias, e nenhuma jogada elimina mais de duas. Logo $d\le2t$. Temos a caracterização e o custo ótimo.

| Distância inicial ao alvo, medida pelas discordâncias | Resultado |
|---|---|
| $d=0$ | O início já é o alvo. Mínimo zero. |
| $d$ positivo e par | A transformação é possível. Mínimo $d/2$. |
| $d$ ímpar | A transformação é impossível. |

Para uma ficha só, as duas configurações possíveis ou coincidem ou diferem na única posição. A ausência de movimentos produz exatamente os dois veredictos da tabela. Quando o alvo é todo claro, as posições discordantes são justamente as fichas escuras. Recuperamos o primeiro jogo como caso particular.

A mudança decisiva foi descobrir o que contar. Uma ficha escura podia ser um erro ou um acerto. Ao comparar cada posição com o objetivo, voltamos a ter duas situações que se invertem a cada virada. Foi essa relação, antes escondida pela cor do alvo, que permitiu transportar a demonstração inteira.

No começo do Tópico, a palavra *portanto* escondia uma passagem que três afirmações verdadeiras não conseguiam justificar. No jogo, vimos a mesma dificuldade reaparecer em lugares menos óbvios. Conservar a paridade dá uma condição necessária. Exibir uma sequência dá um custo atingível. Para dizer “se e somente se”, faltava a construção. Para dizer “mínimo”, faltava o limite inferior. Em cada passagem, a pergunta produtiva foi a mesma. **Que possibilidade ainda não foi excluída pelas razões que já tenho?**

No próximo Tópico, ao comparar duas coleções, poderemos perguntar se existe algum objeto que pertença a uma delas e escape à outra. A escolha de um objeto arbitrário, a procura de uma exceção e a necessidade de justificar as duas direções voltarão a trabalhar juntas.

## Referências e leituras

- Richard Hammack. *Book of Proof*, 3ª edição, versão 3.4. §2.11, “Logical Inference”, capítulos 4–7 e 9. Inferência, organização de provas, casos, vias indiretas, existência, unicidade e refutação.
- Kenneth H. Rosen. *Discrete Mathematics and Its Applications*, 8ª edição, §§1.6–1.8. Validade, métodos, erros e estratégias de prova. A falsa dedução de $2=1$ é uma versão reduzida do erro clássico de cancelamento discutido no §1.7.8, exemplo 16.
- George Pólya. *How to Solve It*, 2ª edição, parte III, “Working Backwards”. Busca de uma condição suficiente a partir do objetivo.
- George Pólya. *Mathematics and Plausible Reasoning*, vol. I, *Induction and Analogy in Mathematics*, prefácio, e vol. II, *Patterns of Plausible Inference*, cap. XII, p. 4. Diferença entre investigar uma consequência e demonstrar a conjectura de que ela decorre.
- Imre Lakatos. *Pruebas y refutaciones*, tradução espanhola de Carlos Solís, cap. 1, §3, “Crítica de la prueba mediante contraejemplos locales pero no globales”. Alcance de uma objeção e reconstrução da prova.
- Roger B. Nelsen. *Proofs Without Words: Exercises in Visual Thinking* (1993), introdução, em especial p. vi. Papel de uma disposição visual na descoberta de um argumento.
- Paul Zeitz. *The Art and Craft of Problem Solving*, 2ª edição, §3.4. Procura de invariantes em situações que se transformam.
- Dmitri Fomin, Sergey Genkin e Ilia Itenberg. *Mathematical Circles (Russian Experience)*, tradução de Mark Saul, cap. 12, “Invariants”, problema 3, p. 125. O exemplo do quadro conserva a operação e substitui a lista de 1 a 20 por quatro números para comparar as primeiras escolhas.
- OBMEP 2025, segunda fase, nível 2, questão 1, p. 2. A adaptação das nove figuras preserva as escolhas e restrições, reúne os três itens e acrescenta a análise de uma hipótese modificada.
