# 03 · Produção e Validação V5.0

**Plano de Estudo Matemático · Procedimento operacional · Candidato experimental**

**Responsabilidade.** Conduzir uma edição desde a autorização das fontes até a preservação do produto aprovado. O [Documento 01](01_Diretrizes_Editoriais_V5.0.md) rege conteúdo e composição. O [Documento 02](02_Sistema_Tecnico_e_Componentes_V5.0.md) identifica a implementação utilizável e os recursos propostos. O fluxo abaixo será revisto após o primeiro ensaio. Não concede autorização permanente para alterar repositórios.

## 1. Percurso e pontos de decisão

| Etapa | Trabalho e condição de saída |
|---|---|
| Mestres revisados | Identificar revisões, estatuto, escopo autorizado e conflitos. Uma fonte experimental identificada permite ensaio. A publicação definitiva exige aprovação das fontes. |
| Contrato de Produção Editorial | Registrar decisões específicas, limites e evidência necessária para terminar. Reutilizar o próprio pedido quando suficiente. |
| Implementação | Converter o percurso autorizado em HTML, CSS e recursos resolvidos, preservando vínculos com a origem. |
| Validação técnica prévia | Conferir conteúdo, estrutura e composição no navegador. Resolver perdas, falhas de recursos e excesso de conteúdo antes da emissão oficial. |
| Geração | Identificar ambiente e arquivo novo. Classificar a saída como prévia ou emissão oficial. |
| Auditoria e correções | Examinar o PDF produzido, decidir sobre defeitos, corrigir na camada de origem e repetir as conferências afetadas. |
| Aprovação e congelamento | Vincular o aceite explícito à revisão conferida e preservar o conjunto necessário para reproduzi-la. |

Mapear funções, classificar componentes e decidir a arquitetura continuam sendo trabalho necessário. Registrar separadamente apenas decisões que outro executor não conseguiria recuperar dos mestres, do contrato ou do código. Uma mudança de etapa não exige outro prompt nem nova autorização se a tarefa já a contempla.

## 2. Contrato de Produção Editorial

O contrato é a parte variável do trabalho. Para um reparo simples pode bastar uma frase que delimite alvo, alteração e teste. Para uma construção nova, combinar os elementos pertinentes abaixo, sem preencher campos vazios por formalidade.

- **Resultado e limite.** Unidade, tipo de material, estatuto pretendido, arquivos editáveis, saídas previstas e superfícies protegidas.
- **Fontes.** Revisões autorizadas, origem de eventuais figuras, papel do registro técnico e pendências que interferem na edição.
- **Decisões particulares.** Unidade de entrega, divisões navegáveis, correspondência entre exercícios e soluções, representações incomuns e exceções justificadas.
- **Meios.** Base e revisão, precedente mínimo, extensões permitidas, dependências e ambiente de emissão disponível.
- **Encerramento.** Controles específicos, forma de apresentar evidência, limite de autonomia e decisão que caberá ao responsável.

**Exemplo de contrato para o futuro ensaio, sem efeito de autorização.** Compor uma edição experimental integrada do Tópico 1.1 a partir dos Textos Teórico e Prático em `referencias/v5.0/topico_experimental/fontes/`, fixando a revisão antes de iniciar. Usar o Registro Técnico somente como referência. Preservar as quatro Partes teóricas, os cinco movimentos da prática e a consulta separada ao gabarito. Partir de B1 e do suporte matemático pertinente de N. Restringir alterações aos derivados do ensaio em destino autorizado. Manter mestres, base comum e acervo intactos. Conferir as 44 correspondências, a tabela da questão 34 e os casos da seção 9. Entregar candidato com resultados e pendências. Não promover a definitivo.

**Exemplo de manutenção.** Corrigir no CSS local autorizado a colisão de um rótulo com o extremo da reta, conservando coordenadas e valores. Comparar figura, legenda, páginas vizinhas e demais usos do seletor. Encerrar quando a colisão desaparecer sem deslocamento indevido.

## 3. Delegação e limites de autonomia

Aplicar a ordem de autoridade do 01, seção 2. Consultar instruções aplicáveis ao caminho, contrato, arquivos-alvo e trecho pertinente do sistema. Recorrer ao menor precedente capaz de resolver a dúvida. Ampliar o contexto quando a dependência atravessar o recorte inicial.

| Classe | Autonomia dentro da autorização | Evidência de encerramento |
|---|---|---|
| Auditoria | Ler, comparar e localizar defeitos. Preservar todos os originais. | Achado, localização, impacto, evidência e limite da inspeção |
| Construção nova | Instanciar base, escolher componentes existentes e resolver composição local nos limites previstos | Derivados e controles correspondentes ao estado solicitado |
| Correção textual autorizada | Aplicar a redação aprovada na origem autorizada e sincronizar derivados | Comparação antes/depois e busca de ocorrências dependentes |
| Patch local | Corrigir a menor causa suficiente em HTML, CSS ou recurso local | Diferença restrita, verificação da incidência e regressão adjacente |
| Extensão ou ajuste de componente | Isolar a variante, conferir o caso novo e os demais consumidores atingidos | Limites, exemplos e comparação com o comportamento anterior |
| Mudança sistêmica | Somente com escopo explícito para base, conversor, gerador ou paginador | Versão separada, casos de regressão, impacto e caminho de retorno |

O Codex pode decidir agrupamentos, seletores locais e ajustes representacionais inequívocos dentro do escopo. Não decide sozinho uma leitura matemática controvertida, a reabertura de congelados, a promoção de componentes ou a substituição global da base. Uma alteração de seletor compartilhado é sistêmica mesmo que tenha uma única linha.

Se faltar permissão ou houver ambiguidade relevante, delimitar a decisão bloqueada, apresentar o trecho e a consequência das alternativas e prosseguir no trabalho independente. Se faltar ambiente oficial, entregar a prévia identificada e os controles possíveis. Encerrar ao atingir o resultado autorizado ou ao documentar impedimento real para a etapa restante. Não iniciar uma reforma lateral para eliminar uma pendência localizada.

## 4. Implementação com rastreabilidade mínima

1. Ler integralmente os mestres da unidade nova. Para manutenção, localizar a passagem e suas dependências. Conferir convenções iniciais, hipóteses globais, remissões, créditos e distinção entre material discente e registro de produção.
2. Reconhecer o percurso antes de escolher componentes. Marcar onde uma pergunta permanece aberta, onde uma figura fornece dados, onde um passo depende do anterior e onde começa a resolução. Registrar somente os casos difíceis.
3. Instanciar a versão disponível segundo o 02, seções 2–4. Remover exemplos do modelo, conferir caminhos relativos e separar estilos locais. Não ligar edições antigas a dependências mutáveis.
4. Converter por unidades reconhecíveis. Confrontar o resultado com a origem a cada mudança de representação. Aplicar o contrato matemático do 02, seção 5, inclusive na conversão manual. Se um conversor falhar, preservar o trecho e identificar a exceção.
5. Compor gráficos, tabelas e questões. Verificar dados, agrupamentos, rótulos e ausência de pistas. Paginar com os limites reais do 02, seção 9. Corrigir o vínculo inadequado antes de reduzir corpo, espaçamento ou escala.
6. Comparar o HTML antes da paginação e o DOM paginado com o mestre. A remoção da fonte pelo script torna insuficiente contar apenas os nós do arquivo inicial.

## 5. Validação técnica antes e depois da impressão

**Disponível no conjunto inspecionado.** B1 mede excesso vertical durante a distribuição e sinaliza certas falhas. O gerador realiza verificações básicas de gravação descritas na seção 6. Não se presume uma suíte integrada. A tabela define controles aplicáveis hoje por inspeção e candidatos a automação. Registrar o método efetivamente utilizado.

| Objeto | Verificação executável proposta ou conferência equivalente | Decisão humana que permanece |
|---|---|---|
| HTML e recursos | Analisar sintaxe, idioma, hierarquia, IDs repetidos, caminhos, fontes, imagens e erros de carregamento. Resolver fragmentos, href e referências ARIA antes e depois da paginação. | O destino é o correto e a ordem de leitura é inteligível? |
| Markdown → HTML | Comparar sequência de unidades, texto, listas, notas, créditos e referências, normalizando apenas espaços e escapes previstos. Sinalizar omissões, duplicações e sobras. | A transformação preservou ênfase, alcance e intenção? |
| Fórmulas | Relacionar fonte decodificada, invólucro e árvore matemática. Localizar delimitadores crus, nós vazios, comandos sem suporte e agrupamentos sem origem. | Domínio, sinais, índices, dependências e justificativas continuam corretos? |
| Prática | Comparar conjuntos de chaves por papel, unicidade, ordem, subitens e ligações de ida e volta. Confrontar dados comuns e referências cruzadas. | A solução responde à pergunta certa sem antecipação na área de tentativa? |
| Tabelas e figuras | Conferir grade expandida, cabeçalhos, células, linhas após divisão, IDs de SVG, coordenadas derivadas e recursos. Descontar cabeçalhos repetidos intencionalmente. | O desenho representa a relação autorizada? A legenda é suficiente? |
| Páginas no navegador | Medir largura e altura úteis, limites dos descendentes, interseções com rodapé, avisos, folhas vazias, numeração e ordem. Comparar antes e depois da estabilização. | O corte preserva o raciocínio? Um espaço branco protege uma dependência real? |
| PDF emitido | Abrir com leitor estrutural, percorrer páginas, conferir dimensões A4, contagem, fontes, destinos e árvore de marcadores. Comparar com o DOM paginado e investigar diferenças. | Há glifo trocado, corte, perda de conteúdo ou marcador enganoso na leitura efetiva? |

Prioridade de automação: primeiro identidades, recursos, pares e perdas de origem. Depois geometria no navegador e inspeção estrutural do PDF. Por último, comparações visuais em casos estáveis. Cada falha deve apontar unidade, esperado e observado. Uma divergência de extração textual em MathML exige conferência visual antes de ser classificada. Nenhum resultado sintático certifica a matemática.

## 6. Emissão oficial e prévia

A referência inicial permanece **Windows + Google Chrome** com `ferramentas/GERAR_PDF_PADRAO_V4_CORRIGIDO_90S.bat`. A descrição decorre da leitura do BAT e da decodificação de seu PowerShell. Não constitui execução certificada.

1. Preparar uma pasta de saída autorizada com HTML e dependências resolvidas. O BAT recebe o HTML como primeiro argumento ou abre um seletor. A saída usa o mesmo caminho e nome-base com extensão PDF. Se já existe, há confirmação e remoção antes de gravar. Preservar versões anteriores fora do alvo. Cancelar pode retornar código zero.
2. Confirmar o executável disponível. O script procura Chrome e depois Edge em caminhos do Windows e usa o primeiro encontrado. Edge, outro sistema ou outro mecanismo servem como prévia enquanto não houver homologação específica. Se o navegador não puder ser confirmado, registrar a incerteza.
3. Conferir previamente fontes, matemática, paginação e recursos. O script usa perfil temporário, modo headless, pedido de outline, supressão do cabeçalho e rodapé padrão do navegador e impressão em arquivo. Não há protocolo observado de espera por prontidão editorial do DOM.
4. Conferir a criação de um **novo** PDF correspondente à revisão. A rotina de espera prevê até 90 segundos, consultas a cada 500 ms e quatro verificações de estabilidade do tamanho, além de testes de cabeçalho `%PDF-` e presença de `%%EOF` perto do fim. O próprio script realiza nova verificação básica ao final. O prazo pertence à rotina de espera. Não é garantia de tempo total ou de composição completa.
5. Registrar versão do navegador, sistema, gerador, base, recursos e identificação do resultado. Abrir o arquivo e aplicar a seção 7. Uma mensagem de sucesso ou a presença de um PDF anterior não encerra a emissão.

**Evolução dependente de implementação.** Expor navegador e versão no resultado, impedir reutilização acidental de saída anterior e aguardar explicitamente fontes, fórmulas, imagens, paginação e diagnóstico final antes de imprimir. Testar recurso lento, erro de carregamento e tempo excedido. Comparar conteúdo e geometria entre emissões equivalentes. Metadados variáveis podem alterar os bytes sem alterar a composição.

## 7. Auditoria do produto e preflight

Distinguir três pareceres. A **auditoria matemática** confronta condições, demonstrações, respostas, soluções e representações com as fontes e verifica a validade do raciocínio. A **validação técnica** verifica integridade, funcionamento e renderização. A **auditoria editorial** avalia legibilidade, autonomia, hierarquia e continuidade. Um parecer favorável não substitui os outros.

Para uma edição nova, percorrer o PDF oficial inteiro na ordem de estudo. Ver a página completa para avaliar composição e ampliar trechos críticos para conferir detalhes. Testar a navegação diretamente no leitor. Para manutenção, inspecionar a região alterada e vizinhas, verificar efeitos globais de ordem e paginação e ampliar a inspeção até o fim do trecho deslocado. Se a extensão do impacto for incerta, repetir a inspeção integral.

| Eixo herdado | Evidência no PDF real |
|---|---|
| Estrutural | Ordem e número de folhas, capa, cabeçalhos, rodapés, títulos órfãos, cortes, transbordamentos, tabelas interrompidas e páginas vazias |
| Textual | Presença e sequência de enunciados, símbolos, respostas, referências e subitens. Investigar perda, corrupção e repetição involuntária |
| Visual | Hierarquia, alinhamentos, distinção de casos, espaço livre, proximidade entre elementos e interpretação de desenhos sem pistas indevidas |
| Tipográfico | Fontes efetivas e incorporação quando relevante, acentos, glifos, índices, radicais, frações, traços finos e contraste na escala de estudo |
| Navegação | Conferir nomes, níveis, ordem e destino dos bookmarks. Testar remissões, retorno da solução e títulos recorrentes. Procurar concatenações e entradas acidentais |

Registrar arquivo e revisão, ambiente, cobertura, resultado dos três pareceres e pendências. Para cada defeito, bastam página ou ID, esperado, observado, impacto e ação. Se apenas uma amostra foi examinada, nomear as páginas e limitar o parecer à amostra. Uma nova emissão invalida o aceite do arquivo anterior para a nova saída.

## 8. Correção proporcional e estados

| Achado | Tratamento e limite |
|---|---|
| Crítico | Perda, erro matemático, resposta revelada, corte, glifo corrompido ou destino essencial quebrado. Bloquear aprovação. Corrigir a causa na camada autorizada e repetir controles dependentes. |
| Defeito local real | Colisão pontual, título isolado ou separação prejudicial. Aplicar patch mínimo e verificar incidências do mesmo seletor. Fechar quando o efeito desaparecer sem regressão. |
| Cosmético | Preferência sem prejuízo demonstrável. Preservar a edição estável. Não reabrir apenas para uniformizar detalhes. |
| Sistêmico | Falha recorrente ou vinculada ao mecanismo comum. Isolar caso reproduzível e distinguir abrangência de gravidade. Solicitar escopo próprio se a mudança compartilhada não estiver autorizada. |

Um problema sistêmico pode ser crítico. Se houver solução local segura, registrá-la como exceção. Se a causa for matemática, retornar ao mestre. Se a revisão alterar várias dependências ou invalidar o parecer anterior, reabrir a unidade afetada. Regenerar sempre que mudar a saída impressa. Não corrigir apenas o PDF.

**Candidato editorial.** Derivado identificável em composição ou conferência. Inclui prévias e emissões oficiais ainda sem preflight completo. Pendências e limites são explícitos.

**Candidato validado.** A revisão exata passou pelos controles aplicáveis, incluindo Windows + Chrome confirmado, PDF oficial inspecionado, três pareceres concluídos e ausência de defeitos impeditivos ou locais reais em aberto. Pode continuar experimental. Uma conferência parcial de manutenção não dispensa a cobertura exigida para promover uma nova revisão. A validação de um ensaio não aprova automaticamente seu conteúdo como definitivo nem promove a base.

**Definitivo e congelado.** Exige mestres aprovados, candidato validado, decisão explícita do responsável pelo Plano e preservação da revisão aceita com suas dependências. O agente registra a decisão autorizada. Nome do arquivo, merge ou aprovação técnica isolada não produzem esse estado.

Alteração material posterior gera novo candidato. Conservar o congelado anterior, identificar motivo, autorização, alcance e versão sucessora. Não retronormalizar as doze apostilas históricas. Encerrar quando os controles pertinentes estiverem satisfeitos e o estado solicitado estiver documentado, sem ciclos de polimento discricionário.

## 9. Primeiro ensaio do Tópico 1.1

| Prova editorial | Condição observável |
|---|---|
| Continuidade da teoria | A soma com alvo fixo pode ser acompanhada das escolhas iniciais à caracterização final. Comparar o efeito das aberturas físicas nas quatro Partes. |
| Autonomia da prática | Preservar convenções de domínio, extremos e “ou” inclusivo. Conferir os cinco movimentos e as chaves 1–44 em exercícios e gabarito, inclusive títulos repetidos sem colisão de IDs. |
| Relação entre dados e investigação | Na questão 34, conferir três linhas e quatro colunas, marcas e pontos. Nas questões 25, 34 e 39, verificar a continuidade das justificativas de exaustão. Na 41, evitar desenhar antecipadamente uma estratégia para a fileira. |
| Matemática e tipografia | Comparar quantificadores, negações, tabelas-verdade e fórmulas em prosa entre mestre, HTML e PDF. Usar a comparação tipográfica do 02, seção 4, sem misturar mudanças de paginador. |
| Simplicidade do fluxo | Registrar decisões que precisaram ser repetidas, correções manuais, repaginações e dúvidas não resolvidas pelo contrato. Automatizar primeiro o que se repetir com resultado verificável. |

Esses números e casos pertencem às fontes consultadas. Se a revisão mudar, reconciliar o inventário antes de usar as contagens como teste. O veredito do ensaio deve distinguir o que manter, o que ajustar localmente e o que merece experimento sistêmico.

## 10. Git, memória das decisões e entrada do agente

Quando houver autorização para produzir no repositório, conferir estado inicial e alterações alheias. Delimitar caminhos editáveis e manter os demais em leitura. Preferir branch própria para construção ou risco compartilhado. Não presumir permissão para escrever diretamente em `main`, publicar ou integrar. Separar commits por intenção verificável, revisar o diff e preservar histórico e fontes. Não misturar correção local com reorganização do acervo.

O registro mínimo de uma entrega identifica unidade, revisões dos mestres, base e extensões, ambiente, gerador, artefato exato por versão ou hash, mudança, cobertura, pendências e decisão. Pode integrar a descrição da entrega ou registro de versões autorizado. O README e VERSOES consultados refletem parte da história 3.1. Omissão no registro não equivale a autorização de reabertura.

**Futura entrada pelo AGENTS.md.** Encaminhar o agente segundo a tarefa, indicar fontes e versões vigentes, ambiente oficial e caminhos protegidos. Resolver caminhos desatualizados antes de usá-los. Os apontamentos V2.0 de construção na entrada consultada não localizam os textos V3.1 encontrados em regras. A atualização futura precisa distinguir referências históricas de normas aprovadas para a V5.0. Evitar uma quarta norma e a releitura integral do sistema para reparos simples.

## 11. Destino das decisões herdadas

| Patrimônio anterior | Tratamento no ensaio |
|---|---|
| 01 e 02 antigos | Preservar autoridade, fidelidade e proporcionalidade. Condensar taxonomia no novo 01 e reformular a unidade editorial em torno do Tópico. |
| 03 e 04 antigos | Preservar DOM, A4 e funções comprovadas. Manter valores no CSS e comportamento no código. Reunir contratos no novo 02. Conservar painéis especializados como precedentes históricos. |
| 05 e 06 antigos | Substituir a sequência anterior de entregas intermediárias separadas por um contrato proporcional. Integrar delegação, preflight e congelamento neste fluxo. |
| Repetições técnicas | Transferir progressivamente conversões e verificações para código após implementação e testes. Até lá, conservar controles explícitos e registrar quando forem manuais. |

A transição se aplica a novas produções autorizadas. Os textos de construção matemática continuam responsáveis pela autoria e os documentos históricos continuam disponíveis para interpretar as edições de origem.
