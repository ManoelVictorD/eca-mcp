# Produto: eca-mcp: Guia ANPD de Aferição de Idade / ECA Digital para agentes de IA



## Persona
Quem sente a dor que este projeto resolve, no contexto de uso real
descrito no README. Sem persona inventada além do uso documentado.

## Métrica de sucesso
A tarefa principal conclui sem erro e sem vazamento: suíte verde,
console limpo, demonstração abrindo e fluxo principal executável de
ponta a ponta por um usuário novo seguindo o "Como usar".

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo/serviço sem necessidade declarada
  (ver PRIVACY.md quando aplicável).
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## Arvore de oportunidade e solucao (OST) e North Star (ESP-01, 2026-12-24)

North Star (definicao registrada, sem telemetria afirmada; nenhuma coleta nova e prometida nem medida aqui): consultas de adequacao ao Guia ANPD de Afericao de Idade respondidas pelo agente somente com itens confirmados da base versionada, com fonte, data e versao citadas, ate o prazo de adaptacao de 17/03/2027.

Oportunidades (dor real, antes de solucao):
1. O agente confunde autodeclaracao com verificacao e recomenda metodo fraco para servico de alto risco, como jogo com lootbox ou venda de bebida alcoolica.
2. O agente esquece o sinal de idade da cadeia em dois niveis e trata cada fornecedor como se aferisse sozinho, sem a regra de prevalecer a menor idade na divergencia.
3. O agente inventa prazo ou apresenta item a_verificar (extensao do guia, sancoes, gratuidade do sinal) como fato, porque a base curada nao separa confirmado de pendente na resposta.
4. A equipe nao sabe qual checklist vale para o seu tipo de servico entre loja de apps, rede social, jogo, comercio eletronico e servico de baixo risco.

Solucoes comparadas para essas oportunidades:
- Base de conhecimento versionada com fonte, data e versao por item e 8 ferramentas MCP (busca, checklist por servico, prazos, metodos, niveis de risco, requisitos gerais, cadeia e info da base): adotada. Motivo: ataca a raiz: o agente consulta fato rastreavel em vez de responder de memoria, e item sem fonte fica fora das respostas como fato.
- Prompt de sistema longo com o guia colado no contexto do agente: descartada. Motivo: envelhece sem versao, nao tem diff nem procedencia por item e estoura contexto; a primeira atualizacao do guia quebra tudo em silencio.
- Busca aberta na web em tempo real a cada pergunta: adiada. Motivo: traz fonte nao curada e resultado nao reproduzivel; pode complementar depois como alerta de mudanca, nunca como fonte da resposta.
- Parecer juridico automatizado por tipo de servico: descartada. Motivo: o produto nao e parecer juridico e a ANPD nao chancela tecnologia; prometer isso criaria risco maior que a dor original.

Teste de suposicao: Hipotese: se pelo menos 8 em cada 10 perguntas de teste sobre lootbox, sinal de idade e prazos forem respondidas so com itens confirmados e fonte citada, a base esta utilizavel; abaixo disso, revisar curadoria e descricoes das ferramentas antes de divulgar. Limiar e hipotese de trabalho, sem amostra de usuarios medida.

## Kano (ESP-01, 2026-12-24)

Classificacao como hipotese de produto, sem amostra de usuarios e sem nenhum coeficiente inventado (nada de satisfacao ou insatisfacao numerica sem pesquisa). Regras: funcionalidade Obrigatória incompleta reprova o lancamento; item Indiferente ou Reversa so entra com justificativa registrada na tabela, nunca por inercia.

| Funcionalidade real ou candidata | Classe Kano | Justificativa |
|---|---|---|
| Busca so em itens confirmados, com filtro por categoria (eca_buscar_requisito) | Obrigatória | Sem isso o agente volta a inventar; e o nucleo da promessa. |
| Checklist por tipo de servico, incluindo jogo com lootbox | Obrigatória | A dor e saber o que vale para o meu servico, nao o guia inteiro. |
| Prazos de adaptacao e fiscalizacao com contagem de dias (eca_prazos) | Obrigatória | Prazo errado invalida o plano inteiro da equipe. |
| Nenhuma ferramenta aceita dado de crianca ou adolescente, por desenho testado | Obrigatória | Idade nao e identidade; aceitar documento ou biometria destruiria a confianca. |
| Item a_verificar rotulado e fora das respostas como fato (eca_base_info) | Unidimensional | Quanto mais clara a separacao, menos erro silencioso; falta dela degrada proporcionalmente. |
| Metodos de afericao com riscos e mitigacoes por metodo | Unidimensional | Ajuda a escolher entre verificacao, estimativa e inferencia com proporcionalidade. |
| Demo web com catalogo das ferramentas e explorador da base | Atrativa | Surpreende quem avalia sem instalar; nao e exigida para o uso via MCP. |
| Diff entre versoes da base mostrado ao agente | Atrativa | Quem mantem produto adora ver o que mudou no guia sem reler tudo. |
| Tema visual configuravel da demo | Indiferente | Nao muda a qualidade da resposta do agente; so entra com justificativa registrada de acessibilidade, nao por gosto. |
| Coleta de telemetria de perguntas dos agentes conectados | Reversa | Quem integra servidor de conformidade rejeita enviar suas duvidas para fora; so com justificativa e consentimento explicito, o que nao existe hoje. |

## CD3: custo de atraso dividido pela duracao (ESP-01, 2026-12-24)

Custo de atraso por semana em ordem de grandeza declarada como estimativa de trabalho (pontos relativos de dor, retrabalho ou risco por semana de espera; nao e receita medida nem promessa). Duracao e o tempo ate resultado utilizavel, em semanas. Razao e custo dividido pela duracao. Fila ordenada da maior razao para a menor:

| Ordem | Item candidato | Custo de atraso por semana (estimativa) | Duracao ate resultado utilizavel (semanas) | Razao CD3 |
|---|---|---|---|---|
| 1 | Atualizar a base a cada nova publicacao da ANPD com nova versao e diff | 90 | 1 | 90,0 |
| 2 | Alerta de frescor quando a versao da base passar da validade declarada | 50 | 1 | 50,0 |
| 3 | Teste de regressao de perguntas criticas (lootbox, sinal, prazos) no CI | 60 | 2 | 30,0 |
| 4 | Ampliar checklists para tipos de servico fora da lista atual com avaliacao de risco guiada | 40 | 3 | 13,3 |
| 5 | Guia de integracao para mais clientes MCP alem do exemplo stdio | 20 | 2 | 10,0 |

## Pre-mortem (ESP-01, 2026-12-24)

Premissa: daqui a um ano este produto fracassou de forma espetacular e virou exemplo do que nao fazer. Causas plausiveis e especificas, cada uma convertida em mitigacao, sinal precoce ou decisao com dono:

1. Causa: A ANPD publica atualizacao do guia e a base continua respondendo a versao antiga como se fosse vigente. Resposta: Mitigacao: versao e data em cada resposta via eca_base_info e validade declarada; sinal precoce: workflow de frescor falhando; dono: mantenedor.
2. Causa: Um item a_verificar vaza para uma resposta como fato e uma equipe decide com base nele. Resposta: Mitigacao: busca so em confirmados e teste que reprova vazamento; dono: mantenedor.
3. Causa: Usuario trata o checklist como parecer juridico e dispensa advogado. Resposta: Decisao: limite declarado no README e nas respostas, sem linguagem de parecer; dono: mantenedor.
4. Causa: Servico fora dos tipos listados recebe checklist errado por analogia forcada. Resposta: Sinal precoce: perguntas repetidas sobre tipo nao listado; mitigacao: declarar a lacuna e mandar avaliar risco proprio; dono: mantenedor.
5. Causa: Transporte HTTP exposto na rede sem proxy vira superficie de abuso. Resposta: Mitigacao: escuta so em localhost por padrao e aviso documentado; dono: mantenedor.
