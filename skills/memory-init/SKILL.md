---
name: memory-init
description: Cria a estrutura inicial de memória persistente do Second Brain em 4 tipos (user, project, feedback, reference) com templates vazios e MEMORY.md de partida. Segura por design, detecta memória existente e pula criação de placeholders nesse caso. NUNCA sobrescreve.
version: 0.1.1
---

# memory-init

Skill que prepara a camada de memória persistente do Second Brain. Cria os 4 templates de memória, gera o MEMORY.md como índice, e deixa a primeira memória user pré-preenchida com placeholders pro usuário editar.

**Princípio de segurança:** esta skill é segura por design. Detecta se `memory/` já tem conteúdo e, nesse caso, **PULA criação de placeholders e PULA edição do MEMORY.md**. Você nunca terá sua memória existente poluída por placeholders. Confirmação explícita do plano antes de qualquer write.

## Quando usar

- Logo após `second-brain-init`, na primeira instalação em workspace vazio.
- Quando o `memory/` foi apagado por engano e precisa ser recriado.

NÃO usar pra "resetar" memórias existentes. A skill detecta memórias existentes e pula a criação automaticamente.

## Os 4 tipos de memória

| Tipo | Função | Exemplo |
|---|---|---|
| **user** | Perfil estável do dono. Cargo, estilo cognitivo, preferências de comunicação. | "user_<seu_nome>.md" |
| **project** | Estado mutável de uma iniciativa em andamento. Decisões, status, pendências. | "project_lancamento_q3.md" |
| **feedback** | Regra de comportamento que você quer que a IA siga sempre. | "feedback_sem_travessao.md" |
| **reference** | Ponteiro para recurso externo (URL, ID, doc canônico). | "reference_branding_empresa.md" |

## Inputs

- **Workspace path** (obrigatório, sem default): onde criar. Skill exige path explícito ou confirmação do path do Settings → Cowork.
- **Owner name e role** (opcional): pra preencher placeholders da memória user inicial.
- **`--apply` flag** (booleana, default `false`): sem essa flag, modo dry-run. Mostra plano e não escreve.

## Output (se workspace vazio)

Cria a pasta `memory/` (se não existir) com:

- `MEMORY.md`: índice no formato canônico, agrupando memórias por tipo.
- `user_<owner_slug>.md`: memória user pré-preenchida com nome e cargo.
- `project_exemplo.md`: template de memória project.
- `feedback_exemplo.md`: template de memória feedback.
- `reference_exemplo.md`: template de memória reference.

E atualiza o `MEMORY.md` na raiz do workspace com 4 entradas de exemplo apontando para os templates acima.

## Output (se workspace populado)

**Não cria placeholders. Não edita MEMORY.md.** Reporta ao usuário "memory/ já tem conteúdo, pulando criação de placeholders. Use `memory-add` pra adicionar memórias novas".

Pode criar a pasta `memory/` se ela mesma não existir (caso de pasta `memory/` deletada acidentalmente), mas sem populá-la com placeholders se MEMORY.md tem entradas.

## Fluxo de execução

### Passo 0: confirmar workspace path

```
Workspace detectado: <path>
Origem: <Settings → Cowork | input direto>

Confirma operar nesse path? (s/N)
```

Sem "s" ou "sim" explícito, parar.

### Passo 1: detectar estado de memória

Inspecionar `<workspace>/memory/` e `<workspace>/MEMORY.md`:

- `memory/` existe? Quantos arquivos contém?
- `MEMORY.md` existe? Quantas entradas (linhas com `- [`)?
- Algum desses arquivos placeholder existe (`user_*`, `project_exemplo`, `feedback_exemplo`, `reference_exemplo`)?

Classificar em:

| Estado | Critério | Comportamento |
|---|---|---|
| **Vazio** | `memory/` não existe OU existe vazio E MEMORY.md ausente ou vazio | Cria tudo (pasta, templates, MEMORY.md) |
| **Parcial** | `memory/` existe vazio mas MEMORY.md já tem entradas | Cria templates faltantes, NÃO toca MEMORY.md |
| **Populado** | `memory/` tem 1+ arquivo NÃO placeholder | **PULA tudo, só reporta estado atual** |

### Passo 2: montar plano

```
Plano de execução pra memory-init em <workspace>:

Estado detectado: <vazio|parcial|populado>

Ações que serão tomadas:
- <lista exata ou "Nenhuma, workspace já tem memória populada">

Arquivos preservados (não tocados):
- <lista>

Ações destrutivas: NENHUMA.
```

### Passo 3: confirmação explícita

```
Confirma aplicar esse plano? (s/N)
```

Sem confirmação, parar.

### Passo 4: aplicar (só depois da confirmação)

Executar SOMENTE o que estava no plano confirmado. Para cada arquivo:

- Verificar uma última vez que não existe (race condition guard).
- Copiar do template substituindo placeholders.
- NUNCA sobrescrever.

### Passo 5: reportar

```
✅ memory-init concluído

Estado final do workspace: <vazio inicializado | parcial complementado | populado, inalterado>
Arquivos criados: <lista ou "nenhum">
Arquivos preservados: <lista>

Próximos passos:
1. <ajustado conforme estado>
```

## Estrutura padrão de cada memória

Toda memória começa com frontmatter YAML:

```yaml
---
name: <nome curto>
description: <descrição em uma linha>
type: <user|project|feedback|reference>
---
```

E segue o padrão específico do tipo. Os templates têm exemplos comentados pro usuário substituir.

## Como skills consomem memória

Toda skill que precisa contexto faz:

1. Lê `MEMORY.md` (índice, ~150 caracteres por linha)
2. Identifica memórias relevantes pela descrição
3. Lê só as memórias relevantes (geralmente 2 a 5)
4. Trabalha com esse contexto carregado

A skill `memory-init` não consome memória, ela só cria a infra (e SÓ se necessário).

## Restrições absolutas

- **NUNCA sobrescrever arquivo de memória existente.** Cria só o que falta.
- **NUNCA editar MEMORY.md se ele já tem entradas curadas pelo usuário.** Detectar e pular.
- **NUNCA criar placeholders se `memory/` já tem conteúdo.**
- **NUNCA salvar PII, credenciais, identificadores governamentais** nos templates.
- **NUNCA fazer suposições sobre o usuário** além do que foi explicitamente passado nos inputs.
- **NUNCA prosseguir sem confirmação humana explícita do plano.**

## Mensagem final

Variação conforme estado detectado:

**Vazio (inicializado do zero):**
```
✅ Memória inicializada em <workspace>/memory/
Criados: user_<slug>, project_exemplo, feedback_exemplo, reference_exemplo, MEMORY.md

Próximos passos:
1. Edite memory/user_<owner_slug>.md com seu perfil real.
2. Use 'memory-add' pra adicionar memórias project, feedback ou reference.
3. Veja MEMORY.md como referência consultável.
```

**Populado (pulado):**
```
ℹ️ Memória já populada em <workspace>/memory/.

Encontrei <N> arquivos de memória e MEMORY.md com <M> entradas. Como você já tem memórias curadas, NÃO criei placeholders nem editei o MEMORY.md.

Pra adicionar memória nova, use 'memory-add'. Pra ver memórias existentes, abra MEMORY.md.
```

## Origem da v0.1.1

A v0.1.0 inicial criava placeholders sem detectar workspace populado, risco de poluir MEMORY.md de quem já tinha memórias curadas. v0.1.1 corrige adicionando detecção de estado e dry-run default obrigatório.
