---
name: quarterly-archive
description: Scheduled task que roda no dia 1 de janeiro, abril, julho e outubro. Zip do _Inbox/Processados em archive externo trimestral. Mantém o workspace enxuto sem perder histórico.
version: 0.1.0
cron: "0 7 1 1,4,7,10 *"
notify_on_failure_only: true
---

# quarterly-archive

Scheduled task de arquivamento trimestral. Universal, pronta pra ativar.

## Cron

```
0 7 1 1,4,7,10 *
```

Dia 1 de janeiro, abril, julho e outubro, às 7h da manhã. Início de cada trimestre.

## Variáveis a customizar (opcional)

| Variável | Default | O que ajustar |
|---|---|---|
| `WORKSPACE` | auto-detectado | Caminho do Second Brain. |
| `ARCHIVE_DIR` | `~/Documents/Claude/Archive/SecondBrain` | Onde os zips trimestrais vão morar. Fora do workspace. |

## Função

No dia 1 do trimestre:

1. Identificar trimestre de referência (anterior).
2. Comprimir conteúdo de `<WORKSPACE>/_Inbox/Processados/` em zip nomeado `processados_AAAA-QN.zip`.
3. Salvar em `<ARCHIVE_DIR>/`.
4. Verificar integridade do zip.
5. Limpar `<WORKSPACE>/_Inbox/Processados/` (mover, não deletar permanentemente, fica no archive).
6. Logar em `<WORKSPACE>/_Logs/sync_log.md`.

## Prompt

```
Você é a rotina de arquivamento trimestral do Second Brain.

## Variáveis
- WORKSPACE: workspace folder ativo
- ARCHIVE_DIR: ~/Documents/Claude/Archive/SecondBrain (criar se não existir)

## Passos

1. Identificar trimestre de referência (Q anterior à data atual).
2. Verificar se existe conteúdo em <WORKSPACE>/_Inbox/Processados/. Se vazio, abortar e logar "Q sem conteúdo, nada a arquivar".
3. Garantir que ARCHIVE_DIR existe (criar se não).
4. Comprimir <WORKSPACE>/_Inbox/Processados/ em <ARCHIVE_DIR>/processados_AAAA-QN.zip.
5. Verificar integridade (listar arquivos do zip e contar).
6. Se ok, limpar <WORKSPACE>/_Inbox/Processados/.
7. Logar em sync_log.md.

## Restrições absolutas
- NUNCA deletar arquivos sem antes confirmar zip íntegro.
- NUNCA arquivar conteúdo de outros lugares além de _Inbox/Processados.
- Falha-only-notify.
- Output em pt-BR.
- Sem travessões.
```

## Pré-requisitos

- `<WORKSPACE>/_Inbox/Processados/` (vem com `second-brain-init`)
- Permissão de escrita em `<ARCHIVE_DIR>` (a task cria a pasta se não existir)

## Origem

Versão final da `second-brain-quarterly-archive` original. Já era universal.
