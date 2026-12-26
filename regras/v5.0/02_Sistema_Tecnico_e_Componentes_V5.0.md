# 02 · Sistema Técnico e Componentes V5.0

**Plano de Estudo Matemático · Especificação de implementação · Candidato experimental**

**Responsabilidade.** Descrever o suporte observável, seus limites e os contratos para evoluí-lo. Aplicam-se os critérios do [Documento 01](01_Diretrizes_Editoriais_V5.0.md). A geração oficial, a auditoria e a aprovação pertencem ao [Documento 03](03_Producao_e_Validacao_V5.0.md). Os nomes de classes abaixo identificam pontos de consulta, sem instalar dependências.

## 1. Mapa de evidências e responsabilidades

Referência de investigação em `AlanzitoGameplays/plano_estudo_matematico`, ramo padrão, marco de consulta `d9cc408781af`. As observações são de leitura estática, salvo indicação de página do PDF histórico. O marco situa a investigação e não fixa a versão de uma produção futura.

| Estado | Alcance |
|---|---|
| Consolidado como princípio ou prática | Fonte contínua, composição A4, identidade comum, paginação por dependência e inspeção do PDF. A recorrência do padrão não certifica toda implementação. |
| Existente | **B1** designa `ferramentas/base/Plano_Matematico_Base_V1.0.html` e o CSS homônimo. Há código disponível. O CSS se identifica como candidato. |
| Existente local | **L**, **C** e **N** designam os precedentes abaixo. Uma classe local exige o CSS correspondente. |
| Proposta de implementação | Base V2.0, extração do paginador, conversor, verificadores e sinal de prontidão. A produção pode começar com B1 e extensões delimitadas. |
| Em avaliação editorial | Tipografia, frequência de aberturas, aproveitamento da página e legibilidade das representações dependem de comparação no produto real. |

Precedentes sob `macroestrutura-1/`, sempre em pares HTML/CSS da mesma unidade:

- **L** — `topico-1.1-logica/bloco-05/`, argumentos e demonstração elementar.
- **C** — `topico-1.2-conjuntos/bloco-04/`, cardinalidade finita e contagem.
- **N1, N2, N3** — `topico-1.3-conjuntos-numericos-intervalos/`, respectivamente `bloco-01/`, `bloco-02/` e `bloco-03/`. N3 inclui o PDF candidato de Intervalos Reais.
- **Catálogo legado** — Documento 04 V1.0 em `regras/`, especialmente §§ 8–10 e 15. Serve para localizar funções e variantes anteriores. Sua classificação não garante que B1 contenha o estilo.

O Markdown conserva o texto e a organização autoral. LaTeX expressa a matemática de origem. HTML estabelece ordem, relações e destinos. MathML representa a estrutura da expressão. SVG codifica geometria e relações gráficas. CSS governa aspecto e métricas. JavaScript distribui unidades pelas folhas. O navegador imprime o DOM composto. O PDF é a edição estudada. Uma camada pode mudar de implementação sem adquirir autoridade sobre o conteúdo da anterior.

## 2. Contrato de instanciação e evolução

**Hoje.** B1 fornece esqueleto, exemplos substituíveis, referência relativa ao CSS e paginador embutido. A cópia de um modelo não cria vínculo automático com suas revisões. Em C e N1–N3, a comparação do trecho a partir de `<script>` até o fim, descontados espaços externos, encontrou o mesmo texto de B1. Os estilos locais variam. Isso favorece extrair o comportamento comum antes de redesenhá-lo.

**Para o primeiro ensaio.** Identificar revisão de B1, preservar os seletores e a geometria dos quais o script depende, substituir todos os exemplos e resolver os recursos relativamente à pasta de produção. Reaproveitar de N apenas o suporte necessário à matemática e aos componentes selecionados. Delimitar o CSS adicional por classe da edição ou do componente. Não copiar em cadeia um volume completo como nova base.

**V2.0 proposta.** Separar responsabilidades quando houver manutenção independente:

| Camada | Entrada e saída esperadas | Proteção contra regressão |
|---|---|---|
| Template e CSS comum | Metadados e fluxo semântico → capa, primitivas, folha e regras de impressão | Exemplo mínimo com abertura, corpo, rodapé e última folha |
| Componentes e extensões | Marcação funcional → estilo opcional, seguido de exceções locais delimitadas | Comparar instância comum, longa e sem modificador |
| Matemática e gráficos | Fonte e dados identificados → MathML e SVG estáticos, com vínculo à origem | Casos conhecidos, dados extremos e erro explícito para entrada sem suporte |
| Paginador | Fluxo medido com recursos prontos → páginas, destinos e diagnóstico | Comparar com B1 antes de mudar a política de quebra |
| Geração e testes | Edição resolvida e ambiente registrado → PDF e resultados verificáveis | Conferir tamanho, ordem, perdas e navegação no arquivo emitido |

Essas divisões podem coexistir em um arquivo. Extrair uma biblioteca só quando houver consumidores e testes. A primeira extração deve conservar o comportamento observável. Mudanças de tipografia ou de política de quebra entram em comparações separadas.

**Versão fechada.** Cada edição identifica revisão imutável da base e das extensões, recursos, fontes efetivas, versão do navegador, gerador e conversor se usado. Usar cópia resolvida preservada ou dependência fixada e recuperável. Um caminho relativo para um CSS compartilhado mutável é insuficiente. Alteração incompatível de marcação, medida ou API requer nova versão e migração deliberada. Preservar a versão anterior e permitir reconstrução sem buscar o “último” recurso da rede.

## 3. DOM, destinos e acessibilidade

B1 usa `html[lang="pt-BR"]`, UTF-8, título documental, `body.theme--math` e `main#document.document`. O elemento principal fornece `data-header-identity` e `data-footer-identity`. A capa `.page.page--cover` antecede `#source-content.source-content`. O paginador lê seções filhas diretas `.source-section` com `data-context`, processa seus **filhos elementos** e remove a fonte ao final.

Consequências para B1:

1. Colocar todo conteúdo útil em elementos processáveis. Texto solto entre filhos, conteúdo fora das seções e IDs presos apenas ao contêiner removido podem desaparecer. Um invólucro grande passa a ser uma única unidade.
2. Usar parágrafos e listas reais. Atribuir destinos estáveis aos elementos que chegam à página. Distinguir IDs de questão e resolução, por exemplo `q-34` e `r-34`, com remissões recíprocas quando adotadas. Esses nomes são uma convenção proposta. O número impresso continua necessário.
3. Usar títulos hierárquicos nas divisões navegáveis. B1 mostra `h1.outline-root` e `h2.part-title`. Manter texto contínuo e inequívoco, sem quebras artificiais ou rótulos ocultos concorrentes. Subtítulos puramente locais podem usar `.item-title`. Uma estrutura Markdown profunda não obriga a gerar dezenas de marcadores. Preservar a relação semântica dos itens por listas, agrupamentos rotulados ou títulos pertinentes.
4. Em tabelas, associar `th` a linhas e colunas por `scope` ou, quando necessário, `id` e `headers`. Em figuras, vincular descrição e legenda. Conferir idioma, ordem de leitura, foco dos links, contraste e informação independente de cor. A estrutura HTML não garante marcação acessível ou bookmarks corretos no PDF.

**Separação proposta.** A fronteira lógica identifica uma divisão. O contexto informa o cabeçalho. A quebra força nova folha. B1 reúne as três decisões em uma seção não vazia. Enquanto isso vigorar, representar mudanças menores dentro do fluxo por títulos internos. Se for implementado contexto variável, definir o cabeçalho pelo primeiro conteúdo substantivo da página, indicar a transição intermediária no corpo e atualizar a folha seguinte. Testar transição no meio, no fim e no início da página, inclusive após deslocar um título.

## 4. Geometria e identidade implementadas

A fonte de valores é o CSS B1, em `.theme--math`, primitivas, `.page`, `.page-content`, regras de impressão e estilos da unidade. Verificar a cascata efetiva antes de inferir medidas a partir dos tokens.

| Grupo | Referência B1 | Responsabilidade |
|---|---|---|
| Folha | 210 × 297 mm, preenchimento superior 12, direito 17, inferior 7 e esquerdo 20 mm | A grade reserva cabeçalho, conteúdo e rodapé. Os 173 mm horizontais internos não descontam recuos de componentes. A altura útil depende das linhas da grade e do preenchimento interno. |
| Cor | Primária #252B5E, secundária #3657A7, acento #6558A6, texto #252A33, papel #FBFCFE | Tokens de suporte, fundo suave, borda e texto secundário completam a hierarquia. Evitar valores locais repetidos. |
| Tipografia | Arial para títulos, Georgia para corpo, Cambria Math para matemática, com alternativas declaradas | Corpo de partida 9,55 pt e entrelinha 1,39. Família declarada não comprova fonte carregada. Verificar glifos e métricas. |
| Hierarquia e ritmo | Tokens de capa, Parte, seção, subtítulo, linha, raio e espaço | Aberturas, recuos e distâncias expressam dependência. Verificar o efeito acumulado de margens em grupos. |
| Saída | Tela com separação e sombra. Impressão elimina intervalos externos e sombra, controla quebra após folhas e trata a última página | Não aplicar uma segunda margem de impressão ou escala automática para acomodar excesso. |

Experimento editorial sugerido: comparar a referência com corpo de 10 pt mantendo a entrelinha relativa. Em seguida, se necessário, variar só a entrelinha. Comparar o mesmo trecho discursivo, uma página com frações e uma página de exercícios. Registrar leitura, colisões, quebras, número de folhas e fonte efetiva. Nenhum valor alternativo fica aprovado por esta especificação.

## 5. Matemática de autoria e de leitura

B1 oferece invólucros e exemplos textuais. N1–N3 acrescentam MathML nativo e atributos `data-tex`. Contagem estática de ocorrências no HTML consultado:

| Precedente | Aberturas de math | Atributos data-tex | Evidência adicional |
|---|---:|---:|---|
| N1 | 526 | 523 | 128 frações mfrac |
| N2 | 598 | 592 | 42 radicais msqrt e um msup |
| N3 | 750 | 750 | 17 SVG e cinco tabelas HTML |

Em N3, por exemplo, uma expressão em caixa pode ter data-tex em div.math-structural e um span.math-box entre esse ancestral e math. Verificar apenas o pai imediato produziria falsos alertas. A diferença exige localizar o invólucro e verificar se uma origem cobre mais de uma árvore. Nem diferença nem igualdade de contagens prova perda ou fidelidade. A página 3 do PDF candidato N3 mostra relações destacadas junto à prosa e uma tabela de quatro tipos de intervalo. Essa amostra não qualifica todas as expressões.

**Contrato para novas conversões.** Preservar o LaTeX exato de cada unidade matemática no mestre e, para expressões convertidas, no atributo `data-tex` do invólucro ou em mapeamento equivalente recuperável. Escapar o atributo para HTML e comparar o valor decodificado. Identificar agrupamentos de várias expressões. Não exibir duas cópias acessíveis da mesma fórmula. Uma sequência Unicode simples é admissível quando não perde estrutura. Não reconstruir o original por aproximação a partir dos glifos.

| Necessidade | Representação e teste | Situação |
|---|---|---|
| Termo na frase e relação isolada | `span.math-inline` e `div.math-line`. Verificar linha de base, pontuação e quebra. Uma linha própria pode conter math inline centralizado pelo CSS. | B1 e N |
| Estrutura de maior altura | `.math-structural` com árvore MathML. Usar mrow para agrupamento, mi, mn e mo para identificadores, números e operadores. Conferir alcance dos delimitadores. | Invólucro B1, árvores em N |
| Fração, raiz e potência | mfrac na ordem numerador e denominador, msqrt envolvendo todo o radicando, msup com base e expoente. Testar compostos, sinais e altura. | Exemplos em N, cobertura parcial |
| Índices e raízes de outra ordem | msub, msubsup e mroot. Testar base composta, índice de raiz e limites de linha. | Exigir caso de teste antes de generalizar |
| Quantificadores | Operadores ∀ e ∃, variável, domínio e predicado agrupados conforme a fonte. Conferir negação, escopo e ordem de dependência. | Requisito do ensaio |
| Prova alinhada | Manter justificativas como prosa quando possível. Para alinhamento interno usar mtable, mtr e mtd por etapa e relação. | Proposta, sem mtable observado em N1–N3 |
| Sistemas, matrizes e funções por partes | Estrutura tabular matemática com delimitadores adequados. Validar linhas simultâneas, dimensões ou par expressão–condição. Nunca quebrar uma linha separando condição e valor. | Cobertura futura, sujeita a teste do motor e da impressão |

Preferir conversão determinística antes da paginação. Fixar ferramenta, versão, macros permitidas e opções. Mesma entrada e configuração devem produzir estrutura equivalente. Em comando desconhecido, registrar localização e interromper a conversão daquele trecho. Admitir composição manual conferida e rastreável. A simples existência de MathML no HTML não identifica o conversor nem comprova que ele esteja instalado.

## 6. Conversão incremental de Markdown — proposta

Começar com um analisador que preserve limites de origem e reconheça a sintaxe realmente presente. Proteger matemática antes de interpretar barras verticais, escapes e ênfases. Não dividir uma tabela por toda ocorrência de barra dentro de fórmulas. Não exigir uma linguagem editorial nova.

1. Converter títulos, parágrafos, ênfases, listas, links e referências em ordem. Conservar níveis de origem para decidir hierarquia de navegação separadamente.
2. Converter tabelas simples com conferência de forma e conteúdo. Encaminhar cabeçalhos compostos e células ambíguas para decisão local.
3. Converter expressões com o contrato da seção 5. Manter localização de falhas. Comparar casos de domínio, negação e delimitadores.
4. Reconhecer questões e resoluções apenas sob divisões identificadas. A chave combina papel e número, pois o gabarito repete a numeração. Preservar subitens, referências bibliográficas, proveniência e links.
5. Promover cada transformação após comparar entrada e saída em casos normais e adversos. Mostrar sobras e ambiguidades. Uma conversão parcial revisada é suficiente para o piloto.

O conversor não escolhe o método de resolução, a informação a destacar ou a conveniência de uma ilustração. Até existir implementação testada, o mesmo contrato orienta a composição assistida.

## 7. Catálogo funcional mínimo

As classes do catálogo legado são referências de implementação a recuperar quando necessárias. **B1 não fornece todo o catálogo.** Usar a marcação semântica indicada e conferir a dependência de estilo. As recomendações de quebra abaixo exprimem o resultado desejado. A seção 9 descreve os limites reais do motor.

| Função e limite | Contrato e origem | Paginação |
|---|---|---|
| Abertura de Parte ou seção. Evitar para mera mudança de parágrafo. | header com `.part-opening` ou `.section-opening` e título, B1 | Manter início substantivo próximo, sem capturar toda a seção |
| Definição formal. Evitar enquadrar explicações correntes. | Contêiner `.definition-box` com termos e condições, catálogo §8 | Preservar termo e condições essenciais. Se longa, separar comentários externos |
| Enunciado sob análise. Distinguir de uma fala atribuída. | `.statement-example` para objeto textual, `blockquote.student-quote` para fala, catálogo §§8–9 e fala em N3 | Manter texto curto e introdução. Não colar diagnóstico extenso |
| Resposta curta ou síntese. Não antecipar conclusão. | `.answer-box` em solução, `.key-statement` para síntese autoral, catálogo §§8–9 | Unir à pergunta local ou justificativa próxima. Dispensar caixa para prova longa |
| Tradução e comparação. Usar só com correspondência entre registros ou atributos comuns. | table com `.translation-table` ou `.comparison-table`, catálogo §8 e N3 | Preservar uma correspondência por linha. Repetir cabeçalho quando fragmentada |
| Verdade e análise. Não substituir argumento por grade sem função. | `.truth-table` para valorações, `.analysis-table` para critérios, catálogo §8 | Manter rótulos, ordem e linhas completas. Não presumir divisão horizontal |
| Trabalho do estudante e versão resolvida | Acrescentar `.worksheet-table` à tabela funcional. Mesmas coordenadas na solução, catálogo §§8 e 10, N3 | Conservar espaços utilizáveis. Não inserir respostas ocultas ou cores reveladoras |
| Tentativa e diagnóstico | `.attempt-block` com passos identificáveis e comentário subsequente, catálogo §9 | Quebrar entre etapas autônomas, preservando o erro analisado junto da referência |
| Premissas, conclusão e prova esquemática | `.argument-stack` ou `.proof-schema`, catálogo §9 e contexto de L. Evitar em demonstração discursiva contínua | Conservar inferência curta. Separar provas extensas em grupos irmãos |
| Questão e resolução espelhadas | Título identificável, fluxo de parágrafos, listas e destino próprio, catálogo §10 e N3 | Juntar título e início. Não envolver questão longa inteira em bloco atômico |
| Figura funcional | `figure.visual`, SVG ou recurso resolvido e figcaption, B1 e N3 | Preservar legenda e desenho. Se não couber, revisar escala ou painel, sem cortar informação |

Fala, síntese, tentativa, pilha e esquema são opções herdadas de maturidade provisória. Painéis como `diagnostic-card`, `structure-panel` e `concept-comparison` permanecem precedentes específicos quando prosa ou tabela já atendem. Uma classe por número de colunas não constitui nova função. Manter variantes de domínio, contraexemplo e reta no escopo de origem até demonstrarem reutilização. Aposentar no novo fluxo a duplicação de molduras para a mesma função.

## 8. Contrato gráfico

No SVG, declarar viewBox, dimensões responsivas, IDs únicos inclusive para marcadores, título e descrição vinculados por aria-labelledby quando informativo. Usar legenda para a relação com o texto. Conferir caixa de desenho, espessura, rótulos, fontes, contraste e recorte na escala impressa. Um desenho decorativo não deve competir com a descrição matemática.

- **Reta e gráfico.** Derivar posições da escala e do domínio. Em escala linear, usar a mesma transformação para marcas, rótulos, segmentos e pontos. Distinguir extremo aberto e fechado por forma. Testar valores negativos, coincidências, setas e limites do desenho. Referência local em N3, página 4 do PDF.
- **Diagrama e geometria.** Conferir incidência, orientação, medidas, interseções e marcas contra as hipóteses. Posição de rótulos e escolha de vista exigem julgamento editorial. Declarar esquema fora de escala quando pertinente.
- **Configuração discreta.** Preservar cardinalidade, adjacência, ordem e estados de cada posição. Preferir tabela HTML se a consulta for por coordenadas. Na questão 34, validar as 12 posições, inclusive a coluna D. Um ponto de falha não é célula vazia.

Gerar coordenadas deterministicamente quando dados e convenções bastarem. Quando a escolha da vista já constitui parte da solução, manter apenas os dados do enunciado. Descrever a mesma informação na alternativa acessível.

## 9. Paginação real e evolução controlada

**B1 hoje.** O script imediato cria uma página por seção não vazia e outras conforme a medição. `makePage` monta cabeçalho, corpo e rodapé. A numeração interna começa em 2, com a capa ocupando a primeira folha. `overflows` compara altura de rolagem com altura cliente mais um pixel. Não há nesse teste garantia de largura, prontidão de fontes ou ausência de sobreposição.

- `data-keep-count` conta o próprio elemento e irmãos seguintes, limitado ao restante da seção. Na ausência do atributo, `.keep-with-next` agrega o próximo quando existe. A contagem explícita prevalece. O laço avança pelo grupo inteiro, sem encadear pedidos dos elementos consumidos.
- Um filho isolado que excede a área é retirado. `placeSingleNode` tenta dividir tabela elegível ou transfere o nó inteiro para outra página. Um grupo múltiplo é transferido em conjunto, sem passar pelo divisor de tabelas. `.atomic-group` como invólucro único impede a inspeção dos filhos pelo laço principal.
- `tableBlueprint` aceita table direta ou `.table-wrap` com uma única tabela como único filho elemento. Tabela aninhada, ausência de corpo ou rowSpan acima de um inviabilizam o caminho seguro. Evitar também extensões de linha até o fim do grupo sem teste específico. A rotina trabalha por linhas, reaproveita colgroup e thead, mantém caption inicial e tfoot final. Rever IDs removidos em cópias e associações de cabeçalhos em cada fragmento.
- Uma unidade ainda grande demais pode receber `.page--overflow-warning`. A criação de outra folha quando a anterior já estava vazia pode deixar página vazia. O aviso não corrige o conteúdo. Parágrafos, provas e exercícios não têm divisor interno geral.

**Conduta compatível.** Usar unidades irmãs em pausas legítimas. Ligar o título à primeira etapa, preservar figura e legenda no mesmo elemento e deixar tabela longa elegível fora de grupos múltiplos. Se a introdução se separar, inspecionar o encontro real antes de alterar a estratégia. Nunca ocultar excesso por clipping.

**Evolução proposta em ordem de risco.** Primeiro diagnosticar largura, altura, páginas sem corpo, nós perdidos e grupos maiores que a área. Depois aguardar fontes, recursos gráficos e conclusão matemática antes de medir. Expor prontidão apenas após paginação, numeração e conferência final. A remoção da fonte exige guardar uma cópia limpa para repaginar sem duplicar folhas. Só então experimentar contexto independente e divisão adicional por etapas. Exigir progresso a cada iteração ou erro com identificação da unidade. O gerador atual não consome esse futuro sinal.

## 10. Compatibilidade e promoção

Testar dependências em conjunto no navegador de impressão e no PDF. A amostra mínima de regressão deve incluir abertura no fim da folha, tabela simples longa, tabela não divisível, linha alta, prova em etapas, figura com legenda, fórmula larga, destino interno e última página. Acrescentar um recurso ausente para verificar se a falha é reportada. Preservar exemplos com o comportamento esperado, sem transformar uma contagem histórica de páginas em contrato universal.

Uma extensão permanece local enquanto exigir seletor global invasivo, exceção no núcleo para uma única apostila ou ajuste dependente de uma página numerada. Para compartilhá-la, demonstrar reutilização, documentar entradas e limites, comparar com a versão anterior e obter decisão de promoção segundo o 01. A validação operacional é a do 03.
