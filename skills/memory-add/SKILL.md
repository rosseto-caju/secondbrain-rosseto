---
name: memory-add
description: Adiciona uma nova memória persistente ao Second Brain do tipo certo (user, project, feedback ou reference) com frontmatter pré-preenchido. Atualiza o índice MEMORY.md automaticamente. Segura por design, sempre confirma o plano antes de salvar.
---

# memory-add

Skill que cria uma nova memória estruturada e atualiza o índice. Funciona como uma forma rápida de "salvar isso na memória" sem você precisar lembrar do formato exato do frontmatter.

**Princípio de segurança:** esta skill é segura por design. Sempre mostra o plano (tipo detectado, slug gerado, caminho destino, linha do índice) e pede confirmação explícita antes de salvar. Nada é gravado sem "s" ou "sim" do usuário.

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

## Fluxo de execução (com guardrails de segurança)

### Passo 0: detectar tipo (se não foi explicitado)

Se o usuário não informou o tipo, a skill detecta pelo conteúdo:
- Texto que descreve "quem eu sou", cargo, preferências → user
- Texto que descreve projeto em andamento, decisões, pendências → project
- Texto que começa com "nunca", "sempre", "prefira", "evite" → feedback
- Texto que contém URL, ID, ou ponteiro pra recurso externo → reference

Em caso ambíguo, perguntar explicitamente qual tipo o usuário quer.

### Passo 1: gerar slug e verificar conflito

- Aplicar regras de slug ao nome.
- Verificar se `memory/<tipo>_<slug>.md` já existe.
- Se existir: perguntar se o usuário quer sobrescrever, usar slug alternativo (ex: sufixar `-2`), ou cancelar.

### Passo 2: validar PII e tamanho

- Conteúdo NÃO pode ter PII óbvia (CPF, RG, passaporte, conta bancária, cartão, senha, token). Se detectar, alertar e perguntar se deve mascarar antes de salvar.
- Descrição NÃO pode passar de 150 caracteres. Se passar, sugerir versão curta.

### Passo 3: mostrar plano e pedir confirmação

Apresentar ao usuário o plano completo antes de qualquer write:

```
Plano de execução pra memory-add:

Tipo detectado: <user|project|feedback|reference>
Nome: <name>
Slug: <slug>
Arquivo destino: memory/<tipo>_<slug>.md
Descrição (vai pro MEMORY.md): "<description>"

Conteúdo (primeiras 3 linhas):
<preview>

MEMORY.md vai receber linha nova em ## <Tipo>:
- [<name>](memory/<tipo>_<slug>.md): <description>

Ações destrutivas: NENHUMA.

Confirma criar? (s/N)
```

Se resposta diferente de "s" ou "sim", parar e responder "Cancelado pelo usuário, nenhuma memória criada".

### Passo 4: aplicar (só depois da confirmação)

- Criar `memory/<tipo>_<slug>.md` com frontmatter pronto e conteúdo passado.
- Atualizar `MEMORY.md` adicionando linha na seção correspondente (manter ordem alfabética dentro da seção).
- Ambas as escritas verificam uma última vez se arquivo destino existe (race guard).

### Passo 5: reportar

```
✅ Memória criada: <tipo>_<slug>.md
   Caminho: memory/<tipo>_<slug>.md
   Adicionada ao índice em ## <Tipo>.

Quer adicionar mais alguma memória ou ver o índice atualizado?
```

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

Mantém ordem alfabética dentro da seção. NUNCA edita seções de outros tipos. NUNCA reescreve linhas existentes.

## Restrições absolutas

- **NUNCA prosseguir sem confirmação explícita do plano.** Default é parar.
- **NUNCA sobrescrever memória existente sem perguntar.** Slug conflitante exige decisão do usuário.
- **NUNCA salvar PII** (CPF, RG, passaporte, conta bancária, cartão, senha, token).
- **NUNCA salvar contexto sensível de carreira de outras pessoas** (avaliação de performance, conflito interpessoal, dados de saúde).
- **NUNCA editar linhas existentes do MEMORY.md.** Só adiciona.
- **NUNCA usar travessão.** Use vírgula, ponto, dois pontos.
- Output em pt-BR a menos que o usuário especifique outro idioma.

## Como invocar

Comandos típicos:

- "memory-add: salva como project que decidi X em Y por causa de Z"
- "memory-add: regra de feedback, não me dar resposta de 1000 palavras quando eu pedir 100"
- "memory-add: reference, doc canônico do branding mora em <URL>"

A skill identifica o tipo pelo conteúdo se não for explicitado, e sempre confirma o plano com o usuário antes de salvar.

## Origem da v0.1.4

A v0.1.3 não pedia confirmação antes de salvar (smoke test 12/05/2026 detectou). v0.1.4 corrige adicionando dry-run + confirmação obrigatória, alinhando com a regra "as skills nunca tocam o que você já tem sem permissão".
