---
name: meeting-ingest-template
description: Scheduled task que cataloga transcrições de reunião do Drive (Google Meet, Zoom, Otter, Gemini) como header-only no Second Brain. Roda 1x ao dia, idempotente, falha silenciosa.
version: 0.1.0
cron: "0 7 * * *"
notify_on_failure_only: true
---

# meeting-ingest-template

Template de scheduled task. Antes de ativar, customize as 4 variáveis abaixo e instale via Cowork.

## Variáveis a customizar antes de ativar

| Variável | Default | O que ajustar |
|---|---|---|
| `DRIVE_FOLDER_ID` | `<seu-drive-folder-id>` | ID da pasta do Drive onde transcrições são salvas. Encontre na URL do Drive. |
| `WORKSPACE` | `~/Documents/Claude/Projects/Second Brain` | Caminho do seu Second Brain. |
| `ONE_ON_ONE_PATTERN` | `1:1 ` | Padrão de prefixo no título de reuniões 1:1. Adapte ao formato do seu time. |
| `MIN_FILE_SIZE_BYTES` | `2048` | Tamanho mínimo de arquivo. Abaixo disso, considera transcrição vazia e pula. |

## Cron

```
0 7 * * *
```

Roda todo dia às 7h da manhã (timezone local). Razão: a maioria das transcrições do dia anterior é finalizada nas primeiras horas da madrugada. 7h pega tudo que estava pendente.

Se você prefere outro horário, ajuste antes de ativar.

## Função

Cataloga reuniões do Drive como header-only no Second Brain. Ou seja, NÃO baixa o conteúdo bruto da transcrição (que estoura limite de tokens), só salva metadados:

- Frontmatter YAML com `doc`, `data`, `hora_inicio`, `titulo`, `tipo`, `participante_1on1`, `drive_id`, `drive_url`, `tamanho_bytes`, `modo_ingest: header-only`, `ingestao_em`.
- Bloco curto explicando que o conteúdo bruto vive no Drive.
- Ponteiro pra skill `expand-meeting-generic` que pode ser invocada on-demand pra processar o conteúdo.

## Padrão de roteamento

| Tipo de reunião | Pasta destino |
|---|---|
| 1:1 (título começa com `ONE_ON_ONE_PATTERN`) | `<WORKSPACE>/_Inbox/Reunioes/1on1/<Nome>/YYYY-MM-DD_HH-MM_<slug>.md` |
| Outras | `<WORKSPACE>/_Inbox/Reunioes/YYYY-MM-DD_HH-MM_<slug>.md` |

## Arquivos de controle

A scheduled task mantém:

- **Estado:** `<WORKSPACE>/_Logs/meeting_ingest_state.json` com `processed_file_ids`, `last_run_at`, `last_run_status`, `errors`, `skipped_too_small`. Garante idempotência.
- **Índice:** `<WORKSPACE>/_Inbox/Reunioes/_INDICE.md` com linha por reunião, ordem decrescente, separa "Pulados" abaixo.
- **Sync log:** `<WORKSPACE>/_Logs/sync_log.md` com entrada por execução.

## Filtros e robustez

- Pula arquivos com tamanho < `MIN_FILE_SIZE_BYTES` (transcrições vazias do Gemini/Zoom, casos reais já vistos: 1024 bytes em ocorrências de reunião sem fala).
- Idempotente via `processed_file_ids` no state.json. Reprocessa só o que ainda não foi catalogado.
- Notifica Slack DM em caso de falha. Sucesso é silencioso (não polui canal nem DM).
- NUNCA chama `read_file_content` ou `download_file_content`. Limite arquitetural do Cowork de 25 mil tokens por sessão.

## Prompt da scheduled task

```
Você é a rotina de ingest de transcrições de reunião do Second Brain.

## Variáveis (substituídas no install)
- DRIVE_FOLDER_ID: <seu-drive-folder-id>
- WORKSPACE: <seu-workspace>
- ONE_ON_ONE_PATTERN: <padrão de 1:1>
- MIN_FILE_SIZE_BYTES: <tamanho mínimo>

## Passos

1. Ler estado em <WORKSPACE>/_Logs/meeting_ingest_state.json (criar vazio se não existir).
2. Listar arquivos no Drive folder DRIVE_FOLDER_ID via search_files. Filtrar pelos que casam com padrão "Transcript" no título e foram modificados desde last_run_at.
3. Para cada arquivo novo (id não está em processed_file_ids):
   a. Pular se tamanho < MIN_FILE_SIZE_BYTES. Adicionar ao skipped_too_small.
   b. Determinar tipo (1:1 ou outra) pelo prefixo do título.
   c. Determinar pasta destino conforme tipo.
   d. Criar arquivo header-only no destino com frontmatter completo.
   e. Adicionar entrada no _INDICE.md.
   f. Marcar id como processado em state.json.
4. Atualizar last_run_at, last_run_status no state.json.
5. Append entrada em sync_log.md com summary (X catalogados, Y pulados).
6. Se algum erro, mandar DM Slack pro dono do workspace. Senão, silêncio.

## Restrições absolutas
- NUNCA chamar download_file_content nem read_file_content (limite 25K tokens).
- NUNCA processar conteúdo bruto. Só metadados.
- NUNCA sobrescrever arquivo já existente.
- Output em pt-BR.
- Sem travessões.
```

## Como debugar

- Estado atual: `cat <WORKSPACE>/_Logs/meeting_ingest_state.json`
- Última execução: ver `last_run_at` e `last_run_status`
- Forçar reingest de arquivo: remover id de `processed_file_ids` e rodar manualmente
- Mudar comportamento: editar este SKILL.md ou pedir "atualiza a scheduled task meeting-ingest"

## Pré-requisitos

- Conector Google Drive ativo no Cowork
- Permissão de leitura na pasta do Drive
- `<WORKSPACE>/_Inbox/Reunioes/` existente (criada pelo `second-brain-init`)

## Origem

Esta task é versão genérica da rotina `second-brain-meeting-ingest` original do Rafael Rosseto. Diferenças vs original: variáveis configuráveis em vez de hardcoded, sem refs a Drive folder específico, sem refs a contexto CAJU.
