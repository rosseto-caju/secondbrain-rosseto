---
name: living-note-refactor
description: Refatora uma nota viva existente para o padrão frontmatter YAML + sumário curado + ids estáveis em H2. Reduz custo de consulta de 75 a 80% (mensurado), permitindo que skills leiam o sumário primeiro e localizem seções específicas pelo id sem carregar a nota inteira.
version: 0.1.0
---

# living-note-refactor

Skill que pega uma nota viva grande (5+ subseções H2) e converte pra padrão Onda 2: frontmatter YAML com sumário e índice no topo, mais ids estáveis em todos os H2 do corpo.

## Quando usar

- Sua nota viva passou de 5 a 8 subseções e ficou cara de consultar.
- Skills do seu Second Brain começaram a carregar muito contexto pra responder pergunta pequena.
- Você quer fazer a primeira nota viva refatorada como exercício da Pílula 5.

NÃO usar em:
- Notas pequenas (menos de 5 subseções H2). Custo do refator é maior que o ganho.
- Notas que ninguém consulta. Se a nota não é lida nem por skills, nem por você, é candidato a aposentar, não a refatorar.
- Notas efêmeras (briefings, preps de 1:1). Vida útil curta, frontmatter completo é cosmético.
- Notas lidas sempre por inteiro pelo propósito (carta, onepager). Não tem ganho em quebrar.

## O padrão de nota viva pós-refator

```yaml
---
doc: <nome canônico da nota>
ultima_atualizacao: YYYY-MM-DD
fontes: ["fonte 1", "fonte 2"]
sumario: |
  Sumário curado de ~200 palavras.
  Foco em sinais ATIVOS críticos (estado atual), não histórico.
  Quem lê o sumário sabe o que está pegando fogo agora.
indice:
  - id: slug-h2-1
    titulo: "Título humano da seção 1"
  - id: slug-h2-2
    titulo: "Título humano da seção 2"
---

[corpo da nota com cada ## Título {#slug-id}]
```

## Inputs

A skill recebe:

1. **Caminho da nota** (obrigatório).
2. **Sumário inicial** (opcional, se omitido, gera sugestão a partir do conteúdo).
3. **Tag de fontes** (opcional, lista de origens onde a nota se alimenta).

## Output

A nota é REESCRITA mantendo o conteúdo H2 a H6 idêntico, mas:

- Frontmatter YAML adicionado no topo
- Cada `## Título` ganha sufixo `{#slug-id}` único
- Índice no frontmatter referencia todos os H2 do corpo
- Linha em branco depois do frontmatter, antes do primeiro título

A skill NÃO altera o conteúdo das seções. Só adiciona estrutura.

## Fluxo de execução

1. Ler a nota completa.
2. Detectar H2 (linhas começando com `## `). Para cada um, gerar slug-id usando `scripts/slugify_h2.py`.
3. Gerar índice a partir dos H2 e seus slugs.
4. Gerar sumário inicial usando IA pra extrair sinais ativos críticos do corpo (~200 palavras). Pedir confirmação ao usuário antes de salvar.
5. Montar frontmatter completo.
6. Reescrever a nota com:
   - Frontmatter no topo
   - Linha em branco
   - H1 original (se houver)
   - Para cada H2 do corpo, adicionar `{#slug-id}` no fim
   - Conteúdo abaixo de cada H2 mantido idêntico
7. Salvar com backup (cria `.bak` da versão original).
8. Reportar ao usuário: nota refatorada, X H2 detectados, ids gerados.

## Slug rules

Definidas em `scripts/slugify_h2.py`. Resumo:

- Lowercase
- Acentos removidos
- Espaços viram hífen
- Caracteres especiais removidos
- Máximo 50 caracteres
- Truncamento corta em palavra completa, não no meio

## Restrições absolutas

- NUNCA destruir conteúdo do corpo.
- NUNCA alterar H2 já existentes (só ADICIONAR `{#id}` no fim).
- NUNCA gerar id que conflite com outro id da mesma nota. Se conflitar, sufixar `-2`, `-3`, etc.
- NUNCA inventar fontes que não foram informadas pelo usuário.
- NUNCA usar travessão.
- Sempre criar backup `.bak` antes de salvar.

## Como invocar

- "Refatora a nota X pro padrão Onda 2"
- "living-note-refactor no <caminho>"
- "Aplica frontmatter+ids na minha nota Y"

## Mensuração esperada

A primeira nota refatorada deve mostrar redução de ~75 a 80% no custo de consulta focada (lendo só sumário ou só uma seção via id) vs leitura completa. Se ficar abaixo de 50%, é sinal de que a nota é muito pequena pra valer o refator.

## Roadmap pós v0

- Auto-deteção de notas candidatas a refator (varre `Conhecimento/` e sugere as que passaram do limite).
- Sumário gerado automaticamente sem precisar de confirmação humana.
- Validação de skills consumidoras (atualizar referências automaticamente quando id muda).
