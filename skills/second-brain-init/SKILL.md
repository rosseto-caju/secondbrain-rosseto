---
name: second-brain-init
description: One-shot setup do Second Brain. Cria a estrutura de pastas inicial, README explicativo na raiz, MEMORY.md esqueleto, e prepara o workspace pra primeira memória ser adicionada. Roda uma vez, idempotente em re-execuções.
version: 0.1.0
---

# second-brain-init

Skill de inicialização. Cria toda a estrutura de pastas e arquivos meta do Second Brain em um único passo. Idempotente: rodar duas vezes não destrói nada que já existe.

## Quando usar

- Primeira instalação do plugin, no workspace folder vazio ou quase vazio.
- Migração de uma pasta antiga pra estrutura padrão (a skill cria as pastas que faltam, sem mover arquivos existentes).
- Reset depois de experimentação que bagunçou a estrutura.

NÃO usar se você já tem Second Brain configurado e está só atualizando o plugin. Use `memory-init` ou `memory-add` pra ações pontuais.

## Inputs

A skill recebe (opcionais):

1. **Workspace path:** caminho da pasta raiz do Second Brain. Se omitido, pergunta ao usuário e sugere `~/Documents/Claude/Projects/Second Brain/`.
2. **Owner name:** seu nome (pra preencher templates). Se omitido, pega do Settings → Customize.
3. **Owner role:** seu cargo (opcional, pra contextualizar a memória user).

## Output

A skill cria as seguintes pastas no workspace path (se ainda não existirem):

```
<workspace>/
├── 00_Dashboard.html       (placeholder, pra você customizar depois)
├── _Decisoes_Abertas.md    (template vazio com instrução)
├── README.md               (mapa do território, gerado a partir do template)
├── MEMORY.md               (índice de memórias, gerado vazio)
│
├── Conhecimento/
├── _Briefings/
│   ├── Sintese_Mensal/
│   └── _Arquivo/
├── _Inbox/
│   ├── Processados/
│   └── Reunioes/
├── _Logs/
├── Deliverables/
├── Drafts/
├── _Templates/
├── memory/                 (onde memórias do MEMORY.md vão morar)
│   ├── user_<owner>.md     (pré-preenchido com placeholders)
│   ├── project_<exemplo>.md (template vazio)
│   ├── feedback_<exemplo>.md (template vazio)
│   └── reference_<exemplo>.md (template vazio)
└── skills/                 (placeholder pra skills custom suas)
```

## Fluxo de execução

1. Receber inputs ou perguntar ao usuário.
2. Verificar se workspace path existe e tem permissão de escrita. Se não, parar e reportar.
3. Para cada pasta acima, verificar existência. Criar a que faltar. Logar quais foram criadas.
4. Para cada arquivo meta (`README.md`, `MEMORY.md`, `00_Dashboard.html`, `_Decisoes_Abertas.md`), verificar existência. Se não existir, copiar do template substituindo placeholders. Se existir, NÃO sobrescrever, só logar "já existe, mantido".
5. Criar memórias iniciais em `memory/`:
   - `user_<owner_slug>.md` pré-preenchido com placeholder do nome e cargo
   - `project_exemplo.md`, `feedback_exemplo.md`, `reference_exemplo.md` como templates vazios pro usuário renomear depois
6. Atualizar `MEMORY.md` com as 4 entradas de exemplo.
7. Reportar ao usuário o que foi criado vs mantido, com link computer:// pro README.md.

## Templates usados

- `templates/pasta-tree-structure.txt`: descrição em texto da árvore (referência)
- `templates/README.md.template`: README inicial do workspace
- Templates de memória estão em `../memory-init/templates/` (a skill chama memory-init internamente para essa parte)

## Mensagem final ao usuário

```
✅ Second Brain inicializado em <workspace>

Próximos passos:
1. Abra MEMORY.md e ajuste o índice se quiser.
2. Edite memory/user_<seu_nome>.md com seu perfil real.
3. Rode 'memory-add' pra adicionar suas primeiras memórias project, feedback ou reference.
4. Volte ao Cookbook Second Brain pra Pílula 3 e siga o hands-on.
```

## Restrições

- NUNCA sobrescrever arquivo existente. Idempotência é regra dura.
- NUNCA mover arquivos do usuário entre pastas. A skill só cria, não reorganiza.
- NUNCA escrever em path fora do workspace folder definido.
- NUNCA criar pasta com nome que conflite com sistema operacional (ex: `~`, `/`, etc).

## Como debugar

- Rodar com `--dry-run` (a implementar): mostra o que faria sem criar arquivos.
- Logar tudo em `_Logs/init_<timestamp>.md` pra histórico.
