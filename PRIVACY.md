# Privacidade — eca-mcp — Guia ANPD de Aferição de Idade / ECA Digital para agentes de IA

- **Telemetria de terceiros: nenhuma.** Sem analytics, pixel ou fonte
  externa rastreável na demonstração.
- **Dado local fica local.** O que a interface guarda no navegador
  (localStorage/IndexedDB, quando usa) serve só ao funcionamento no
  próprio dispositivo, com expiração e caminho de apagar/exportar na
  própria interface quando há dado do usuário.
- **Minimização:** só o campo necessário à tarefa; nada de CPF, senha
  ou dado sensível em log, URL ou armazenamento em claro.
- **Base legal e finalidade:** execução da tarefa pedida pelo usuário;
  nenhum compartilhamento com terceiros além do serviço que o próprio
  usuário configurar explicitamente.
- **Direitos:** apagar os dados locais do navegador encerra o
  tratamento local; dúvidas pelo canal do SECURITY.md.
## Registro das operações (art. 37, ESP-13, 2026-12-26)

Conferido em `src/eca_mcp/` (`server.py`, `tools.py`, `validation.py`,
`rate_limit.py`): o servidor responde sobre o guia da ANPD e não tem
campo para nome, idade, foto ou qualquer dado de criança ou adolescente.

| Operação | Dados | Finalidade | Base legal | Compartilhamento | Retenção e medidas |
|---|---|---|---|---|---|
| Consultar o guia | Termo de busca, categoria e tipo de serviço informados pelo agente | Devolver requisito com fonte e data | Tarefa pedida por quem consulta (art. 7º, V) | Nenhum; snapshot local versionado | Sem registro da consulta; argumentos validados por modelo |
| Limitar chamadas | Contador de chamadas por ferramenta, em memória | Impedir rajada de agente descontrolado | Legítimo interesse de operação (art. 7º, IX) | Nenhum | Janela de um minuto em memória, sem identificador de pessoa |
| Servir em HTTP local | Requisições MCP em 127.0.0.1 quando o transporte é ligado | Integração local com o agente | Tarefa pedida por quem opera (art. 7º, V) | Só localhost; expor na rede exige proxy com autenticação | Sem autenticação própria e sem dado de usuário, por desenho |

Não há tratamento de dado pessoal neste produto; o registro declara o
fluxo real e a ausência de campo para dado de menor como medida.
