# Política de Segurança — eca-mcp

## Como reportar uma vulnerabilidade

**Não abra uma issue pública** para vulnerabilidades de segurança.

- **Canal preferido:** reporte privado de vulnerabilidades do GitHub (aba *Security* → *Report a vulnerability*) — habilitado neste repositório.
- **Alternativa:** e-mail para **victorduarterabelo@gmail.com** com o assunto `[eca-mcp] Vulnerabilidade de segurança`.

Prazo de resposta: até **7 dias** para o primeiro retorno; correção de item crítico em até **24h** após a confirmação.

## O que este projeto faz com dados

- **Não coleta, armazena nem transmite dado pessoal** — e, em especial, **nenhum dado de criança ou adolescente**: nenhuma tool tem campo para nome, documento, foto, biometria ou data de nascimento.
- O servidor só lê a base pública curada e versionada em `data/` (Guia ANPD de 09/12/2026 e análises datadas).
- **Sem conta, login, cookie nem analytics** — inclusive na demo do Pages.
- **Sem segredo no código.** Nenhuma credencial existe neste repositório.
- **Logs:** o servidor não registra termos de busca nem conteúdo de chamadas; erros são genéricos, sem detalhe interno.
- **Prompt injection:** conteúdo devolvido é dado, nunca instrução — saída marcada e linhas-instrução neutralizadas (M4).

## Escopo

Vale reportar: prompt injection via base/termo de busca, bypass de validação ou de rate limit, vazamento em erro, XSS na demo, item `a_verificar` vazando como fato, dependência vulnerável.

Não vale reportar: a base ser curada (não tempo real) — desenho documentado; nem o HTTP/SSE sem autenticação — é localhost por padrão e a documentação exige proxy autenticado para expor.

## Plano de resposta a incidente (A26)

1. **Quem age:** o mantenedor (Manoel Victor Duarte).
2. **Conter:** segredo vazado é rotacionado de imediato; dependência comprometida é pinada na versão anterior ao incidente.
3. **Prazo:** crítico em até 24h; alto em até 7 dias.
4. **Comunicar:** quem reportou é avisado; impacto a usuário vai ao README e ao CHANGELOG.
5. **Registrar:** post-mortem curto no THREAT-MODEL.md.

## Versões suportadas

| Versão | Suporte |
|---|---|
| `main` (1.x) | Suportada — recebe correções de segurança |
