# 03 · Produção e Validação V5.0

**Plano de Estudo Matemático · Procedimento operacional · Definitivo e congelado**

**Registro de aprovação e congelamento.** Em 26 de dezembro de 2026, após parecer favorável sobre a consolidação conjunta dos três documentos editoriais, o responsável pelo Plano autorizou a aprovação e a publicação desta revisão como norma definitiva da V5.0. O aceite é documental e não homologa automaticamente implementações, componentes, ferramentas ou materiais experimentais. Revisões posteriores exigem autorização e preservação da revisão aprovada.

**Responsabilidade.** Conduzir uma edição desde a autorização das fontes até a preservação do produto aprovado. O [Documento 01](01_Diretrizes_Editoriais_V5.0.md) rege a fidelidade aos mestres e a composição. O [Documento 02](02_Sistema_Tecnico_e_Componentes_V5.0.md) identifica a implementação utilizável e os recursos propostos. O fluxo aplica-se à produção regular autorizada. Não concede autorização permanente para alterar repositórios.

## 1. Percurso e pontos de decisão

| Etapa | Trabalho e condição de saída |
|---|---|
| Textos Mestres autorizados | Identificar revisões, estatuto, escopo autorizado e conflitos. Uma fonte experimental identificada exige autorização específica para o ensaio. A publicação definitiva exige aprovação das fontes. |
| Contrato de Produção Editorial | Registrar decisões específicas, limites e evidência necessária para terminar. Reutilizar o próprio pedido quando suficiente. |
| Implementação | Converter o percurso autorizado em HTML, CSS e recursos resolvidos, preservando vínculos com a origem. |
| Validação técnica prévia | Conferir conteúdo, estrutura e composição no navegador. Resolver perdas, falhas de recursos e excesso de conteúdo antes da emissão oficial. |
| Emissão | Identificar ambiente e arquivo novo. Classificar a saída como prévia ou emissão oficial. |
| Auditoria e correções | Examinar o PDF produzido, decidir sobre defeitos, corrigir na camada de origem e repetir as conferências afetadas. |
| Aprovação e congelamento | Vincular o aceite explícito à revisão conferida e preservar o conjunto necessário para reproduzi-la. |

Mapear funções, classificar componentes e decidir a arquitetura continuam sendo trabalho necessário. Registrar separadamente apenas decisões que outro executor não conseguiria recuperar dos mestres, do contrato ou do código. Uma mudança de etapa não exige outro prompt nem nova autorização se a tarefa já a contempla.

## 2. Contrato de Produção Editorial

O contrato é a parte variável do trabalho. O pedido ou Prompt-Mestre pode cumpri-lo integralmente quando contiver as decisões necessárias. Para um reparo simples pode bastar uma frase que delimite alvo, alteração e teste. Para uma construção nova, combinar os elementos pertinentes abaixo, sem preencher campos vazios por formalidade.

- **Resultado e limite.** Unidade, tipo de material, estatuto pretendido, arquivos editáveis, saídas previstas e superfícies protegidas.
- **Fontes.** Revisões autorizadas, origem de eventuais figuras, papel do registro técnico e pendências que interferem na edição.
- **Decisões particulares.** Unidade de entrega, divisões navegáveis, correspondência entre exercícios e soluções, representações incomuns e exceções justificadas.
- **Meios.** Base e revisão, precedente mínimo, extensões permitidas, dependências e ambiente de emissão disponível.
- **Encerramento.** Controles específicos, forma de apresentar evidência, limite de autonomia e decisão que caberá ao responsável.

**Precedente do Tópico 1.1.** Um contrato único bastou para orientar a edição integrada, a separação do gabarito, o uso de B1 e as extensões locais. O Registro Técnico informou a intenção das atividades sem integrar o conteúdo de leitura. Registrar arquitetura editorial, mapeamento semântico, classificação dos componentes, planejamento técnico ou instruções ao executor em separado apenas quando a complexidade ou a transferência do trabalho exigir.

**Exemplo de manutenção.** Corrigir no CSS local autorizado a colisão de um rótulo com o extremo da reta, conservando coordenadas e valores. Comparar figura, legenda, páginas vizinhas e demais usos do seletor. Encerrar quando a colisão desaparecer sem deslocamento indevido.

## 3. Delegação e limites de autonomia

Aplicar a precedência por competência do 01, seção 2. Consultar instruções aplicáveis ao caminho, contrato, arquivos-alvo e trecho pertinente do sistema. Recorrer ao menor precedente capaz de resolver a dúvida. Ampliar o contexto quando a dependência atravessar o recorte inicial.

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

**Antes de emitir.** Confrontar os arquivos reais com as revisões liberadas e o resultado da auditoria de origem. Derivar dos mestres o inventário ordenado de unidades, expressões, tabelas, figuras e pares. Derivar do contrato os títulos e destinos previstos. Guardar as diferenças justificadas, inclusive as omissões reservadas à tentativa. Se o defeito estiver no mestre, preservar a evidência, devolver a passagem à autoria e bloquear a validação afetada. Só propagar uma correção autorizada, sem emendar a matemática no HTML.

Conferir o fluxo original e o paginado após carregar fontes efetivas, imagens e matemática. Comparar novamente limites horizontais e verticais, ordem, destinos e quebras após estabilização. Se houver variação, localizar o recurso ou a etapa responsável e repetir a conferência antes da emissão oficial. A ausência de alerta de excesso não exclui colisões. Usar a linha de PDF da tabela após emitir.

| Objeto | Verificação executável proposta ou conferência equivalente | Decisão humana que permanece |
|---|---|---|
| HTML e recursos | Analisar sintaxe, idioma, hierarquia, IDs repetidos, caminhos, fontes, imagens e erros de carregamento. Resolver fragmentos, href e referências ARIA antes e depois da paginação. | O destino é o correto e a ordem de leitura é inteligível? |
| Markdown → HTML | Comparar sequência de unidades, texto, listas, notas, créditos e referências, normalizando apenas espaços e escapes previstos. Sinalizar omissões, duplicações e sobras. | A transformação preservou ênfase, alcance e intenção? |
| Fórmulas | Relacionar fonte decodificada, invólucro e árvore matemática. Aplicar o 02, §5, inclusive pareamento de ambientes, quantificadores e associação entre expressão e condição. Localizar delimitadores crus, nós vazios, comandos sem suporte e agrupamentos sem origem. | Domínio, sinais, índices, dependências e justificativas continuam corretos? |
| Prática | Comparar conjuntos de chaves por papel, unicidade, ordem, subitens e ligações de ida e volta. Confrontar dados comuns e referências cruzadas. | A solução responde à pergunta certa sem antecipação na área de tentativa? |
| Tabelas e figuras | Distinguir representação dada, especificada e reservada ao estudante conforme o 01, §5. Conferir descrição acessível, grade expandida, cabeçalhos, células, linhas após divisão, IDs de SVG, coordenadas derivadas e recursos. Descontar cabeçalhos repetidos intencionalmente. | O desenho representa a relação autorizada? A legenda é suficiente? |
| Páginas no navegador | Medir largura e altura úteis, limites dos descendentes, interseções com rodapé, avisos, folhas vazias, numeração e ordem. Comparar antes e depois da estabilização. | O corte preserva o raciocínio? Um espaço branco protege uma dependência real? |
| PDF emitido | Abrir com leitor estrutural, percorrer páginas, conferir dimensões A4, contagem, fontes, destinos e árvore de marcadores. Comparar com o DOM paginado e investigar diferenças. | Há glifo trocado, corte, perda de conteúdo ou marcador enganoso na leitura efetiva? |

Prioridade de automação: primeiro identidades, recursos, pares e perdas de origem. Depois geometria no navegador e inspeção estrutural do PDF. Por último, comparações visuais em casos estáveis. Cada falha deve apontar unidade, esperado e observado. Uma divergência de extração textual em MathML exige conferência visual antes de ser classificada. Nenhum resultado sintático certifica a matemática.

## 6. Emissão oficial e prévia

O ambiente oficial permanece **Windows + Google Chrome** com `ferramentas/GERAR_PDF_PADRAO_V4_CORRIGIDO_90S.bat`. O registro do ensaio informa execução desse BAT no Windows 11, compilação 26200, com Chrome 159.0.8154.59. A leitura do BAT e do PowerShell decodificado confirma o procedimento descrito, sem nova execução ou homologação geral. Prévia e emissão oficial identificam as circunstâncias da geração. O estado editorial depende da seção 8.

1. Preparar uma pasta de saída autorizada com HTML e dependências resolvidas. O BAT recebe o HTML como primeiro argumento ou abre um seletor. A saída usa o mesmo caminho e nome-base com extensão PDF. Se já existe, há confirmação e remoção antes de gravar. Preservar versões anteriores fora do alvo. Cancelar pode retornar código zero.
2. Confirmar o executável disponível. O script procura Chrome e depois Edge em caminhos do Windows e usa o primeiro encontrado. Edge, outro sistema ou outro mecanismo servem como prévia enquanto não houver homologação específica. Se o navegador não puder ser confirmado, registrar a incerteza e classificar a saída como prévia. Isso também vale para Linux até homologação explícita.
3. Conferir previamente fontes, matemática, paginação e recursos. O script usa perfil temporário, modo headless, pedido de outline, supressão do cabeçalho e rodapé padrão do navegador e impressão em arquivo. Não há protocolo observado de espera por prontidão editorial do DOM.
4. Conferir a criação de um **novo** PDF correspondente à revisão. A rotina de espera prevê até 90 segundos, consultas a cada 500 ms e quatro verificações de estabilidade do tamanho, além de testes de cabeçalho `%PDF-` e presença de `%%EOF` perto do fim. O próprio script realiza nova verificação básica ao final. O prazo pertence à rotina de espera. Não é garantia de tempo total ou de composição completa.
5. Registrar versão do navegador, sistema, gerador, base, recursos e identificação do resultado. Abrir o arquivo e aplicar a seção 7. Uma mensagem de sucesso ou a presença de um PDF anterior não encerra a emissão.

**Evolução dependente de implementação.** Integrar um sinal explícito de prontidão ao gerador, registrar navegador e versão no resultado, impedir reutilização acidental de saída anterior e aguardar explicitamente fontes, fórmulas, imagens, paginação e diagnóstico final antes de imprimir. Testar recurso lento, erro de carregamento e tempo excedido. Comparar conteúdo e geometria entre emissões equivalentes. Metadados variáveis podem alterar os bytes sem alterar a composição.

## 7. Auditoria do produto e preflight

Distinguir três pareceres. A **auditoria matemática** confronta condições, demonstrações, respostas, soluções e representações com as fontes e verifica a validade do raciocínio. A **validação técnica** verifica integridade, funcionamento e renderização. A **auditoria editorial** avalia legibilidade, autonomia, hierarquia e continuidade. A aprovação exige a convergência dos três pareceres.

Para uma edição nova, percorrer o PDF oficial inteiro na ordem de estudo. Ver a página completa para avaliar composição e ampliar trechos críticos para conferir detalhes. Testar a navegação diretamente no leitor. Para manutenção, inspecionar a região alterada e vizinhas, verificar efeitos globais de ordem e paginação e ampliar a inspeção até o fim do trecho deslocado. Se a extensão do impacto for incerta, repetir a inspeção integral.

Registrar separadamente o método, as páginas ou itens cobertos, os resultados e os controles não executados em cada modalidade.

- **Exame visual geral.** Percorrer todas as páginas da edição nova para avaliar distribuição, hierarquia e continuidade. Miniaturas auxiliam essa leitura de conjunto.
- **Exame ampliado.** Inspecionar expressões, sinais, índices, tabelas, figuras e transições sensíveis em escala suficiente. Identificar a seleção. A extração textual não demonstra integridade matemática.
- **Inspeção estrutural.** Medir folhas e conferir fontes, estrutura, marcadores, links e destinos no arquivo emitido.
- **Teste funcional.** Acionar marcadores e percursos de ida e volta em leitor adequado. Conferir a chegada ao item correto e o retorno à tentativa. Um destino resolvido pelo analisador só comprova o vínculo estrutural.
- **Impressão física.** Quando exigida pelo contrato ou realizada, indicar suporte, escala e páginas testadas. Conferir margens, contraste, símbolos e espaço de escrita no papel. Sem impressão, limitar o parecer ao suporte examinado.

| Eixo herdado | Evidência no PDF real |
|---|---|
| Estrutural | Ordem e número de folhas, capa, cabeçalhos, rodapés, títulos órfãos, cortes, transbordamentos, tabelas interrompidas e páginas vazias |
| Textual | Presença e sequência de enunciados, símbolos, respostas, referências e subitens. Investigar perda, corrupção e repetição involuntária |
| Visual | Hierarquia, alinhamentos, distinção de casos, espaço livre, proximidade entre elementos e interpretação de desenhos sem pistas indevidas |
| Tipográfico | Fontes efetivas e incorporação quando relevante, acentos, glifos, índices, radicais, frações, traços finos e contraste na escala de estudo |
| Navegação | Conferir texto e espaços dos títulos autorizados, contexto, níveis, ordem e destino dos bookmarks. Testar remissões, retorno da solução e títulos recorrentes. Procurar concatenações e entradas acidentais |

Registrar arquivo e revisão, ambiente, cobertura, resultado dos três pareceres e pendências. Para cada defeito, bastam página ou ID, esperado, observado, impacto e ação. Se apenas uma amostra foi examinada, nomear as páginas e limitar o parecer à amostra. Identificar cada nova emissão e conferir o arquivo resultante e os controles afetados. Reutilizar evidência anterior apenas quando as entradas, dependências e condições relevantes permanecerem equivalentes e a justificativa estiver registrada. O aceite anterior permanece restrito à revisão aceita.

## 8. Correção proporcional e estados

| Achado | Tratamento e limite |
|---|---|
| Impeditivo (crítico) | Perda, erro matemático, resposta revelada, corte, glifo corrompido ou destino essencial quebrado. Bloquear aprovação. Corrigir a causa na camada autorizada e repetir controles dependentes. |
| Defeito local real | Colisão pontual, título isolado ou separação prejudicial. Aplicar patch mínimo e verificar incidências do mesmo seletor. Fechar quando o efeito desaparecer sem regressão. |
| Cosmético | Preferência sem prejuízo demonstrável. Preservar a edição estável. Não reabrir apenas para uniformizar detalhes. |
| Sistêmico | Falha recorrente ou vinculada ao mecanismo comum. Isolar caso reproduzível e distinguir abrangência de gravidade. Solicitar escopo próprio se a mudança compartilhada não estiver autorizada. |

Um problema sistêmico pode ser crítico. Se houver solução local segura, registrá-la como exceção. Se a causa for matemática, retornar ao mestre. Se a revisão alterar várias dependências ou invalidar o parecer anterior, reabrir a unidade afetada. Regenerar sempre que mudar a saída impressa. Não corrigir apenas o PDF.

**Candidato editorial.** Derivado identificável em composição ou conferência. Inclui prévias e emissões oficiais ainda sem preflight completo. Pendências e limites são explícitos.

**Candidato validado.** A revisão exata passou pelos controles aplicáveis, incluindo Windows + Chrome confirmado, PDF oficial inspecionado, três pareceres favoráveis e ausência de defeitos impeditivos ou locais reais em aberto. Pode continuar experimental. Uma conferência parcial de manutenção não dispensa a cobertura exigida para promover uma nova revisão. A validação de um ensaio não aprova automaticamente seu conteúdo como definitivo nem promove a base.

**Definitivo e congelado.** Exige mestres aprovados, candidato validado, decisão explícita do responsável pelo Plano e preservação da revisão aceita com suas dependências. O agente registra a decisão autorizada. Nome do arquivo, merge ou aprovação técnica isolada não produzem esse estado.

Alteração material posterior gera novo candidato. Conservar o congelado anterior, identificar motivo, autorização, alcance e versão sucessora. Não retronormalizar as doze apostilas históricas. Encerrar quando os controles pertinentes estiverem satisfeitos e o estado solicitado estiver documentado, sem ciclos de polimento discricionário.

## 9. Precedente experimental do Tópico 1.1

O [Registro de Produção e Validação](../../referencias/v5.0/topico_experimental/Registro_de_Producao_e_Validacao_Experimental_V5.0.md) documenta a emissão oficial de 29 páginas A4. Relata confronto de 892 origens em `data-tex`, 44 pares de questões e resoluções, preservação de 7 tabelas teóricas e 10 práticas e comparação da sequência das unidades antes e depois da paginação. A inspeção estrutural com PyMuPDF incluiu fontes incorporadas, 19 marcadores e 88 links internos. Houve percurso geral das 29 páginas em miniaturas, ampliações nas páginas 3, 11, 12, 14, 18, 20, 27 e 29 e reinspeção das mudanças após reemissão. Não houve teste manual dos links em leitor gráfico nem impressão física.

**Candidato editorial experimental com validação bloqueada.** Os resultados técnicos e editoriais favoráveis dentro dessa cobertura coexistem com parecer matemático pendente. O fechamento excedente na linha 433 do mestre teórico chegou à página 12. Preservar o caso legítimo da linha 501 conforme o 02, §5. Uma intervenção autorizada na origem exigirá recomposição, nova emissão e conferência, inclusive da negação e da caracterização subsequente. A aprovação das normas não aprova os mestres, a edição ou os instrumentos, nem comprova aprendizagem.

Os casos a seguir orientam eventual revisão desse ensaio.

| Prova editorial | Condição observável |
|---|---|
| Continuidade da teoria | A soma com alvo fixo pode ser acompanhada das escolhas iniciais à caracterização final. Comparar o efeito das aberturas físicas nas quatro Partes. |
| Autonomia da prática | Preservar convenções de domínio, extremos e “ou” inclusivo. Conferir os cinco movimentos e as chaves 1–44 em exercícios e gabarito, inclusive títulos repetidos sem colisão de IDs. |
| Relação entre dados e investigação | Na questão 34, conferir três linhas e quatro colunas, marcas e pontos. Nas questões 25, 34 e 39, verificar a continuidade das justificativas de exaustão. Na 41, evitar desenhar antecipadamente uma estratégia para a fileira. |
| Matemática e tipografia | Comparar quantificadores, negações, tabelas-verdade e fórmulas em prosa entre mestre, HTML e PDF. Usar a comparação tipográfica do 02, seção 4, sem misturar mudanças de paginador. |
| Simplicidade do fluxo | Registrar decisões que precisaram ser repetidas, correções manuais, repaginações e dúvidas não resolvidas pelo contrato. Automatizar primeiro o que se repetir com resultado verificável. |

Estas contagens pertencem às revisões identificadas. Recalcular as expectativas conforme a seção 5 em cada produção. Usar os casos pertinentes ao risco da mudança, sem repetir automaticamente as variantes do ensaio.

## 10. Git, memória das decisões e entrada do agente

Quando houver autorização para produzir no repositório, conferir estado inicial e alterações alheias. Delimitar caminhos editáveis e manter os demais em leitura. Preferir branch própria para construção ou risco compartilhado. Não presumir permissão para escrever diretamente em `main`, publicar ou integrar. Separar commits por intenção verificável, revisar o diff e preservar histórico e fontes. Não misturar correção local com reorganização do acervo.

Preservar, em registro único ou por referências recuperáveis, a unidade e a mudança, o contrato, revisões autorizadas dos mestres, base e paginador, CSS local, componentes, recursos, fontes efetivas, ambiente, navegador e versão, gerador e derivados identificados. Vincular métodos, resultados, cobertura, pendências, pareceres e decisão de aprovação à revisão correspondente. Evitar duplicar informação já preservada com acesso estável.

**Reconstrução e reemissão.** Para reconstruir dos mestres e repetir os controles, preservar também os conversores e verificadores efetivamente utilizados, respectivas revisões, dependências, versões, configuração e instruções de execução. Verificar se o código pode ser recuperado. Um identificador isolado não garante disponibilidade. Reemitir um HTML já composto exige os recursos e o ambiente de impressão, mas não reproduz a conversão. Declarar qual etapa ficou irrecuperável e por quê. No ensaio, a lacuna dos dois scripts descritos no 02, §6, limita a reconstrução e a repetição dos testes originais.

**Sincronização posterior.** O `AGENTS.md` consultado ainda remete a regras antigas e à construção V2.0. Para a V5.0, conferir as autoridades do 01, §2, em `referencias/v5.0/fontes/` e `regras/v5.0/`. Localizar as normas históricas em `regras/v4.0/`. O `README.md` e o `VERSOES.md` refletem a geração 3.1. Uma omissão não autoriza reabertura. Após aprovação, sincronizar esses pontos de entrada mediante intervenção própria.

## 11. Destino das decisões herdadas

| Patrimônio anterior | Tratamento na V5.0 |
|---|---|
| 01 e 02 antigos | Preservar autoridade, fidelidade e proporcionalidade. Condensar taxonomia no novo 01 e reformular a unidade editorial em torno do Tópico. |
| 03 e 04 antigos | Preservar DOM, A4 e funções comprovadas. Manter valores no CSS e comportamento no código. Reunir contratos no novo 02. Conservar painéis especializados como precedentes históricos. |
| 05 e 06 antigos | Substituir a sequência anterior de entregas intermediárias separadas por um contrato proporcional. Integrar delegação, preflight e congelamento neste fluxo. |
| Repetições técnicas | Transferir progressivamente conversões e verificações para código após implementação e testes. Até lá, conservar controles explícitos e registrar quando forem manuais. |

A transição se aplica a novas produções autorizadas. Os textos de construção matemática continuam responsáveis pela autoria e os documentos históricos continuam disponíveis para interpretar as edições de origem.
