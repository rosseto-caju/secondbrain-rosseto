# Segurança por design

> **Princípio do plugin:** as skills nunca tocam o que você já tem. Você pode instalar e rodar com a tranquilidade de que seu workspace existente não vai ser poluído nem sobrescrito.

Este documento explica como esse princípio está implementado nas skills da v0.1.1.

## As 4 garantias técnicas

### 1. Modo dry-run obrigatório como default

Toda skill que escreve em disco (`second-brain-init`, `memory-init`, `memory-add`, `living-note-refactor`) começa em **modo dry-run**. Ela inspeciona o workspace, monta o plano de execução, e **mostra o plano antes de qualquer write**.

Pra executar de verdade, o usuário precisa:

1. Ler o plano apresentado.
2. Confirmar explicitamente com "s" ou "sim".
3. Ou rodar a skill com a flag `--apply`.

Sem confirmação explícita, a skill para. Sempre.

### 2. Detecção de workspace populado

Antes de criar qualquer arquivo placeholder, a skill detecta se o workspace já tem conteúdo. Lógica:

| Skill | Detecta | Comportamento se populado |
|---|---|---|
| `second-brain-init` | `memory/` com 1+ arquivo OU `MEMORY.md` com entradas OU `Conhecimento/` com arquivos | Modo "incremental": cria só pastas faltantes, PULA placeholders |
| `memory-init` | `memory/` com 1+ arquivo OU `MEMORY.md` com entradas além de placeholder | **PULA tudo**, só reporta estado atual |
| `memory-add` | Arquivo com mesmo nome já existe | Pergunta ao usuário antes de criar versão alternativa |
| `living-note-refactor` | Cria backup `.bak` da nota antes de refatorar | Sempre, em qualquer caso |

A detecção é regra dura. Se houver qualquer sinal de uso anterior do workspace, a skill se comporta de forma conservadora.

### 3. Idempotência absoluta no nível de arquivo

Mesmo depois da confirmação, no modo apply, a skill aplica uma última verificação antes de cada write:

```
Arquivo destino X existe? → Sim → PULA, registra "preservado: X"
Arquivo destino X existe? → Não → Cria do template, registra "criado: X"
```

Nenhuma skill do plugin tem operação que sobrescreve, deleta, ou move arquivo existente. Isso é regra de código, não recomendação.

### 4. Workspace path sempre confirmado

Antes de operar, a skill mostra explicitamente:

```
Workspace path detectado: /Users/<você>/Documents/Claude/Projects/Second Brain/
Origem: <Settings → Cowork | input direto | sugestão default>

Confirma operar nesse path? (s/N)
```

Sem confirmação, a skill não opera. Isso evita o cenário comum de "rodei a skill achando que era no workspace de teste mas tocou no real" (caso que motivou a v0.1.1).

## Modo de uso seguro recomendado

Pra primeiro contato com o plugin, ou pra testar em workspace que tem conteúdo importante:

1. **Crie um workspace de teste isolado.** Path tipo `~/Documents/Claude/Test/SecondBrain-Smoke/`.
2. **Mude temporariamente Settings → Cowork** pra apontar pra esse workspace de teste.
3. **Rode as skills no workspace de teste.** Observe o comportamento.
4. **Quando estiver confortável, volte Settings → Cowork pro workspace real.**
5. **Rode as skills no real.** Confiando que detecta o estado populado e respeita.

## Como verificar antes de rodar

Comandos úteis pra ver o estado do workspace antes de invocar skills:

```bash
# macOS / Linux
ls -la <workspace>/memory/
cat <workspace>/MEMORY.md | head -20

# Windows PowerShell
Get-ChildItem <workspace>\memory\
Get-Content <workspace>\MEMORY.md -Head 20
```

Se vê arquivos em `memory/` ou linhas em `MEMORY.md`, o workspace já está populado. A skill vai detectar isso e se comportar conservadoramente.

## Backup recomendado, mesmo com as garantias

Apesar das garantias, faça backup periódico do seu workspace. Razões:

- Bug humano (você apaga arquivo sem querer ao editar manualmente).
- Falha de disco.
- Mudança que você fez e quer reverter mas não tem versão anterior.

Recomendado: sincronizar workspace folder com iCloud, OneDrive, Dropbox, ou commit periódico em git privado.

## Reportando problemas de segurança

Se você encontrar comportamento da skill que viole alguma das 4 garantias acima (ex: skill sobrescreveu seu arquivo, criou placeholder em workspace populado, executou sem pedir confirmação), trate como bug de severidade alta:

1. Abra issue no GitHub do repo com tag "safety-bug"
2. Inclua: workspace path, skill invocada, comando exato, output esperado vs observado
3. Se possível, anexe log de `<workspace>/_Logs/<skill>_<timestamp>.md`

Patches de segurança ganham prioridade absoluta sobre features novas.

## Origem da v0.1.1

A v0.1.0 inicial não tinha confirmação explícita nem detecção de workspace populado. Em smoke test interno, identificamos risco real de poluir memória existente com placeholders. v0.1.1 corrige adicionando dry-run default obrigatório, confirmação explícita, e detecção de estado.

Patch motivado pelo princípio de não trair a confiança do usuário no plugin que ele acabou de instalar.
