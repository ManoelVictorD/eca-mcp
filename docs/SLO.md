# SLO e recuperação — eca-mcp — Guia ANPD de Aferição de Idade / ECA Digital para agentes de IA

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.
## Orçamento de erro do servidor MCP (ESP-10, 2026-12-26)

O serviço é a resposta do guia com fonte, data e versão: prazo errado,
item a verificar apresentado como fato ou ferramenta fora do ar induzem
adequação errada do mesmo jeito. SLO: 99,5% em janela móvel de 30 dias
sobre a suíte das oito ferramentas verde e a demonstração no ar,
orçamento de 0,5%. O mantenedor apura a cada atualização do snapshot e
registra o consumo junto da versão da base.

Estourado o orçamento, param as mudanças de conteúdo e de ferramenta:
nenhum item novo do guia, nenhum ajuste de checklist e nenhuma troca de
formato de resposta até a janela se recuperar. Só passam correção
urgente nomeada (prazo errado, fonte trocada, limite de chamadas
contornado) e correção de segurança. A retomada é do mantenedor, com a
apuração escrita neste arquivo.
