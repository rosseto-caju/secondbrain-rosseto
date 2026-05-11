---
name: memory-add
description: Adiciona uma nova memória persistente ao Second Brain do tipo certo (user, project, feedback ou reference) com frontmatter pré-preenchido. Atualiza o índice MEMORY.md automaticamente.
version: 0.1.0
---

# memory-add

Skill que cria uma nova memória estruturada e atualiza o índice. Funciona como uma forma rápida de "salvar isso na memória" sem você precisar lembrar do formato exato do frontmatter.

## Quando usar

- Aprendeu algo sobre você ou sobre o trabalho que vai valer pra próxima conversa.
- Tomou uma decisão num projeto que precisa ser lembrada.
- Detectou regra de comportamento da IA que quer fixar.
- Encontrou recurso externo que vale ponteiro.

## Inputs (perguntar se não vier)

1. **Tipo da memória:** user, project, feedback, reference
2. **Nome curto:** o que vai virar `name` no frontmatter
3. **Descrição em uma linha:** vai virar `description` no frontmatter (e linha do índice)
4. **Conteúdo:** texto do corpo da memória

## Output

A skill cria um arquivo em `memory/<tipo>_<slug>.md` com frontmatter padrão e o conteúdo passado, e atualiza `MEMORY.md` adicionando a linha correspondente na seção certa.

## Slug do arquivo

Gerado a partir do `name`:
- minúsculas
- espaços viram hífen
- acentos removidos
- caracteres especiais removidos
- max 50 caracteres

Exemplo: nome "Reestruturação JOCA Q3 2026" vira slug "reestruturacao-joca-q3-2026".

## Frontmatter gerado

```yaml
---
name: <nome passado pelo usuário>
description: <descrição passada pelo usuário>
type: <tipo passado pelo usuário>
---
```

Para tipo `project`, adicionar campos extras:
```yaml
ultima_atualizacao: <data ISO de hoje>
status: ativo
```

## Atualização do MEMORY.md

A skill localiza a seção correspondente ao tipo no índice (## User, ## Project, ## Feedback, ## Reference) e adiciona a linha:

```markdown
- [<name>](memory/<tipo>_<slug>.md): <description>
```

Mantém ordem alfabética dentro da seção.

## Validações antes de criar

1. Tipo é um dos 4 válidos (user, project, feedback, reference). Se não, parar e pedir.
2. Slug não conflita com arquivo existente. Se conflitar, perguntar se quer sobrescrever ou usar slug alternativo.
3. Descrição cabe em ~150 caracteres (limite do índice). Se passar, sugerir versão curta.
4. Conteúdo não tem PII óbvia (CPF, e-mail pessoal, telefone). Se detectar, alertar antes de salvar.

## Restrições absolutas

- NUNCA salvar PII (CPF, RG, passaporte, conta bancária, cartão, senha, token).
- NUNCA salvar contexto sensível de carreira de outras pessoas (avaliação de performance, conflito interpessoal, dados de saúde).
- NUNCA usar travessão. Use vírgula, ponto, dois pontos.
- Output em pt-BR a menos que o usuário especifique outro idioma.

## Como invocar

Comandos típicos:

- "memory-add: salva como project que decidi X em Y por causa de Z"
- "memory-add: regra de feedback, não me dar resposta de 1000 palavras quando eu pedir 100"
- "memory-add: reference, doc canônico do branding mora em <URL>"

A skill identifica o tipo pelo conteúdo se não for explicitado, e confirma com o usuário antes de salvar.

## Output ao usuário

```
✅ Memória criada: <tipo>_<slug>.md
   Adicionada ao índice em ## <Tipo>.
   Caminho: memory/<tipo>_<slug>.md
   
Quer adicionar mais alguma memória ou ver o índice atualizado?
```
