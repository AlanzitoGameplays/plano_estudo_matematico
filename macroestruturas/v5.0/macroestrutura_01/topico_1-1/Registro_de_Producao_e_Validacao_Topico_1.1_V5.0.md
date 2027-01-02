# Tópico 1.1 — Linguagem e Lógica Matemática
## Registro de produção e validação · V5.0 · Revisão 1

**1 de janeiro de 2027 · Definitivo e congelado · Revisão 1.** Primeira edição regular integrada da Macroestrutura 1. A revisão validada em 29 de dezembro de 2026 recebe aceite no encerramento da Macroestrutura 1, autorizado pelo responsável após parecer favorável. Os três pareceres permanecem vinculados aos arquivos identificados neste registro.

[PDF oficial](Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.pdf) · [HTML](Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.html) · [CSS](Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.css)

| Região | Páginas | Divisões internas |
|---|---|---|
| Capa institucional | 1 | Identificação, conteúdo da edição e revisão |
| Texto Teórico | 2–19 | Partes em 2, 3, 7 e 12. Investigação em 17–19. Referências em 19 |
| Texto Prático — Exercícios | 20–29 | Movimentos em 20, 21, 23, 25 e 28 |
| Gabarito comentado | 30–40 | Movimentos em 30, 31, 33, 35 e 38. Referências em 40 |

### Autoridades e revisão

Branch local `feat/v5.0-topico-1.1-producao-editorial` baseada no commit `9b7633707df9dfcc087797790f0b47a5e893962c` do repositório AlanzitoGameplays/plano_estudo_matematico. A branch anterior não continha os mestres regulares. Os arquivos locais coincidentes do precedente foram conferidos antes da troca. O ZIP e a cópia teórica experimental de nome alternativo foram preservados. Nenhuma alteração em arquivos rastreados, no remoto ou na infraestrutura compartilhada.

Objetos obtidos com Git. Os caminhos do repositório na revisão de partida identificam as entradas. Os identificadores dos derivados identificam o conteúdo local, sem implicar commit.

| Entrada | Blob |
|---|---|
| Texto Teórico, aprovado em 27/12, em fontes | `07bbe8abbab43c3ae29d27ae1b2b4be7444ae1a8` |
| Texto Prático, aprovado em 28/12, em fontes | `739b14aecd229db8579a3823643a9aa4ba3072b9` |
| Arquitetura Matemática, em fontes | `061b6236f5f22cb3e7be50f3badb1a32e742abc7` |
| 01 Diretrizes Editoriais | `6ff6b8c92e91429d5eb9d91f9ee27bb99646bb2a` |
| 02 Sistema Técnico e Componentes | `f44b3ad669a9bf5e628bafd92e22128e0f3598c6` |
| 03 Produção e Validação | `04e7e25a8d0ac52d2b2760712f5bf5fcd39cd431` |
| Prompt-Mestre do pedido, anexo externo | `926ca1322f1998de3b344c0f1cacae3efef7c4c4` |
| B1 HTML e paginador embutido | `e6c1c6bce8ee6e9f6a492505c42a8dabf06b6217` |
| B1 CSS | `3d480c392482123f715b723b77207ec08dc9cc9f` |
| Gerador BAT V4 corrigido 90s | `6754ae0e19fb2e02f39df28ea472e2b1dbc99dc4` |

As três normas pertencem a `regras/v5.0/`. Na mesma revisão foram consultados os recortes editoriais do Plano V5.0 em `referencias/v5.0/fontes/`, das Estruturas Canônicas V2.0 e das Diretrizes de Construção Teórica e Prática V4.0. A arquitetura registra a situação anterior à aprovação da prática. A revisão prática indicada pelo contrato já está disponível. Somente os mestres alimentam o miolo. A identificação de ambos foi consolidada na capa.

### Decisões de produção

O precedente em `referencias/v5.0/topico_experimental/` inclui os instrumentos recuperáveis nesta revisão, apesar da ressalva histórica do Documento 02. Foram adaptados localmente compor.py e conferir.py, respectivamente `73164dfd292433a72599fae1592dec886610e760` e `ab074f784f84fc026a88f7f6e68dd4599c76de57`. O gerador da edição lê diretamente B1 e os mestres regulares. Nenhum conteúdo experimental é necessário à reconstrução.

- **Infraestrutura herdada.** B1 fornece geometria A4, capa, paleta, cabeçalho, rodapé, tabela genérica e script de paginação. Margens superior, direita, inferior e esquerda de 12, 17, 7 e 20 mm. Corpo Georgia 10 pt, entrelinha 1,39, coluna única. Três fluxos com início em folha nova. Títulos das Partes em 16,5 pt com quebra natural. A numeração e o agrupamento de 50 itens em dez páginas de tentativa permitem consulta sem folha extra de sumário.
- **Reutilização local.** Os estilos em `.topico-1-1` retomam as tabelas por função, as remissões discretas, as expressões em linha e as estruturas MathML do ensaio. Marcadores reservados aos grandes destinos. A investigação pertence à Parte IV. As modalidades A, B e C são subtítulos locais. Os créditos permanecem associados aos textos de origem.
- **Adaptação.** Cada expressão tem LaTeX recuperável em `data-tex`. O conversor cobre os comandos efetivamente encontrados, índices e potências de um caractere, existência única, alinhamentos de duas e quatro colunas e rótulos romanos. Comandos desconhecidos geram erro. As listas da questão e resolução 9 preservam a ordem e a profundidade por listas HTML aninhadas. A tabela de níveis da Parte II permanece suficiente. Não houve necessidade de SVG. A lista numerada de 27 segue o fluxo vertical.
- **Particularidades.** Células da questão 3 com altura de 9 mm. Grades de 38 e 40 com marcas e pontos uniformes. Acordos locais de paginação unem dados, fórmulas e instruções. As tabelas são pequenas e nenhuma precisou de fragmentação. O mecanismo de agrupamento de B1 conta irmãos sem encadear pedidos internos. A composição calcula as dependências antes de emitir a contagem.
- **Limite de reutilização.** O conversor depende da sequência das tabelas, dos títulos, dos tipos de índice e da sintaxe destas fontes. O tratamento de árvores e a verificação de navegação podem servir a outros tópicos após testes próprios. Um mecanismo comum de prontidão e uma suíte geral continuam propostas. Nenhuma promoção foi feita.

### Controles e pareceres

**Matemática — favorável.** Leitura e confronto dos mestres, com atenção à passagem de atribuições para valorações, à direção das garantias, ao contraste entre instância, domínio e consequência, à captura, à vacuidade e às três modalidades do jogo. Os argumentos permanecem discursivos. A modalidade A exige o alvo N + 1 pelas extremidades e constrói o complemento. B acrescenta a paridade de N. C exige N = 1 e alvo 2. Como regressão adicional foram testados tamanhos de 1 a 15 e alvos de 1 a 2N + 1. A validade geral decorre dos argumentos do mestre.

A negação da escolha dependente na página 16 conserva a conjunção sob a negação e a passagem à disjunção de falhas. O mestre já eliminou o fechamento excedente. As fórmulas das páginas 18 e 19 mantêm seus colchetes legítimos. Não houve correção na autoria.

O confronto de questões e gabarito incluiu hipóteses, alternativas e exaustão. Controles computacionais adicionais em `conferir.py` verificaram tabelas de conectivos, maioria e condicionais, os grupos mínimos de 27 e 28, os cinco critérios de 30, os nove reparos de custo dois em 38 e as 512 grades de 40. Confirmaram-se os custos 1, 3 e 2 e a impossibilidade de VVVF. Em 44 os totais possíveis são 0 e 1. Na questão 50, duas consultas distinguem no máximo quatro sequências. A tabela de consultas 2, 3 e 4 distingue as cinco posições. A prova de separação de qualquer par termina na página 40. As enumerações complementam a revisão dos argumentos.

**Técnica — favorável.** Inventário recalculado nas duas revisões autorizadas.

| Unidade | Teoria | Prática com gabarito | Total |
|---|---:|---:|---:|
| Expressões com origem LaTeX e MathML | 532 | 652 | 1.184 |
| Dessas, em destaque | 32 | 10 | 42 |
| Tabelas HTML | 11 | 16 | 27 |

Quatro Partes, três modalidades, cinco movimentos em cada área prática, 50 questões e 50 resoluções na distribuição 6, 12, 11, 14 e 7. Seis tabelas nos enunciados e dez no gabarito. Conferidos sequência textual normalizada, ênfases, subitens, células, profundidade e ordem dos nove nós de cada árvore, comandos e delimitadores, índices, expoentes, operadores, origem integral de cada expressão e vínculos bibliográficos. A fonte HTML e o DOM paginado apresentaram os mesmos filhos serializados na mesma ordem. Medição no Chrome em modo de impressão após prontidão das fontes e repetição após 250 ms. Sem alteração nas medidas coletadas, erros de carregamento, páginas vazias, títulos isolados, sobreposições de unidades ou excessos detectados.

O BAT produziu um PDF novo em destino livre em 29/12/2026 às 20h09 UTC. Confirmados Windows 11 build 26300, Google Chrome 159.0.8154.113 em Program Files, Skia/PDF m159, PDF 1.4, 40 páginas A4, 2.447.805 bytes. Fontes presentes e incorporadas no arquivo — Arial regular e negrito, Georgia regular, negrito e itálico, Cambria Math e Segoe UI Symbol. O cotejo ordenado do miolo extraído com o HTML coincidiu em 88.076 caracteres após NFKC, minúsculas, remoção de espaços e de cabeçalhos e rodapés, contando a numeração automática de 27. Esse cotejo não mede posição de índices ou alinhamento. Conferidos separadamente os cinco endereços bibliográficos distintos, sem testar a disponibilidade dos sites.

Níveis, ordem, títulos e páginas dos 20 marcadores coincidem com o DOM. Os 100 vínculos internos chegaram aos destinos nomeados previstos na inspeção estrutural. No leitor integrado do Chrome, em modo sem janela, foram acionados os três marcadores principais e clicadas as remissões nos dois sentidos dos 50 pares. A posição da chegada foi comparada ao item correspondente. Os demais 17 marcadores receberam conferência estrutural.

**Editorial — favorável.** Percurso visual geral das páginas 1–40 em ordem, por miniaturas. Ampliações nas páginas 5, 6 e 9 para alinhamentos e regimes de garantia, 14 e 16–19 para unicidade, negações e jogo, 20–29 para a tabela de trabalho, a árvore, as substituições, os laudos, as matrizes, a margem final e a investigação de 50, e 31, 32, 35–40 para respostas e transições. As questões 39, 46 e 50 preservam as construções e escolhas do leitor. A página 29 dedica o espaço restante à última investigação sem pautar ou sugerir uma estratégia. Na página 28 a última linha ficou próxima ao rodapé, sem contato ou perda de leitura.

Na primeira distribuição a construção do complemento ficou afastada de sua verificação, a conclusão de C da comparação de somas, a condicional de 22 das premissas e o critério de 50 dos exemplos finais. Os vínculos entre irmãos foram ajustados antes da emissão. A paginação e os controles foram repetidos. Não se identificou falha impeditiva, defeito local real em aberto ou necessidade de intervenção sistêmica. A avaliação é digital. Não houve impressão física, teste de aprendizagem ou certificação de acessibilidade em leitores de tela.

### Reprodução e identificação final

Na pasta da unidade, com Python 3.14.7, Beautiful Soup 4.15.0, Playwright 1.62.0 e PyMuPDF 1.28.2. A conversão usa apenas a biblioteca padrão. O teste funcional requer Chrome com leitor interno em português do Brasil e depende da interface dessa versão. Preservar a emissão auditada e executar em cópia com destino livre, mantendo a árvore do projeto. Os links bibliográficos não são dependências da renderização.

```powershell
$env:PYTHONUTF8 = '1'
python -B producao/compor.py
python -B producao/conferir.py
& ../../../../ferramentas/GERAR_PDF_PADRAO_V4_CORRIGIDO_90S.bat (Get-Item ./Topico_1.1_Linguagem_e_Logica_Matematica_V5.0.html).FullName
python -B producao/conferir.py pdf
python -B producao/navegar.py
```

| Artefato R1 | Identificador Git do conteúdo |
|---|---|
| HTML | `546e7075cbb2ba45a497cea2aeb141638cffbeb1` |
| CSS | `75b6b7e3414094e6768252a22e61f385af7809fa` |
| PDF | `6a13987864bdef7c99b23ce529ea72f9e7081151` |
| producao/compor.py | `6997081b10b7662eac424c6438c3d372a62865da` |
| producao/conferir.py | `e50b975ff19027d6a6f0eae3139ddb9ca9bcb069` |
| producao/navegar.py | `afd5170027afbae430d1c2adf7f2a8bd9e8a8445` |

Uma reemissão pode mudar metadados e identificador. O parecer é específico à emissão registrada. A aprovação definitiva e o congelamento desta revisão foram registrados em 01/01/2027. Os derivados publicados permanecem byte a byte inalterados; a identificação da capa conserva o estado da emissão auditada.
