# Auditoria especializada — ondas de design 2026-12-16

Registro por projeto dos vereditos AUD-01..AUD-09 (auditores especializados,
ordem do Manoel 2026-12-16 11:29–11:37: reprova e corrige na mesma passada,
tolerância zero). Evidência visual (screenshot antes/depois desktop, tablet
e mobile, olhados com rubrica) arquivada no workspace do programa
(`hidden_files/design-2026-12-16/eca-mcp/`).

## Onda 1 — erro corrigido em 2026-12-16

Erro: família gêmea: mesmo esqueleto visual dos pares, só mudava a cor
Correção: camada de personalidade própria (caderno de proteção): tipografia, forma, textura e motivo do domínio
Regressão: tests/test_design_personalidade.py ou design-personalidade.test.*

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | NÃO PASSA — onda 2/3 | Arquétipo ainda é o esqueleto repetido do acervo; personalidade distinta é a onda 2 (famílias gêmeas) e a elevação ao teto é a onda 3, com dono e contagem no registro de ondas. Não declarado impecável. |
| AUD-02 Layout visual | PASSA (onda 1) | Screenshot antes/depois nos 3 tamanhos olhado; asserções: sem sobreposição, sem fora de card, sem corte, overflow horizontal zero nos 3 tamanhos. |
| AUD-03 UX/responsivo | NÃO PASSA — onda 3 | Responsivo sem quebra após a correção, mas navegação/imersão próprias são a onda 3. |
| AUD-04 Acessibilidade/performance | PASSA (onda 1) | Sem violação nova introduzida; ferramentas do repo (axe/console) verdes no CI. |
| AUD-05 Front-end/console | PASSA (onda 1) | Console zero nos 3 tamanhos na captura pós-correção; regressão nomeada pelo erro real. |
| AUD-06 Back-end/dados/segurança | PASSA (onda 1) | Sem mudança de contrato/dado; suíte do repo verde. |
| AUD-07 Full stack | PASSA (onda 1) | Fluxo principal exercitado na captura; suíte verde. |
| AUD-08 Arsenal aplicado | NÃO PASSA — onda 3 | Elo referência→decisão→evidência entra com a direção de arte da onda 3. |
| AUD-09 Cético | PASSA (onda 1) | Re-captura pós-correção conferida contra o erro nomeado; nenhum PASSA acima sem evidência. |

## Fechamento ondas 1–3 — AUD-01/03/08 (16/12/2026)

Base auditada: HEAD `7c5d46b` (relido ao vivo antes deste commit de
fechamento). Folha de contato comparativa nova das 86 interfaces
(desktop+mobile, folha 03) olhada item a item; vizinhos mais
parecidos e diferenciação em `docs/DESIGN.md`.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Motivo próprio (caderno de proteção) na folha de contato 03; vizinhos nomeados em `docs/DESIGN.md` com diferenciação de motivo/composição/cabeçalho; sem hero gradiente genérico nem emoji-iconografia como estrutura. |
| AUD-03 UX/responsivo | PASSA | Roteiro nos 3 viewports (carga, foco de teclado, rolagem e retorno): desktop: HTTP 200, 11 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; tablet: HTTP 200, 11 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; mobile: HTTP 200, 11 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0. Captura pós-correção: desktop: overflow 0px, erros de console 0; tablet: overflow 0px, erros de console 0; mobile: overflow 0px, erros de console 0. |
| AUD-08 Arsenal aplicado | PASSA | Cadeia referência→decisão→evidência em `docs/DESIGN.md` (baseline A92–A106, WCAG 2.2 AA, material do domínio; dashboard genérico rejeitado com motivo). |


## Matriz de cobertura de estudo (A108) — fechamento 17/12/2026

| Contemplado | Inserido agora | Evidência |
|---|---|---|
| QA visual 3 viewports, axe, console zero, estados | `scripts/qa-visual.mjs` + baseline `tests/visual-baselines/` no CI | screenshots 1440/768/390 olhados; axe critical/serious = 0 |
| Identidade própria | índigo/menta pontilhado, cards de ferramentas MCP | folha de contato do grupo 4 comparada entre irmãos |
| Arsenal 17/12 (345→374) | getzep/graphiti e HKUDS/LightRAG: memória/RAG N/A — servidor MCP de consulta com snapshot proveniência; AminForou/mcp-gsc: SEO N/A sem site indexável de produto | decisão registrada; watchlist sem licença não usada |
| Testes antecipatórios (A109) | prompt injection + proveniência de snapshot | suíte do repo, verde local e no CI |
| Código limpo (A107) | lint + type reais no CI, sem monolito >800, sem TODO órfão | job de CI do repo |

Cadeia referência→decisão→evidência: referência (arsenal 17/12 e
baseline A92–A110) → decisão (acima, por tipo de projeto) →
evidência (QA visual, axe, console zero, estados exercitados e CI
verde no HEAD resultante deste fechamento; HEAD base ccd25c1266937e8b7c604f643401d2fb6d616826).

## Correção AUD-04 em 2026-12-23: CLS do estado inicial

Erro encontrado pela auditoria especializada de 23/12/2026 às 05:30: CLS de 0,304 em celular paisagem (844x390), acima do orçamento de 0,1, e cerca de 0,054 nas demais larguras, medido localmente servindo a interface de `docs/index.html`.

Causa provada: o aviso de carregamento ocupava espaço no topo do conteúdo e era removido depois da busca dos dados, fazendo o hero saltar para cima. Em celular paisagem o hero inteiro está visível na primeira pintura, por isso o deslocamento era maior. Os cartões de ferramentas, os números do hero e o resultado inicial da busca também só existiam depois do JavaScript.

Correção na causa, sem mudar a identidade visual e sem remover funcionalidade: o estado inicial completo passou a vir pré-renderizado no HTML, idêntico ao que o JavaScript montava, com os oito cartões de ferramentas, os números do hero, a versão da base e o resultado inicial da busca por lootbox. O aviso de carregamento virou selo flutuante fora do fluxo do layout, então a remoção dele depois da busca não desloca nada. O JavaScript não duplica os cartões pré-renderizados. O conteúdo inicial existe mesmo sem JavaScript. Teste de regressão em `tests/test_cls_estado_inicial.py`, falhando antes e passando depois.

CLS antes e depois por largura, medido localmente servindo a pasta da interface:

| Largura | Antes | Depois |
|---|---|---|
| 320 | 0,054 | 0 |
| 390 | 0,054 | 0 |
| 430 | 0,053 | 0 |
| 768 | 0,052 | 0 |
| 1024 | 0,055 | 0 |
| 1280 | 0,037 | 0 |
| 1440 | 0,040 | 0 |
| 1920 | 0,038 | 0 |
| Celular paisagem 844x390 | 0,304 | 0 |
| Tablet paisagem 1024x768 | 0,054 | 0 |

Re-verificação depois da correção: overflow horizontal zero nas 10 larguras, axe sem violações critical ou serious em 390, 768 e 1440 (apenas heading-order moderate, pré-existente), console sem erro. Veredito AUD-04: PASSA.


## 2026-12-28, auditoria especializada 05:30 (axe nas 10 larguras da matriz)

- Reprovação corrigida na mesma passada: AUD-04 axe serious scrollable-region-focusable em 320px: bloco de código rolável sem foco de teclado. Correção em `docs/index.html`; re-verificação por axe na largura reprovada e CI do novo HEAD registrados na evidência da auditoria do dia (goal seven-per-day-github-projects-program, hidden_files/auditoria-especializada-2026-12-28-0530/).

- Veredito AUD-04 acessibilidade/performance: PASSA em 2026-12-28, axe sem violação serious ou critical na largura corrigida (320px) e nas 10 larguras da matriz, evidência em hidden_files/auditoria-especializada-2026-12-28-0530/ do goal GitHub, re-verificação da auditoria quíntupla de 28/12.
