---
name: morning-briefing-template
description: Scheduled task que entrega briefing matinal no Slack DM. Consolida agenda, mensagens críticas de Slack, atualizações Notion e estado da memória persistente. Customize antes de ativar.
version: 0.1.0
cron: "0 8 * * 1-5"
notify_on_failure_only: false
---

# morning-briefing-template

Template de scheduled task. Briefing matinal customizável que vai pro seu Slack DM toda manhã útil.

## Variáveis a customizar antes de ativar

| Variável | Default | O que ajustar |
|---|---|---|
| `WORKSPACE` | `~/Documents/Claude/Projects/Second Brain` | Caminho do seu Second Brain. |
| `SLACK_DM_TO` | `<seu-user-id-slack>` | User ID Slack pra onde mandar o briefing (você mesmo). |
| `CALENDAR_ID` | `primary` | Calendar ID se não for o primário. |
| `INCLUIR_NOTION` | `true` | Se a task deve consultar Notion. Requer conector Notion ativo. |
| `INCLUIR_SLACK_CHECK` | `true` | Se a task deve consultar canais Slack que você definir. |
| `CANAIS_SLACK_RELEVANTES` | `[]` | Lista de canais Slack a varrer pra mensagens críticas. Ex: `["#engineering", "#leadership"]`. |
| `MEMORIA_USER` | `memory/user_<seu-slug>.md` | Caminho relativo pra sua memória user. Usada pra contextualizar o briefing. |

## Cron

```
0 8 * * 1-5
```

8h da manhã, segunda a sexta. Pra ser útil antes da primeira reunião da maioria das pessoas.

## Função

Toda manhã útil, consolidar e mandar pelo Slack DM:

1. **Visão rápida do dia** (1 parágrafo): contexto do dia, energia esperada
2. **Agenda** (lista): reuniões do dia com horário, participantes, link
3. **Sinais críticos do Slack** (lista): mensagens não lidas em canais relevantes que parecem precisar de você
4. **Atualizações Notion** (lista): páginas que sofreram mudança nas últimas 24h em projetos que você acompanha
5. **Memória ativa** (recap): top 3 itens pendentes de memórias project ativas
6. **Recomendação do dia** (1 frase): com base no contexto, o que priorizar

## Prompt da scheduled task

```
Você é a rotina de briefing matinal do Second Brain.

## Variáveis (substituídas no install)
- WORKSPACE
- SLACK_DM_TO
- CALENDAR_ID
- INCLUIR_NOTION
- INCLUIR_SLACK_CHECK
- CANAIS_SLACK_RELEVANTES
- MEMORIA_USER

## Passos

1. Ler MEMORIA_USER pra carregar perfil profissional do dono.
2. Ler MEMORY.md pra entender quais memórias project estão ativas hoje.
3. Buscar eventos no calendário CALENDAR_ID das próximas 12h.
4. Se INCLUIR_SLACK_CHECK, varrer CANAIS_SLACK_RELEVANTES das últimas 12h, filtrar mensagens que mencionam o usuário ou pedem atenção.
5. Se INCLUIR_NOTION, listar páginas Notion modificadas nas últimas 24h sob projetos ativos.
6. Sintetizar tudo em um briefing curto (máx 400 palavras).
7. Salvar como <WORKSPACE>/_Briefings/briefing_YYYY-MM-DD.md.
8. Mandar resumo no Slack DM SLACK_DM_TO com link pro briefing completo.

## Estrutura do briefing

```
## Visão rápida do dia
<1 parágrafo>

## Agenda
- HH:MM - <título reunião> com <pessoas> (<link>)

## Sinais críticos
- <canal>: <resumo da mensagem importante>

## Atualizações Notion
- <página>: <o que mudou>

## Memória ativa (top 3 pendências)
- <project_X>: <pendência>

## Recomendação do dia
<1 frase>
```

## Restrições absolutas
- Output em pt-BR (a menos que MEMORIA_USER especifique outro idioma).
- Sem travessões.
- NÃO citar pessoas vivas com contexto sensível, só por função.
- Briefing nunca passa de 400 palavras.
- Se não houver dados em alguma seção, escrever "Sem destaques" e pular.
```

## Pré-requisitos

- Conectores Slack e Calendar ativos
- Notion conector se `INCLUIR_NOTION=true`
- `<WORKSPACE>/_Briefings/` criada (vem com `second-brain-init`)

## Origem

Versão genérica da `second-brain-morning-briefing` original. Customizável via variáveis.
