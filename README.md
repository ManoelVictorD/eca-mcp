# eca-mcp — Guia ANPD de Aferição de Idade / ECA Digital para agentes de IA

> **O problema:** em 09/12/2026 a ANPD publicou o Guia Orientativo sobre Mecanismos de Aferição de Idade e o relógio começou a correr — fornecedores têm até **17/03/2027** para se adaptar e a fiscalização começa em **18/03/2027**. O agente de IA que ajuda um produto a se adequar, porém, responde de memória: confunde autodeclaração com verificação, esquece o sinal de idade e inventa prazo.
>
> **A solução:** um servidor MCP (Python) com o guia como **base de conhecimento versionada** — níveis de risco, métodos, os seis requisitos gerais, cadeia de responsabilidades, checklists por tipo de serviço e prazos — **cada item com fonte, data e versão**. Item sem fonte confirmada vai marcado `a_verificar` e **fora das respostas como fato**.

[![CI](https://github.com/ManoelVictorD/eca-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/ManoelVictorD/eca-mcp/actions/workflows/ci.yml)
[![Secret scan](https://github.com/ManoelVictorD/eca-mcp/actions/workflows/secret-scan.yml/badge.svg)](https://github.com/ManoelVictorD/eca-mcp/actions/workflows/secret-scan.yml)
[![ZAP DAST](https://github.com/ManoelVictorD/eca-mcp/actions/workflows/zap.yml/badge.svg)](https://github.com/ManoelVictorD/eca-mcp/actions/workflows/zap.yml)
[![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green.svg)](LICENSE)

Demo: **https://manoelvictord.github.io/eca-mcp/** — catálogo das ferramentas + explorador da base.

## O que o guia fixa (resumo)

- **Risco manda no método:** baixo risco não exige aferição; risco moderado pede classificação indicativa, supervisão parental e segurança por padrão; **alto risco** (conteúdo pornográfico, venda de bebidas alcoólicas, lootboxes) exige **verificação de idade confiável antes do acesso**.
- **Autodeclaração não basta** para conteúdo proibido — e só o número de CPF/RG também não: documento válido não prova que quem informa é o titular.
- **Três métodos:** verificação, estimativa e inferência, combináveis em **aferição em camadas** (começar pelo menor impacto à privacidade). Estimativa só vale como verificação com desempenho testado/documentado, resultado no momento exigido e margem de segurança (buffer).
- **Seis requisitos gerais:** proporcionalidade; acurácia, robustez e confiabilidade; privacidade e proteção de dados; inclusão e não discriminação; transparência e auditabilidade; interoperabilidade.
- **Cadeia em dois níveis:** lojas de aplicativos e sistemas operacionais aferem primeiro e emitem um **sinal de idade** (só o atributo etário — nunca nascimento exato ou identidade); os demais fornecedores processam o sinal sem se eximir de responsabilidade. Divergência: prevalece a menor idade; contestação sempre assegurada.
- **Idade não é identidade:** só o atributo necessário, eliminação imediata e irreversível de imagens/documentos/biometria, vedado uso secundário e perfilamento publicitário de crianças e adolescentes.

## As 8 ferramentas

| Tool | O que faz |
|---|---|
| `eca_buscar_requisito` | Busca na base (só itens confirmados), com filtro por categoria. |
| `eca_checklist_servico` | Checklist de adequação por tipo de serviço: loja de apps/SO, rede social, jogo, jogo com lootbox, comércio eletrônico, produto/conteúdo proibido para menores, serviço de baixo risco. |
| `eca_prazos` | Adaptação até 17/03/2027, fiscalização a partir de 18/03/2027, marcos e contagem de dias. |
| `eca_metodos_afericao` | Verificação, estimativa e inferência — com riscos e mitigações por método. |
| `eca_niveis_risco` | Baixo, moderado e alto risco, e como avaliar. |
| `eca_requisitos_gerais` | Os seis requisitos gerais dos mecanismos. |
| `eca_cadeia_responsabilidade` | Dois níveis de responsabilidade e o sinal de idade. |
| `eca_base_info` | Versão, fontes, diff e itens `a_verificar` (rotulados — não são fato). Use antes de responder. |

**Nenhuma tool aceita dado de criança ou adolescente** — não há campo para nome, documento, foto, biometria ou data de nascimento, por desenho (testado).

## Instalação e conexão

```bash
pip install -e .          # a partir do código
python -m eca_mcp         # stdio (padrão)
python -m eca_mcp --transport sse --port 8000
python -m eca_mcp --transport streamable-http --port 8000
```

Cliente MCP (ex.: Claude Desktop, stdio):

```json
{
  "mcpServers": {
    "eca-mcp": {
      "command": "python",
      "args": ["-m", "eca_mcp"],
      "cwd": "<caminho do repositório>"
    }
  }
}
```

### Exemplo

> "Nosso jogo vai ter lootbox. O que o guia exige e até quando?"

O agente chama `eca_checklist_servico(tipo_servico="jogo_com_lootbox")` e `eca_prazos` — e responde com fonte e data: alto risco, verificação confiável antes do acesso, autodeclaração vedada, adaptação até 17/03/2027, fiscalização a partir de 18/03/2027.

## A base — versionada e com procedência

[`data/`](data/README.md): 38 itens na versão `2026.12.13` — **35 confirmados** (fonte + data em cada um) e **3 `a_verificar`** (extensão do guia, sanções específicas e gratuidade do sinal — sem fonte confirmada nas fontes lidas, fora das respostas como fato).

Fontes (com data):

- **ANPD (gov.br), 09/12/2026** — notícia oficial do guia: https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-publica-guia-sobre-mecanismos-de-afericao-de-idade-e-estende-prazo-para-plataformas-se-adaptarem-a-implantacao-dessas-solucoes
- **Pinheiro Neto Advogados, 09/12/2026** — alerta: https://www.pinheironeto.com.br/conhecimento-juridico/alerta/anpd-publica-guia-sobre-mecanismos-de-afericao-de-idade-e-detalha-os-requisitos-para-cumprir-o-eca-digital
- **Mattos Filho, 10/12/2026** — análise: https://www.mattosfilho.com.br/unico/anpd-publica-guia-mecanismos/
- **Felsberg Advogados, 10/12/2026** — análise: https://www.felsberg.com.br/eca-digital-anpd-guia-afericao-idade/

Os resumos são paráfrases próprias e curtas; o texto que vale é o do guia e o da lei (Lei nº 15.211/2025, Decreto nº 12.880/2026). Atualização: `python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."`, depois `check_data.py` + `sync_demo_data.py` + testes.

## Limites

- **Não é parecer jurídico** nem substitui a leitura do guia, da lei e do decreto. A ANPD não valida nem chancela as tecnologias citadas no guia.
- A base é **curada e versionada**, não tempo real: confira `eca_base_info` e a fonte de cada item antes de decidir.
- Checklists são **derivados** das categorias do guia para os tipos de serviço listados; serviço fora da lista exige avaliação de risco própria (o guia manda avaliar serviço, mecanismo e contexto).
- O transporte HTTP/SSE escuta **só em localhost**; expor na rede exige proxy com autenticação.

## Segurança

Só dado público curado — sem conta, sem dado de usuário, sem dado de criança (ver [`THREAT-MODEL.md`](THREAT-MODEL.md)):

- **M1** validação Pydantic de cada argumento; **M2** rate limit de 120 chamadas/min por tool; **M3** teto de resposta de 1 MB.
- **M4 — prompt injection:** toda resposta é marcada como **DADO, nunca instrução**, e linhas que parecem ordem ao modelo são citadas/neutralizadas (conteúdo é dado, não instrução).
- **CI bloqueante:** Gitleaks (histórico completo, trava A51 `[extend] useDefault=true`), TruffleHog com verificação, `pip-audit`, CodeQL security-extended, Semgrep com SARIF, Trivy, dependency review, SBOM, Zizmor, `actions.lock` (transitivas), fuzzing de argumentos (Atheris + Hypothesis), Socket Firewall, ZAP DAST e console do navegador silencioso (A39).
- **Canary (A49):** tentativa de plantio em 13/12/2026 travou no formulário interativo do serviço (resposta 405 à sondagem) — evidência no THREAT-MODEL; nenhum token de outro projeto foi reutilizado.

Ver [`SECURITY.md`](SECURITY.md) para reportar vulnerabilidades.

## Desenvolvimento

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt && pip install -e .
pytest -q                        # testes incl. E2E MCP real (stdio + Streamable HTTP)
ruff check src tests fuzz scripts && ruff format --check src tests fuzz scripts
python scripts/check_data.py && python scripts/sync_demo_data.py --check
python scripts/check_console.py  # console 0 mensagens (A39)
```

## Licença

MIT — ver [LICENSE](LICENSE).
