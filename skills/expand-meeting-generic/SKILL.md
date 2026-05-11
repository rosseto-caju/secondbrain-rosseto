---
name: expand-meeting-generic
description: Skill on-demand que processa o conteúdo bruto de UMA transcrição de reunião do Drive (Google Meet, Zoom, ou similar) e gera resumo executivo, decisões, action items, dúvidas em aberto e sinais relevantes. Usa subagente isolado para evitar limite de tokens da sessão principal. Aplica o padrão header-only com expand on-demand.
version: 0.1.0
---

# expand-meeting-generic

Skill on-demand do sistema header-only de transcrições de reunião. A rotina automática `meeting-ingest-template` cataloga reuniões em modo header-only (só metadados + link Drive). Esta skill expande UMA reunião específica: baixa o conteúdo bruto via subagente isolado, processa, e adiciona seções estruturadas (resumo, decisões, action items, dúvidas, sinais) ao arquivo header-only existente.

## Quando usar

- Antes de uma 1:1 recorrente, expandir as últimas 1 a 3 reuniões com a mesma pessoa para retomar contexto.
- Quando precisa transformar uma reunião em insumo de outro deliverable (input de report, decisão pra um log, briefing de execução).
- Quando alguma transcrição registrou conversa importante que você quer destilada e pesquisável.

NÃO usar em massa para todo o histórico. Custo de subagente por reunião não compensa se o conteúdo não vai ser consultado depois.

## Por que header-only com expand on-demand

A motivação técnica: tools MCP que retornam mais de 25 mil tokens cospem o resultado em arquivo temporário que a sessão principal não consegue acessar. Se você tenta ingerir uma transcrição de reunião de 80KB direto na sessão principal, trava. A solução é ter dois passos:

1. Catálogo header-only: salva só metadados (drive_id, título, data, participantes, tamanho) no Second Brain. A scheduled task `meeting-ingest-template` faz isso automaticamente.
2. Expand on-demand: dispara subagente isolado que tem acesso ao path mount do arquivo temp, baixa via `download_file_content`, processa, e devolve só o destilado.

## Inputs

A skill recebe um dos dois:

1. **Caminho do arquivo header-only** (preferencial): geralmente `<workspace>/_Inbox/Reunioes/YYYY-MM-DD_HH-MM_<slug>.md`. A skill lê o frontmatter pra extrair `drive_id`, `titulo`, `tipo`, `participante` (se for 1:1).

2. **drive_id direto**: útil se a reunião ainda não está catalogada. Skill faz `search_files` no Drive para recuperar metadados, ou pede pro usuário fornecer título.

## Output

A skill ATUALIZA o arquivo header-only existente, preservando o frontmatter e o bloco "vive no Drive". Adiciona ao final:

1. Atualização no frontmatter: campos `expandido_em` (ISO 8601), `expandido_por` (`expand-meeting-generic_v0.1`), `tamanho_processado_bytes`.
2. Seção `## Resumo executivo`
3. Seção `## Decisões`
4. Seção `## Action items` (com dono e prazo se vierem da transcrição)
5. Seção `## Dúvidas e pendências`
6. Seção `## Sinais relevantes` (sinais comportamentais ou opiniões verbatim, sem diagnóstico psicológico)
7. Seção `## Citações ancoradas` (citações verbatim com timestamp se disponível)

Estrutura completa em `templates/output_template.md`.

## Fluxo de execução

1. Receber input. Se for caminho de arquivo, ler frontmatter e extrair `drive_id`, `titulo`, `tipo`, `participante`.
2. Verificar se o arquivo já tem `expandido_em` no frontmatter. Se sim, perguntar ao usuário se quer reexpandir (sobrescreve seções) ou pular.
3. Disparar UM subagente isolado (`general-purpose` no Cowork) com o prompt completo em `references/prompt_subagent.md`, passando `drive_id`, `titulo`, `tipo`, `participante`, e o caminho do arquivo destino.
4. Aguardar o subagente concluir. Ele devolve apenas status: `OK <bytes_processados>` ou `FAIL: <razão>`.
5. Se OK, confirmar com o usuário lendo as primeiras linhas das seções geradas (sanity check). Se FAIL, reportar razão e parar.
6. Atualizar log em `<workspace>/_Logs/sync_log.md` com a entrada `expand-meeting-generic YYYY-MM-DD HH:MM` (drive_id, status, bytes).

## Restrições absolutas

- NUNCA chamar `download_file_content` ou `read_file_content` diretamente da sessão principal. SEMPRE via subagente isolado. Esta é a regra técnica que justifica a existência da skill.
- NUNCA modificar o frontmatter original (data, drive_id, drive_url, tipo). Só ADICIONAR campos novos.
- NUNCA destruir o bloco "Transcrição completa preservada no Drive" do header-only. As novas seções vão DEPOIS dele.
- NUNCA inventar action items que não estão na transcrição. Listar "Nenhum action item explícito" se for o caso.
- NUNCA atribuir prazo a action item sem evidência verbatim no texto.
- NUNCA usar travessão em qualquer texto que escrever (frontmatter, seções, log).
- NUNCA diagnosticar a pessoa em `Sinais relevantes`. Capturar sinais comportamentais ou opiniões verbatim, não interpretações psicológicas.
- Output em pt-BR a menos que a transcrição esteja em outro idioma e o usuário pedir o destilado no mesmo idioma.

## Como invocar

Comandos típicos:

- "Expande a reunião de hoje com [pessoa]"
- "Roda expand-meeting-generic no arquivo 2026-05-04_11-19_1_1_<slug>.md"
- "Processa a última 1:1 com [pessoa]"
- "Expande as 3 últimas 1:1 com [pessoa]"

Para múltiplas reuniões, executar em sequência (NUNCA em paralelo: cada subagente consome contexto considerável, paralelismo aumenta risco de timeout).

## Pré-requisitos

- Conector Google Drive ativo (ou outro provider equivalente).
- Permissão de leitura na pasta de Drive onde as transcrições moram.
- Plugin `secondbrain-rosseto` instalado com `meeting-ingest-template` ativa (a skill espera arquivos header-only no padrão dela).

## Roadmap pós v0

Pendências para v0.2 ou superior, NÃO construir agora:

- Skill `consolida-acoes` que varre todas as reuniões expandidas dos últimos 14 dias e agrega action items por dono em uma view única.
- Skill `prep-1on1` que pega as 3 últimas 1:1 expandidas com uma pessoa e gera prep da próxima.
- Suporte a outras fontes de transcrição (OneDrive, Dropbox, Slack huddle).
