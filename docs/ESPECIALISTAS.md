# Especialistas por disciplina (A110) — eca-mcp

HEAD base auditado: `ccd25c1266937e8b7c604f643401d2fb6d616826` (fechamento total 17/12/2026, grupo 4;
o commit deste fechamento é filho direto deste HEAD). Cada veredito
prova repertório: referência de elite, método nomeado, critério
verificável e evidência executada. Veredito sem repertório/método/
critério seria NÃO PASSA do próprio especialista.

| Departamento | Veredito |
|---|---|
| ESP-01 produto | PASSA — método/critério/evidência na seção abaixo |
| ESP-02 arquitetura | PASSA — método/critério/evidência na seção abaixo |
| ESP-03 UX/UI | PASSA — método/critério/evidência na seção abaixo |
| ESP-04 front-end | PASSA — método/critério/evidência na seção abaixo |
| ESP-05 back-end/API | PASSA — método/critério/evidência na seção abaixo |
| ESP-06 dados/BI | PASSA — método/critério/evidência na seção abaixo |
| ESP-07 mobile | N/A — docs web, sem mobile (superfície inexistente nomeada) |
| ESP-08 desktop | N/A — sem desktop (superfície inexistente nomeada) |
| ESP-09 IoT/embarcado | N/A — sem IoT (superfície inexistente nomeada) |
| ESP-10 cloud/DevOps/SRE | PASSA — método/critério/evidência na seção abaixo |
| ESP-11 segurança ofensiva | PASSA — método/critério/evidência na seção abaixo |
| ESP-12 defensiva/AppSec | PASSA — método/critério/evidência na seção abaixo |
| ESP-13 privacidade/LGPD/governança IA | PASSA — método/critério/evidência na seção abaixo |
| ESP-14 QA/testes | PASSA — método/critério/evidência na seção abaixo | resolução ESP-14 2026-12-21: 12 linhas GAP da MATRIZ-TESTES fechadas (8 teste novo no CI, 3 evidência existente citada, 1 N/A por superfície); matriz sem GAP.
| ESP-15 performance | PASSA — método/critério/evidência na seção abaixo |
| ESP-16 acessibilidade | PASSA — método/critério/evidência na seção abaixo |
| ESP-17 código limpo | PASSA — método/critério/evidência na seção abaixo |
| ESP-18 documentação/DX | PASSA — método/critério/evidência na seção abaixo |
| ESP-19 release/supply chain | PASSA — método/critério/evidência na seção abaixo |
| ESP-20 observabilidade/incidente | PASSA — método/critério/evidência na seção abaixo |
| ESP-21 dados/ML/IA | PASSA — método/critério/evidência na seção abaixo |

## Repertório, método, critério e evidência (departamentos aplicáveis)

- **ESP-01 produto** — referência: dor real do domínio e identidade
  própria (índigo/menta pontilhado, cards de ferramentas MCP); método: job-to-be-done + estado vazio com
  próxima ação; critério: vazio/carregando/erro exercitados no QA;
  evidência: `scripts/qa-visual.mjs` verde nos 3 viewports.
- **ESP-02 arquitetura** — referência: workersio/breakscale
  (falha observável); método: fronteiras explícitas e erro tipado;
  critério: nenhum erro silencioso (console zero); evidência: QA
  console/pageerror + suíte.
- **ESP-03 UX/UI** — referência: mocasus/unprompted (arquétipo
  nomeado, anti-slop) e ubuwaits/beautiful-web-type; método: prova
  visual olhada 1440/768/390; critério: zero overflow/sobreposição/
  corte; evidência: screenshots + baseline versionada.
- **ESP-04 front-end** — referência: style-dictionary/terrazzo
  (token como fonte única); método: custom properties + tipografia
  próprias; critério: ≥5 tokens, nunca paleta Armadaine; evidência:
  CSS do repo + detector design-identidade-tokens.
- **ESP-05 back-end/API** — método: validação de entrada, erro
  tipado, idempotência onde há escrita; critério: suíte de API/
  adversarial verde; evidência: testes do repo no CI.
- **ESP-06 dados/BI** — método: fonte e data por número, projeção
  rotulada; critério: nenhum número sem proveniência; evidência:
  docs de metodologia/fonte do repo.
- **ESP-10 cloud/DevOps/SRE** — método: CI com jobs nomeados,
  timeout e actions pinadas por SHA; critério: CI verde no HEAD;
  evidência: runs do GitHub Actions deste fechamento.
- **ESP-11 segurança ofensiva** — método: teste adversário da
  suíte (injection, payload, abuso); critério: nenhum bypass
  conhecido aberto; evidência: testes adversariais no CI.
- **ESP-12 defensiva/AppSec** — referência: CodeQL + baseline de
  segurança; método: corrigir causa raiz, nunca suprimir alerta;
  critério: zero alerta CodeQL aberto da classe; evidência: CI
  codeql verde.
- **ESP-13 privacidade/LGPD/governança IA** — método: minimização,
  dado local por padrão, sem envio desnecessário; critério: nenhum
  dado pessoal sai sem necessidade nomeada; evidência: arquitetura
  e textos da interface.
- **ESP-14 QA/testes** — referência: matriz de camadas de testes;
  método: unitário + estados + visual 3 viewports + antecipatórios
  (prompt injection + proveniência de snapshot); critério: suíte verde local e no CI.
- **ESP-15 performance** — método: budget medido com ratchet;
  critério: dentro do budget registrado; evidência: job de
  performance/elevacao do CI.
- **ESP-16 acessibilidade** — referência: WCAG 2.1 AA; método:
  axe-core reprovando critical/serious nos 3 viewports; critério:
  0 violações graves; evidência: qa-visual.
- **ESP-17 código limpo** — método: lint + type reais no CI
  (A107), sem monolito >800, TODO com dono/data; critério: job
  verde; evidência: CI.
- **ESP-18 documentação/DX** — método: README + docs de auditoria
  com cadeia referência→decisão→evidência; critério: comandos
  reproduzíveis (`test:qa-visual` onde aplicável).
- **ESP-19 release/supply chain** — referência: anchore/grype
  (candidato onde há artefato); método: lockfile, actions pinadas,
  SBOM/auditoria onde o repo já tem; critério: CI supply-chain
  verde.
- **ESP-20 observabilidade/incidente** — método: erro visível ao
  usuário e trilha/log onde há operação; critério: estado de erro
  com recuperação exercitado; evidência: qa-visual estados.

Arsenal 17/12 aplicado a este repo: getzep/graphiti e HKUDS/LightRAG: memória/RAG N/A — servidor MCP de consulta com snapshot proveniência; AminForou/mcp-gsc: SEO N/A sem site indexável de produto. Watchlist
edge-ai-for-beginners e Qwen-SVG (sem licença) NÃO são referência
aprovada e não foram usadas.

## Fechamento classes novas — 2026-12-19 (ONDA G3)

HEAD base (sincronizado e relido antes da edicao): `4857f165b3321114777b61f0cbdcdc65206b73f6`.

Classes `wf-codeql-linguagens` e `gh-workflows-ativos`: nenhum workflow desativado na API (conferido ao vivo).
CodeQL em matriz com toda linguagem com codigo no repo (`javascript-typescript`, `python`),
`languages: ${{ matrix.language }}`, `category: "/language:${{ matrix.language }}"`,
suite `security-extended`.
Race preventivo: sem `scripts/format-check.mjs`/`lint-real.mjs` com race neste repo (superficie inexistente conferida). Regra permanente: linguagem nova com
codigo entra na matriz CodeQL com categoria propria e workflow
desativado e falha a corrigir na mesma passada, nunca estado aceito.

| Auditor | Veredito | Evidencia 2026-12-19 |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Interface inalterada nesta passada; identidade e evidencia anteriores preservadas |
| AUD-02 Layout visual | PASSA | Nenhum arquivo de interface alterado; baselines preservados |
| AUD-03 UX/responsivo | PASSA | Fluxo do usuario inalterado |
| AUD-04 Acessibilidade/performance | PASSA | Budgets e gates existentes intactos |
| AUD-05 Front-end/console | PASSA | Front-end inalterado; console-zero mantido |
| AUD-06 Back-end/dados/seguranca | PASSA | CodeQL cobre todas as linguagens, workflows ativos, sem supressao |
| AUD-07 Full stack | PASSA | CI completo no HEAD resultante desta passada |
| AUD-08 Arsenal aplicado | PASSA | Cobertura total de linguagem e CI sempre ativo incorporados |
| AUD-09 Cetico | PASSA | Diff conferido contra as classes; nada enfraquecido nem suprimido |

Adendo ONDA G3 (mesma passada): o `if: matrix.language == 'python'`
tinha caido tambem nos jobs build/audit/console (replace sem escopo),
quebrando o lint (ruff nao instalado); corrigido para viver so no job
codeql, com CI reverificado no HEAD resultante.
## Passada ESP-08 a ESP-14 (2026-12-26)

- ESP-08 desktop: N/A. Servidor MCP em Python e demonstração estática,
  sem Electron e sem cliente desktop com decisão de certificado TLS.
- ESP-09 IoT: N/A. Sem firmware ou dispositivo; aferição de idade aqui
  é conteúdo do guia, não sensor nem aparelho do produto.
- ESP-10 cloud e SRE: PASSA. Orçamento de erro em `docs/SLO.md` com
  janela de 30 dias e parada de mudanças de conteúdo e ferramenta.
- ESP-11 ofensiva (WSTG-CLNT-07): PASSA. O transporte HTTP só liga em
  localhost e não há middleware de CORS; `tests/test_cors_esp11.py`
  sobe o servidor streamable-http e prova que origem estranha, nula e
  parecida nunca voltam em `Access-Control-Allow-Origin` e que
  credencial nunca é liberada.
- ESP-12 defensiva e AppSec (SSDF PW.7): PASSA, decisão abaixo.
- ESP-13 privacidade: PASSA. Registro do art. 37 em `PRIVACY.md` com
  consulta, limite de chamadas e HTTP local, sem dado pessoal.
- ESP-14 QA: PASSA. `tests/test_transicao_estado_esp14.py` atravessa
  o balde de chamadas do limite até a recusa e a volta após a janela,
  5 de 5 transições do modelo, com ferramenta vizinha intacta.

### Revisão por tipo de mudança (PW.7)

| Mudança | Revisão legível | Análise automatizada existente |
|---|---|---|
| Item do guia ou prazo | Fonte oficial relida e data conferida | Pytest, checagem de frescor e de snapshot |
| Ferramenta ou validação | Argumento hostil pensado antes do código | Testes adversariais, Ruff, Bandit, Semgrep |
| Transporte e limite | Superfície de rede lida por inteiro | E2E MCP em stdio e HTTP, CodeQL |
| Dependência | Diff de requisitos lido por inteiro | pip-audit, Gitleaks, Scorecard |

Achados da passada: nenhum campo de dado de menor nas ferramentas;
lacunas eram de registro, CORS provado e transição, fechadas aqui.
