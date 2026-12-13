# Base de conhecimento — eca-mcp

`snapshot.json` é a base versionada do Guia Orientativo da ANPD sobre
Mecanismos de Aferição de Idade (09/12/2026) e do ECA Digital.
`snapshot.meta.json` guarda versão, fontes e diff contra a versão anterior.

## Regras da base

- **Todo item tem fonte, data e versão.** Item `confirmada` exige
  `fonte_url` HTTPS e `fonte_data` — validado por `scripts/check_data.py`
  e na carga do servidor.
- **Sem fonte confirmada, `a_verificar`.** Item `a_verificar` fica **fora**
  das respostas como fato: busca, checklists e métodos só usam itens
  confirmados. A lista de `a_verificar` só aparece, rotulada, em
  `eca_base_info`.
- **Resumo próprio, sem copiar o guia.** Os resumos são paráfrases curtas
  com citação da fonte — confira o original antes de decidir.
- **Nenhum dado de criança/adolescente** entra na base, nas tools ou na demo.

## Fontes desta versão (2026.12.13)

| Fonte | Data |
|---|---|
| ANPD (gov.br) — notícia oficial do guia | 09/12/2026 |
| Pinheiro Neto Advogados — alerta sobre o guia | 09/12/2026 |
| Mattos Filho — análise do guia | 10/12/2026 |
| Felsberg Advogados — análise do guia | 10/12/2026 |

## Atualizar

1. Edite `snapshot.json` (novo item com fonte+data, ou `a_verificar`).
2. `python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."`
3. `python scripts/check_data.py && python scripts/sync_demo_data.py && pytest -q`
