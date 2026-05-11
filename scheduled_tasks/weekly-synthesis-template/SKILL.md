---
name: weekly-synthesis-template
description: Scheduled task que produz síntese semanal a partir dos briefings da semana. Consolida wins, aprendizados, riscos e foco da próxima semana. Mandado por Slack DM toda sexta tarde.
version: 0.1.0
cron: "0 17 * * 5"
notify_on_failure_only: false
---

# weekly-synthesis-template

Template de scheduled task. Síntese semanal entregue por Slack DM toda sexta às 17h.

## Variáveis a customizar antes de ativar

| Variável | Default | O que ajustar |
|---|---|---|
| `WORKSPACE` | `~/Documents/Claude/Projects/Second Brain` | Caminho do seu Second Brain. |
| `SLACK_DM_TO` | `<seu-user-id-slack>` | User ID pra onde enviar a síntese. |
| `BRIEFINGS_DIR` | `_Briefings` | Pasta onde os briefings diários moram. |

## Cron

```
0 17 * * 5
```

Sexta-feira às 17h. Hora boa pra fechar a semana antes do happy hour mental.

## Função

Toda sexta às 17h:

1. Ler todos os briefings da semana atual em `<WORKSPACE>/<BRIEFINGS_DIR>/briefing_YYYY-MM-DD.md`.
2. Sintetizar em 4 blocos:
   - **Wins:** entregas concluídas, marcos batidos
   - **Aprendizados:** o que descobri sobre time, processo, mim
   - **Riscos abertos:** o que está pegando fogo na próxima semana
   - **Foco da semana que vem:** 3 prioridades concretas
3. Salvar como `<WORKSPACE>/<BRIEFINGS_DIR>/sintese_semanal_YYYY-MM-DD.md`.
4. Mandar resumo no Slack DM com link pro arquivo completo.

## Prompt da scheduled task

```
Você é a rotina de síntese semanal do Second Brain.

## Variáveis
- WORKSPACE
- SLACK_DM_TO
- BRIEFINGS_DIR

## Passos

1. Identificar os briefings da semana atual (segunda a sexta).
2. Ler cada um.
3. Sintetizar em 4 blocos:
   - Wins (5 a 7 itens)
   - Aprendizados (3 a 5 itens)
   - Riscos abertos (3 a 5 itens, com mitigação sugerida)
   - Foco da semana que vem (top 3, com critério de sucesso)
4. Salvar como sintese_semanal_YYYY-MM-DD.md.
5. Mandar Slack DM com summary + link.

## Estrutura
```
# Síntese da semana <DD/MM> a <DD/MM>

## Wins
- ...

## Aprendizados
- ...

## Riscos abertos
- ...

## Foco da semana que vem
1. ...
2. ...
3. ...
```

## Restrições
- Output em pt-BR.
- Sem travessões.
- Máximo 600 palavras totais.
- Não inventar wins ou aprendizados que não estão nos briefings.
- Citar pessoas vivas só por função em assuntos sensíveis.
```

## Pré-requisitos

- `<WORKSPACE>/<BRIEFINGS_DIR>/` com pelo menos 3 briefings da semana
- Conector Slack ativo

## Origem

Versão genérica da `second-brain-weekly-synthesis` original.
