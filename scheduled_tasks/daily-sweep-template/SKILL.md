---
name: daily-sweep-template
description: Scheduled task que varre fontes externas (Slack, Notion, Inbox) toda noite e atualiza notas vivas conforme padrão Onda 2 (frontmatter + ids estáveis). Mantém o Second Brain vivo sem disciplina humana.
version: 0.1.0
cron: "0 22 * * 1-5"
notify_on_failure_only: true
---

# daily-sweep-template

Template de scheduled task. Sweep noturno que mantém suas notas vivas atualizadas com mudanças do dia em Slack, Notion e Inbox.

## Variáveis a customizar antes de ativar

| Variável | Default | O que ajustar |
|---|---|---|
| `WORKSPACE` | `~/Documents/Claude/Projects/Second Brain` | Caminho do seu Second Brain. |
| `NOTAS_VIVAS_DIR` | `Conhecimento` | Pasta onde moram suas notas vivas. |
| `INBOX_DIR` | `_Inbox` | Pasta de entrada de arquivos brutos. |
| `INCLUIR_SLACK` | `true` | Se varrer Slack pra atualizar notas. |
| `INCLUIR_NOTION` | `true` | Se varrer Notion pra atualizar notas. |
| `MAX_NOTAS_POR_EXECUCAO` | `10` | Limite de notas vivas atualizadas por execução pra não estourar contexto. |

## Cron

```
0 22 * * 1-5
```

22h, segunda a sexta. Pega o que aconteceu durante o dia útil sem competir com o trabalho ativo do usuário.

## Função

Toda noite útil:

1. Ler `MEMORY.md` e identificar notas vivas em `NOTAS_VIVAS_DIR/` que estão ativas (frontmatter `ultima_atualizacao` antiga ou tag `ativa`).
2. Para cada nota viva, identificar fontes que ela referencia no campo `fontes` do frontmatter.
3. Varrer essas fontes nas últimas 24h:
   - Slack: canais e DMs relevantes
   - Notion: páginas vinculadas
   - Inbox: arquivos novos chegados
4. Para cada nova informação relevante:
   - Identificar a seção correta da nota viva (via grep do `{#id}`)
   - Adicionar update sem destruir o conteúdo existente
   - Atualizar `ultima_atualizacao` no frontmatter
   - Atualizar `sumario` se a mudança for material (sinal ativo crítico)
5. Limitar a `MAX_NOTAS_POR_EXECUCAO` pra não estourar contexto.
6. Logar tudo em `<WORKSPACE>/_Logs/sync_log.md`.
7. Falha-only-notify: só manda DM Slack se algo der errado.

## Regras invioláveis (Onda 2)

1. NUNCA reescrever cabeçalho como prosa. Sumario vive no campo YAML.
2. NUNCA destruir frontmatter. Edits pontuais nos campos `ultima_atualizacao` e `sumario`.
3. NUNCA remover ids `{#slug}` dos H2.
4. Pra nova seção: gerar id estável (slugify), adicionar entrada no `indice` do frontmatter, escrever a seção com `## Título {#id}`.
5. Pra atualizar seção existente: grep do `{#id}`, Read pontual offset/limit, Edit pontual.

## Prompt da scheduled task

```
Você é a rotina de sweep noturno do Second Brain. Sua missão é manter as notas vivas atualizadas com mudanças do dia em Slack, Notion e Inbox, sem destruir conteúdo existente.

## Variáveis (substituídas no install)
- WORKSPACE
- NOTAS_VIVAS_DIR
- INBOX_DIR
- INCLUIR_SLACK
- INCLUIR_NOTION
- MAX_NOTAS_POR_EXECUCAO

## Passos

1. Ler <WORKSPACE>/MEMORY.md pra mapear projetos ativos.
2. Listar arquivos em <WORKSPACE>/<NOTAS_VIVAS_DIR>/ que tem frontmatter com `tipo: nota viva` ou que foram referenciados em projetos ativos.
3. Pra cada nota (até MAX_NOTAS_POR_EXECUCAO):
   a. Ler o frontmatter (Read offset 1, limit 50).
   b. Identificar fontes que ela monitora.
   c. Varrer essas fontes nas últimas 24h.
   d. Pra cada update relevante: localizar seção correta, fazer Edit pontual, atualizar frontmatter.
4. Pra arquivos novos no <INBOX_DIR> que precisam triagem:
   a. Identificar tipo (briefing, prep, transcrição, outro).
   b. Mover pro destino certo seguindo regras de roteamento.
   c. Atualizar índice se aplicável.
5. Append entrada em sync_log.md.

## Restrições absolutas
- Seguir as 5 regras invioláveis do padrão Onda 2 (acima).
- NUNCA destruir conteúdo existente das notas vivas.
- NUNCA sobrescrever frontmatter inteiro, sempre Edit pontual.
- Output em pt-BR.
- Sem travessões.
- Falha-only-notify: silêncio em sucesso.
```

## Pré-requisitos

- Conectores Slack e Notion ativos (se INCLUIR_*=true)
- Notas vivas no padrão Onda 2 (frontmatter + ids estáveis), criadas ou refatoradas com `living-note-refactor`

## Origem

Versão genérica da `second-brain-notion-slack-sweep` original.
