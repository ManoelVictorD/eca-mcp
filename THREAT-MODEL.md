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

- **Canary token (A49) PLANTADA 13/12/2026:** https://canarytokens.com/terms/traffic/loa31dckifhdzz5bd0asf1fb3/contact.php — alerta para o e-mail de monitoramento do mantenedor se acessada. Tipo URL (nunca credencial); nunca acessada por nós.

## 5. Riscos aceitos (gatilho de revisita)

| Risco | Por quê | Revisita |
|---|---|---|
| Base curada, não tempo real | Guia não tem API oficial; versão+fonte é o desenho honesto | ANPD publicar API/feed ou novo despacho |
| Checklists derivados para 7 tipos | Cobrem os exemplos do guia com citação por item | Novo tipo demandado ou guia complementar |
| A49 canary | ✅ PLANTADA 13/12/2026 | https://canarytokens.com/terms/traffic/loa31dckifhdzz5bd0asf1fb3/contact.php — alerta ao e-mail de monitoramento; tipo URL, nunca credencial |

## 6. Auditoria

- Pré-publicação (13/12/2026): testes locais + E2E MCP real, console 0, CI verde no HEAD verificado por API após o push.
