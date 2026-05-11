---
name: memory-init
description: Cria a estrutura inicial de memória persistente do Second Brain em 4 tipos (user, project, feedback, reference) com templates vazios e MEMORY.md de partida. Roda uma vez por workspace.
version: 0.1.0
---

# memory-init

Skill que prepara a camada de memória persistente do Second Brain. Cria os 4 templates de memória, gera o MEMORY.md como índice, e deixa a primeira memória user pré-preenchida com placeholders pro usuário editar.

## Quando usar

- Logo após `second-brain-init`, na primeira instalação.
- Quando você quer "resetar" a memória depois de experimentação (cuidado, não sobrescreve memórias existentes mas reseta os exemplos).
- Quando o `memory/` foi apagado por engano e precisa ser recriado.

## Os 4 tipos de memória

| Tipo | Função | Exemplo |
|---|---|---|
| **user** | Perfil estável do dono. Cargo, estilo cognitivo, preferências de comunicação. | "user_rosseto.md" |
| **project** | Estado mutável de uma iniciativa em andamento. Decisões, status, pendências. | "project_lancamento_q3.md" |
| **feedback** | Regra de comportamento que você quer que a IA siga sempre. | "feedback_sem_travessao.md" |
| **reference** | Ponteiro para recurso externo (URL, ID, doc canônico). | "reference_branding_empresa.md" |

## Inputs

- **Owner name e role** (opcional, vem do contexto): pra preencher placeholders da memória user inicial.
- **Workspace path** (opcional, default `~/Documents/Claude/Projects/Second Brain/`): onde criar.

## Output

Cria a pasta `memory/` (se não existir) com:

- `MEMORY.md`: índice no formato canônico, agrupando memórias por tipo. Vazio inicialmente, com placeholders explicativos.
- `user_<owner_slug>.md`: memória user pré-preenchida com nome e cargo, esperando você editar com perfil real.
- `project_exemplo.md`: template de memória project, vazio com instruções inline.
- `feedback_exemplo.md`: template de memória feedback, vazio com instruções inline.
- `reference_exemplo.md`: template de memória reference, vazio com instruções inline.

E atualiza o `MEMORY.md` com 4 entradas de exemplo apontando para os templates acima.

## Fluxo de execução

1. Verificar se `memory/` existe. Se não, criar.
2. Para cada template (user, project, feedback, reference), copiar do `templates/` substituindo placeholders.
3. NÃO sobrescrever arquivo existente. Idempotência absoluta.
4. Gerar `MEMORY.md` (na raiz do workspace, não dentro de `memory/`) com:
   - Cabeçalho explicativo
   - 4 seções (User, Project, Feedback, Reference)
   - Entradas pra cada arquivo criado
5. Reportar ao usuário: quais arquivos foram criados vs mantidos.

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

A skill `memory-init` não consome memória, ela só cria a infra.

## Restrições

- NUNCA sobrescrever arquivo de memória existente. Cria só o que falta.
- NUNCA salvar PII, credenciais, identificadores governamentais nos templates.
- NUNCA fazer suposições sobre o usuário além do que foi explicitamente passado nos inputs.

## Mensagem final

```
✅ Memória inicializada em <workspace>/memory/

Próximos passos:
1. Edite memory/user_<owner_slug>.md com seu perfil real.
2. Use 'memory-add' pra adicionar memórias project, feedback ou reference.
3. Veja MEMORY.md como referência consultável.
```
