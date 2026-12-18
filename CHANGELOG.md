# Changelog — eca-mcp

## [Não publicado]

### Adicionado
- Elevações ESP-01–21 aplicadas (especialistas 2026-12-18): documentação de produto/arquitetura/privacidade/SLO/rollback, release fechada com SBOM e atestação, acessibilidade de teclado, lint/format reais e dependências vigiadas.

## 1.0.0 — 2026-12-13

- Lançamento: servidor MCP (Python, stdio/SSE/Streamable HTTP) do Guia
  Orientativo da ANPD sobre Mecanismos de Aferição de Idade (09/12/2026) e
  do ECA Digital (Lei nº 15.211/2025, Decreto nº 12.880/2026).
- Base versionada `2026.12.13`: 38 itens (35 confirmados com fonte+data,
  3 `a_verificar` fora das respostas como fato).
- 8 ferramentas: buscar requisito, checklist por tipo de serviço, prazos
  (adaptação até 17/03/2027, fiscalização a partir de 18/03/2027), métodos
  e riscos, níveis de risco, seis requisitos gerais, cadeia de
  responsabilidades, info da base.
- Nenhuma tool aceita dado de criança/adolescente (por desenho, testado).
- Proteção contra prompt injection (M4): saída marcada como dado e
  linhas-instrução neutralizadas.
- Demo no GitHub Pages (índigo + verde-menta + branco) com explorador da base.
- CI completo da baseline: testes com E2E MCP real, Gitleaks (A51),
  TruffleHog, pip-audit, CodeQL, Semgrep, Trivy, dependency review, SBOM,
  Zizmor, actions.lock, fuzzing de argumentos, ZAP, uptime, console A39.
