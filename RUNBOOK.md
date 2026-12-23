# Runbook de operação: eca-mcp

Procedimento derivado do README, dos workflows em `.github/workflows/`
e de `docs/SLO.md` e `docs/ROLLBACK.md` deste repositório. Nada aqui
foi inventado: sem endpoint, contato ou etapa que o repositório não
tenha.

## Escopo

Servidor MCP em Python com a base versionada do Guia ANPD de Aferição de Idade e do ECA Digital, mais a demonstração estática em `docs/` publicada no GitHub Pages. Item sem fonte confirmada fica marcado `a_verificar` e fora das respostas como fato.

## Subida local

```bash
pip install -e .
python -m eca_mcp
python -m eca_mcp --transport sse --port 8000
python -m eca_mcp --transport streamable-http --port 8000
```

O transporte padrão é stdio. A demonstração é o conteúdo de `docs/` servido como site estático.

## Publicação

Push na branch principal dispara `ci.yml`, `canary-trava.yml`, `elevacao-esp.yml`, `fuzz.yml`, `pre-commit.yml`, `scorecard.yml`, `secret-scan.yml`, `socket.yml` e `zap.yml`. O workflow `pages.yml` publica a demonstração em https://manoelvictord.github.io/eca-mcp/ e `release.yml` cuida das releases. Não publique com CI vermelho.

## Saúde e verificação

O `docs/SLO.md` pede demonstração e serviço disponíveis e íntegros, com orçamento de erro mensal de 1% das verificações de uptime. Confira o workflow `uptime.yml` (agendado e manual), a página da demonstração abrindo e o console limpo. Falha de uptime só fecha com recuperação verificada, nunca por silêncio.

## Incidente

- Base desatualizada ou item sem fonte respondido como fato: trate como incidente de conteúdo, corrija a base versionada com fonte, data e versão, e registre no `CHANGELOG.md`.
- Serviço MCP fora do ar: confirme o transporte em uso (stdio, sse ou streamable-http) e a porta antes de mexer no código.
- Roteiro geral em `INCIDENT-RESPONSE.md` na raiz.
- Registre o observado, o commit em produção e o horário antes de
  corrigir. Correção entra pelo fluxo normal, com CI verde, nunca por
  edição direta no artefato publicado.
- Vulnerabilidade ou segredo exposto nunca vai para issue pública:
  siga o canal privado de `SECURITY.md`.

## Rollback

- Identifique a última release ou tag boa em GitHub Releases.
- Restaure o artefato dela: no Pages, redeploy do commit da tag; no serviço, a imagem ou o binário da release, sem tocar dado do usuário.
- Verifique depois: demonstração abrindo, console limpo e suíte verde no commit restaurado.
- Registre causa e correção no `CHANGELOG.md` antes de nova release.
- Exercite este roteiro a cada release maior, como pede
  `docs/ROLLBACK.md`.

## Contatos e papéis

- Mantenedor: conta `ManoelVictorD` no GitHub, dona do repositório.
- Dúvida de uso e bug: templates de issue do repositório, sem dado
  pessoal nem segredo, conforme `SUPPORT.md`.
- Segurança: somente o relato privado descrito em `SECURITY.md`.
- Não há plantão, telefone nem e-mail de suporte publicados neste
  repositório; não prometa prazo fora de `SUPPORT.md` e `docs/SLO.md`.
