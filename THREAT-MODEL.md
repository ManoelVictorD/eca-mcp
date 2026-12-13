# THREAT-MODEL.md — eca-mcp

> Baseline `~/workspace/seguranca-baseline-projetos.md` (A1–A54 + controles
> MCP M1–M8). Categoria: **servidor MCP (Python, dado público) + demo
> estática no Pages**. Seção 1 integral + MCP + seção 3. Seção 2 (back-end
> com dados de usuário) **não se aplica**: sem conta, banco ou dado de
> usuário — e, por desenho, **sem nenhum dado de criança/adolescente**.

## 1. O que é (e o que não é)

| Aspecto | Estado |
|---|---|
| Servidor MCP (stdio + SSE + Streamable HTTP) | Sim — 8 tools, só leitura da base curada |
| Dado de usuário / de criança ou adolescente | **Não há** — nenhuma tool tem campo para nome, documento, foto, biometria ou nascimento (testado no schema MCP) |
| Autenticação / OAuth | Não há — M7 N/A (só dado público; HTTP só em localhost) |
| Banco / upload / execução de código externo / rede de saída | Não há — base JSON versionada local; servidor nunca busca URL externa |

## 2. Atores e superfícies

| Ator | Superfície | Controle |
|---|---|---|
| Cliente MCP (agente) | Argumentos arbitrários nas 8 tools | M1 Pydantic; M2 rate limit 120/min/tool; M3 teto 1 MB; fuzz de argumentos (Atheris + Hypothesis) |
| Conteúdo da base + termo de busca | Texto que chega ao modelo | **M4 prompt injection:** saída marcada como DADO, nunca instrução; linhas-instrução citadas/neutralizadas; termo ecoado sanitizado |
| Item sem fonte confirmada | Virar "fato" na resposta | Status `a_verificar` filtrado de busca/checklist/métodos; só rotulado em `eca_base_info`; checklist só cita confirmados (validado na carga) |
| Usuário da demo | Pages + explorador | CSP via meta (sem `frame-ancestors` na meta), frame-buster, sem `innerHTML` com dado, console 0 (A39), sem analytics/cookie |
| Supply-chain / CI | Dependências e Actions | pip-audit + Trivy + Socket; Actions por SHA + `actions.lock` (transitivas); zizmor; sem `pull_request_target`; `persist-credentials: false`; permissões mínimas; timeout em todo job |

## 3. Decisões de desenho

1. **Sem autenticação (M7 N/A):** só dado público; HTTP/SSE só em localhost — expor exige proxy autenticado (README/`__main__.py` recusam host externo).
2. **Base curada versionada, não fetch em tempo real:** fonte+data+versão por item; atualização assistida e validada (`update_snapshot.py` + `check_data.py`). Buscar gov.br em runtime traria SSRF e dado sem versão.
3. **Procedência dura:** `confirmada` exige URL HTTPS + data; `a_verificar` nunca é fato. Resumos são paráfrases próprias — nada aqui é parecer jurídico.
4. **Sem dado de criança por construção:** o schema das tools não tem onde colocar dado pessoal; a demo não coleta nada.
5. **Checklists derivados e citados:** cada item do checklist aponta o registro-fonte confirmado; tipo fora da lista não é inventado (enum fechado).

## 4. Baseline — evidência

| Itens | Status | Evidência |
|---|---|---|
| A1/A5/A42/A45/A51 segredos | ✅ | Gitleaks histórico completo + trava A51 (`[extend] useDefault=true`, sem allowlist); TruffleHog verificado; pre-commit; secret scanning + push protection no repo |
| A2/A14/A32/A36/A47 dependências | ✅ | pip-audit + Trivy bloqueantes; pins exatos; Python 3.12.16; Socket Firewall; Dependabot alerts+security updates |
| A3/A19/A30 SAST/OWASP | ✅ | CodeQL security-extended + Semgrep ERROR, SARIF; Bandit; mapa: Injection→M1/M4, Supply Chain→A2/A17/A34, Misconfiguration→A7/A39, Logging→A11 |
| A4/A15/A16/A17/A18/A23/A34 repo/CI | ✅ | Dependabot (pip+actions); branch protection só status checks, sem PR obrigatório; dependency review; SHA pins + actions.lock; Scorecard; permissões mínimas; timeouts |
| A6/A7/A39/A43/A50 site | ✅ | HTTPS; CSP meta + frame-buster (Pages sem header); console 0 verificado; ZAP DAST (gate HIGH); `security.txt` |
| A8–A11/A20–A22 entrada/erro/log | ✅ | Erro genérico; Pydantic; resiliência testada; sem log de busca; teto 1 MB; teste adversário |
| A12/A13/A25/A26/A28 | ✅ | CI verde no HEAD (verificado por API); README+SECURITY; SBOM Syft; plano de incidente no SECURITY; uptime horário + ZAP/TruffleHog semanais |
| A24/A27/A29/A31/A33/A37/A38/A40/A41/A48/A52/A53 | N/A | Sem Docker, domínio próprio, PWA, Supabase, descompactação, modelo de ML ou dev-server exposto; conta/estação do operador fora do escopo do repo |
| A35/A44 | ✅ | Sem bot/App com escrita; private vulnerability reporting habilitado |
| A46 fuzzing | ✅ | Atheris sobre argumentos das tools + validador + sanitização; Hypothesis nos testes |
| A49 canary | ⚠️ tentado 13/12 | Sondagem ao serviço de canary retornou 405 (plantio exige formulário interativo); 1 tentativa feita, sem reutilizar token de outro projeto e sem acessar URL canary. Replantar quando houver rota não interativa. |
| A54 auditoria cética | ✅ | Achados do build conferidos contra fonte: itens sem confirmação viraram `a_verificar`, não fato |
| M1–M6/M8 MCP | ✅ | Validação, rate limit, teto, anti-injection, localhost, sem dado de usuário, SDK MCP atual pinado |
| M7 OAuth | N/A | Sem OAuth (só dado público) |

## 5. Riscos aceitos (gatilho de revisita)

| Risco | Por quê | Revisita |
|---|---|---|
| Base curada, não tempo real | Guia não tem API oficial; versão+fonte é o desenho honesto | ANPD publicar API/feed ou novo despacho |
| Checklists derivados para 7 tipos | Cobrem os exemplos do guia com citação por item | Novo tipo demandado ou guia complementar |
| A49 sem token plantado | Rota interativa travou na tentativa única | Rota programática disponível |

## 6. Auditoria

- Pré-publicação (13/12/2026): testes locais + E2E MCP real, console 0, CI verde no HEAD verificado por API após o push.
