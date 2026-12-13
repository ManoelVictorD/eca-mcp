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

## Cobertura por catálogo de ameaças (A57–A64) — 13/12/2026

Fechamento da auditoria integral: cobertura declarada **por catálogo e por
superfície**, nunca absoluta. Catálogos: OWASP Top10 2025/ASVS 5/API 2023/
LLM+Agentic 2026/MCP, MITRE ATT&CK/ATLAS, CWE Top25 2025, NIST CSF2/SSDF/
AI RMF, CIS v8.1, CISA KEV, STRIDE/LINDDUN, SLSA v1.2, LGPD/ANPD.
Superfície deste repo: mcp, web.
Nível ASVS (A58): L2 (login/dados ou MCP/IA). Achado mapeia ASVS+OWASP+CWE.
Evidência automatizada presente: Gitleaks+TruffleHog `--results=verified,unknown` (action injeta `--fail`; repetir a flag quebra o CLI — provado em log 13/12); SBOM CycloneDX em CI; ZAP baseline agendado; fuzz em CI; uptime horário Pages (A28); console silencioso A39 em CI.
KEV∩inventário (A60): catálogo CISA KEV 2026.12.11 (11/12/2026) × alertas
Dependabot abertos = **0 matches** em 13/12/2026 (alertas abertos: 0).
SLSA (A61): sem release pública binária: N/A registrado (A61); SBOM em CI cobre o inventário. LLM/agente (A59): MCP/IA presente: conteúdo lido é entrada não confiável, allowlist de tools, log de tool-call, eval adversarial nos testes do repo (A59); promptfoo/garak/PyRIT ficam como camada de release.
Humano (A63): callback em número conhecido + dupla aprovação para mudança
sensível; voz/vídeo/rosto não autenticam. Resposta (A64): plano em
`INCIDENT-RESPONSE.md`; tabletop simulado registrado em 13/12/2026,
próximo trimestral até 2027-03-13; restore drill onde houver dados
persistentes (ver exceções/gatilhos neste documento, se houver).
Toda vulnerabilidade, ainda que improvável, entra na matriz ou é N/A por
superfície inexistente — probabilidade baixa nunca exclui ameaça.

| # | Ameaça (catálogo) | Aplicação | Prevenção/detecção/teste/evidência ou motivo do N/A |
|---|---|---|---|
| 1 | Broken Access Control/IDOR/BOLA | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 2 | Misconfiguration/headers/CSP | aplicável | controles da baseline + evidência em CI (ver acima) |
| 3 | Supply chain/pacote malicioso | aplicável | controles da baseline + evidência em CI (ver acima) |
| 4 | Injection | aplicável | controles da baseline + evidência em CI (ver acima) |
| 5 | XSS | aplicável | controles da baseline + evidência em CI (ver acima) |
| 6 | SSRF | aplicável | controles da baseline + evidência em CI (ver acima) |
| 7 | Auth quebrada/credential stuffing | N/A | superfície inexistente neste repo (auth) — nunca por improbabilidade |
| 8 | Phishing/deepfake IA (humano) | aplicável | controles da baseline + evidência em CI (ver acima) |
| 9 | Segredo vazado | aplicável | controles da baseline + evidência em CI (ver acima) |
| 10 | Crypto fraca/JWT | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 11 | Desserialização/upload/path traversal | aplicável | controles da baseline + evidência em CI (ver acima) |
| 12 | XXE/zip-slip | N/A | superfície inexistente neste repo (backend/desktop) — nunca por improbabilidade |
| 13 | Rate limit/custo/DoS | aplicável | controles da baseline + evidência em CI (ver acima) |
| 14 | Prompt injection | aplicável | controles da baseline + evidência em CI (ver acima) |
| 15 | Excessive agency/tool misuse MCP | aplicável | controles da baseline + evidência em CI (ver acima) |
| 16 | Tool poisoning/memória/RAG | aplicável | controles da baseline + evidência em CI (ver acima) |
| 17 | Vazamento prompt/PII em LLM | aplicável | controles da baseline + evidência em CI (ver acima) |
| 18 | Modelo ML malicioso/pickle | N/A | superfície inexistente neste repo (ia/ml) — nunca por improbabilidade |
| 19 | CI/CD poisoning/PPE | aplicável | controles da baseline + evidência em CI (ver acima) |
| 20 | Conta bot/GitHub roubada | aplicável | controles da baseline + evidência em CI (ver acima) |
| 21 | KEV sem patch | aplicável | controles da baseline + evidência em CI (ver acima) |
| 22 | Container/K8s privilegiado | N/A | superfície inexistente neste repo (docker/k8s) — nunca por improbabilidade |
| 23 | Cloud IAM/rede exposta | N/A | superfície inexistente neste repo (cloud/k8s) — nunca por improbabilidade |
| 24 | IoT credencial/OTA/debug | N/A | superfície inexistente neste repo (iot) — nunca por improbabilidade |
| 25 | Mobile storage/pinning | N/A | superfície inexistente neste repo (mobile) — nunca por improbabilidade |
| 26 | Desktop auto-update/segredo binário | N/A | superfície inexistente neste repo (desktop) — nunca por improbabilidade |
| 27 | Insider/offboarding | aplicável | controles da baseline + evidência em CI (ver acima) |
| 28 | Físico: tela/dispositivo | aplicável | controles da baseline + evidência em CI (ver acima) |
| 29 | Privacidade/LGPD/RIPD | N/A | superfície inexistente neste repo (auth/backend/dados) — nunca por improbabilidade |
| 30 | Webhook replay/pagamento | N/A | superfície inexistente neste repo (pagamento) — nunca por improbabilidade |
| 31 | Race/TOCTOU | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 32 | DNS takeover/email spoof | aplicável | controles da baseline + evidência em CI (ver acima) |
| 33 | Localhost/dev server exposto | aplicável | controles da baseline + evidência em CI (ver acima) |
| 34 | Extensão editor/navegador maliciosa | aplicável | controles da baseline + evidência em CI (ver acima) |
| 35 | Malware que chama LLM/agente atacante | aplicável | controles da baseline + evidência em CI (ver acima) |
| 36 | Data poisoning/backdoor | N/A | superfície inexistente neste repo (ia/ml) — nunca por improbabilidade |
| 37 | Roubo de modelo/inferência | N/A | superfície inexistente neste repo (ia) — nunca por improbabilidade |
| 38 | Backup/ransomware/restore | N/A | superfície inexistente neste repo (backend/dados) — nunca por improbabilidade |
| 39 | Log forjado/ausente | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 40 | Licença/acessibilidade/performance | aplicável | controles da baseline + evidência em CI (ver acima) |
