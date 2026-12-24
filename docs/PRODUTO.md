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

## Árvore de oportunidade e solução (OST) e North Star (ESP-01, 2026-12-24)

North Star (definição registrada, sem telemetria afirmada; nenhuma coleta nova é prometida nem medida aqui): consultas de adequação ao Guia ANPD de Aferição de Idade respondidas pelo agente somente com itens confirmados da base versionada, com fonte, data e versão citadas, até o prazo de adaptação de 17/03/2027.

Oportunidades (dor real, antes de solução):
1. O agente confunde autodeclaração com verificação e recomenda método fraco para serviço de alto risco, como jogo com lootbox ou venda de bebida alcoólica.
2. O agente esquece o sinal de idade da cadeia em dois níveis e trata cada fornecedor como se aferisse sozinho, sem a regra de prevalecer a menor idade na divergência.
3. O agente inventa prazo ou apresenta item a_verificar (extensão do guia, sanções, gratuidade do sinal) como fato, porque a base curada não separa confirmado de pendente na resposta.
4. A equipe não sabe qual checklist vale para o seu tipo de serviço entre loja de apps, rede social, jogo, comércio eletrônico e serviço de baixo risco.

Soluções comparadas para essas oportunidades:
- Base de conhecimento versionada com fonte, data e versão por item e 8 ferramentas MCP (busca, checklist por serviço, prazos, métodos, níveis de risco, requisitos gerais, cadeia e info da base): adotada. Motivo: ataca a raiz: o agente consulta fato rastreável em vez de responder de memória, e item sem fonte fica fora das respostas como fato.
- Prompt de sistema longo com o guia colado no contexto do agente: descartada. Motivo: envelhece sem versão, não tem diff nem procedência por item e estoura contexto; a primeira atualização do guia quebra tudo em silêncio.
- Busca aberta na web em tempo real a cada pergunta: adiada. Motivo: traz fonte não curada e resultado não reproduzível; pode complementar depois como alerta de mudança, nunca como fonte da resposta.
- Parecer jurídico automatizado por tipo de serviço: descartada. Motivo: o produto não é parecer jurídico e a ANPD não chancela tecnologia; prometer isso criaria risco maior que a dor original.

Teste de suposição: Hipótese: se pelo menos 8 em cada 10 perguntas de teste sobre lootbox, sinal de idade e prazos forem respondidas só com itens confirmados e fonte citada, a base está utilizável; abaixo disso, revisar curadoria e descrições das ferramentas antes de divulgar. Limiar é hipótese de trabalho, sem amostra de usuários medida.

## Kano (ESP-01, 2026-12-24)

Classificação como hipótese de produto, sem amostra de usuários e sem nenhum coeficiente inventado (nada de satisfação ou insatisfação numérica sem pesquisa). Regras: funcionalidade Obrigatória incompleta reprova o lançamento; item Indiferente ou Reversa só entra com justificativa registrada na tabela, nunca por inércia.

| Funcionalidade real ou candidata | Classe Kano | Justificativa |
|---|---|---|
| Busca só em itens confirmados, com filtro por categoria (eca_buscar_requisito) | Obrigatória | Sem isso o agente volta a inventar; é o núcleo da promessa. |
| Checklist por tipo de serviço, incluindo jogo com lootbox | Obrigatória | A dor é saber o que vale para o meu serviço, não o guia inteiro. |
| Prazos de adaptação e fiscalização com contagem de dias (eca_prazos) | Obrigatória | Prazo errado invalida o plano inteiro da equipe. |
| Nenhuma ferramenta aceita dado de criança ou adolescente, por desenho testado | Obrigatória | Idade não é identidade; aceitar documento ou biometria destruiria a confiança. |
| Item a_verificar rotulado e fora das respostas como fato (eca_base_info) | Unidimensional | Quanto mais clara a separação, menos erro silencioso; falta dela degrada proporcionalmente. |
| Métodos de aferição com riscos e mitigações por método | Unidimensional | Ajuda a escolher entre verificação, estimativa e inferência com proporcionalidade. |
| Demo web com catálogo das ferramentas e explorador da base | Atrativa | Surpreende quem avalia sem instalar; não é exigida para o uso via MCP. |
| Diff entre versões da base mostrado ao agente | Atrativa | Quem mantém produto adora ver o que mudou no guia sem reler tudo. |
| Tema visual configurável da demo | Indiferente | Não muda a qualidade da resposta do agente; só entra com justificativa registrada de acessibilidade, não por gosto. |
| Coleta de telemetria de perguntas dos agentes conectados | Reversa | Quem integra servidor de conformidade rejeita enviar suas dúvidas para fora; só com justificativa e consentimento explícito, o que não existe hoje. |

## CD3: custo de atraso dividido pela duração (ESP-01, 2026-12-24)

Custo de atraso por semana em ordem de grandeza declarada como estimativa de trabalho (pontos relativos de dor, retrabalho ou risco por semana de espera; não é receita medida nem promessa). Duração é o tempo até resultado utilizável, em semanas. Razão é custo dividido pela duração. Fila ordenada da maior razão para a menor:

| Ordem | Item candidato | Custo de atraso por semana (estimativa) | Duração até resultado utilizável (semanas) | Razão CD3 |
|---|---|---|---|---|
| 1 | Atualizar a base a cada nova publicação da ANPD com nova versão e diff | 90 | 1 | 90,0 |
| 2 | Alerta de frescor quando a versão da base passar da validade declarada | 50 | 1 | 50,0 |
| 3 | Teste de regressão de perguntas críticas (lootbox, sinal, prazos) no CI | 60 | 2 | 30,0 |
| 4 | Ampliar checklists para tipos de serviço fora da lista atual com avaliação de risco guiada | 40 | 3 | 13,3 |
| 5 | Guia de integração para mais clientes MCP além do exemplo stdio | 20 | 2 | 10,0 |

## Pré-mortem (ESP-01, 2026-12-24)

Premissa: daqui a um ano este produto fracassou de forma espetacular e virou exemplo do que não fazer. Causas plausíveis e específicas, cada uma convertida em mitigação, sinal precoce ou decisão com dono:

1. Causa: A ANPD pública atualização do guia e a base continua respondendo a versão antiga como se fosse vigente. Resposta: Mitigação: versão e data em cada resposta via eca_base_info e validade declarada; sinal precoce: workflow de frescor falhando; dono: mantenedor.
2. Causa: Um item a_verificar vaza para uma resposta como fato e uma equipe decide com base nele. Resposta: Mitigação: busca só em confirmados e teste que reprova vazamento; dono: mantenedor.
3. Causa: Usuário trata o checklist como parecer jurídico e dispensa advogado. Resposta: Decisão: limite declarado no README e nas respostas, sem linguagem de parecer; dono: mantenedor.
4. Causa: Serviço fora dos tipos listados recebe checklist errado por analogia forçada. Resposta: Sinal precoce: perguntas repetidas sobre tipo não listado; mitigação: declarar a lacuna e mandar avaliar risco próprio; dono: mantenedor.
5. Causa: Transporte HTTP exposto na rede sem proxy vira superfície de abuso. Resposta: Mitigação: escuta só em localhost por padrão e aviso documentado; dono: mantenedor.
