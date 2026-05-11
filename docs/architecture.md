# Arquitetura do plugin secondbrain-rosseto

Este doc explica os princípios de design e as decisões que motivaram a estrutura atual. Leitura recomendada antes de customizar ou contribuir com o plugin.

## Princípios

O plugin é organizado em torno de 4 princípios operacionais que aparecem repetidos em cada decisão:

### 1. Header-only com expand on-demand

Nunca baixe um pedaço grande de informação para dentro do contexto da IA até precisar daquele pedaço específico. Cataloga primeiro com metadados leves, expande sob demanda quando vai usar.

**Por quê:** o Cowork tem limite de 25 mil tokens por sessão. Tools MCP que retornam mais que isso cospem o resultado em arquivo temporário inacessível pela sessão principal. Tentar baixar transcrição de 80KB direto trava.

**Onde aparece:**
- `meeting-ingest-template`: cataloga reuniões em modo header-only.
- `expand-meeting-generic`: usa subagente isolado pra processar conteúdo grande.

### 2. Stack atual + IA antes de ferramenta nova

Toda vez que aparece decisão entre comprar ferramenta nova e evoluir o stack atual com IA, começamos pela segunda. A economia em UX da nova precisa ser maior que ~80% do custo total de adoção pra justificar.

**Por quê:** custo de adoção é maior que custo de ferramenta. Stack atual + IA tem time-to-value menor.

**Onde aparece:**
- Plugin opera sobre Notion, Slack, Drive existentes em vez de substituí-los.
- `hiring-interview` opera sobre PDFs e Google Docs em vez de exigir ATS dedicado.

### 3. Pastas tipadas com regras de roteamento explícitas

Cada pasta tem dono e ciclo de vida documentados. Sem regras explícitas, estrutura morre em 3 meses.

**Por quê:** automação só funciona se a estrutura tem dono. Skills e scheduled tasks precisam saber onde procurar e onde escrever.

**Onde aparece:**
- `second-brain-init` cria a árvore canônica.
- README.md.template documenta as 6 regras de roteamento.
- Cada SKILL.md respeita as pastas (não escreve em qualquer lugar).

### 4. Frontmatter primeiro, detalhe pontual via id

Toda nota viva grande começa por frontmatter YAML com sumário curado e índice de subseções com ids estáveis. Skills leem o sumário primeiro (custo barato), localizam id da seção específica, fazem grep, e leem só aquela seção.

**Por quê:** custo de consulta é requisito de design, não efeito colateral. Reduz consulta de 15K pra 3 a 5K tokens (75 a 80%).

**Onde aparece:**
- `living-note-refactor`: aplica o padrão em notas existentes.
- `daily-sweep-template`: respeita o padrão pra atualizar notas vivas sem destruí-las.
- Memórias do `memory-init` já vêm com frontmatter.

## Camadas

```
┌─────────────────────────────────────────────────────────┐
│ CAMADA 5: Skills custom suas (em <workspace>/skills/)   │
├─────────────────────────────────────────────────────────┤
│ CAMADA 4: Scheduled tasks (manutenção automática)       │
│ - meeting-ingest, morning-briefing, daily-sweep,        │
│   weekly-synthesis, monthly-consolidation,              │
│   quarterly-archive                                      │
├─────────────────────────────────────────────────────────┤
│ CAMADA 3: Skills locais (operações on-demand)           │
│ - second-brain-init, memory-init, memory-add,           │
│   expand-meeting-generic, md-converter,                 │
│   living-note-refactor, hiring-interview                │
├─────────────────────────────────────────────────────────┤
│ CAMADA 2: Memória persistente (4 tipos)                 │
│ - user, project, feedback, reference                    │
├─────────────────────────────────────────────────────────┤
│ CAMADA 1: Estrutura de pastas tipadas                   │
│ - Conhecimento, _Inbox, _Briefings, _Logs, etc          │
└─────────────────────────────────────────────────────────┘
```

Camadas inferiores são pré-requisito das superiores. `second-brain-init` cria a Camada 1. `memory-init` popula a Camada 2. As skills usam Camadas 1 e 2 pra operar (Camada 3). Scheduled tasks orquestram skills (Camada 4). Suas customizações ficam na Camada 5, sem mexer nas anteriores.

## Decisões importantes registradas

### Por que 4 tipos de memória, não 5 ou 3

User, project, feedback, reference cobrem o espaço com complementaridade clara: identidade estável vs estado mutável vs regras vs ponteiros. 5 tipos vira ambíguo (qual a diferença entre "knowledge" e "reference"?). 3 tipos perde a separação importante entre "como você é" e "como você quer ser tratado" (user vs feedback).

### Por que MEMORY.md como índice, não banco

Markdown plain-text. Lido por humano, IA, e qualquer skill. Não exige banco. Limita o tamanho (~200 linhas) o que força disciplina de manutenção.

### Por que slug-id estável em H2

Permite que skills referenciem seções específicas sem ler arquivo inteiro. Estabilidade do id (mesmo quando título muda) garante que links externos não quebrem.

### Por que 6 templates de scheduled tasks, não 1 grande

Cada task tem cron diferente, função diferente, e cargas diferentes. Juntar viraria orquestrador frágil. Separadas, cada uma é simples e debuggável.

### Por que o plugin não inclui report-squad ou digest-email-joca

São CAJU-específicas. Hardcoded em projetos Jira, filtros Gmail, labels do contexto da CAJU. Despersonalizar elas exigia reescrever quase do zero, e o resultado não seria útil universalmente. Ficam como cases ilustrativos no cookbook (Pílulas 6 e 7), sem código instalável.

## Como o plugin coexiste com seu Second Brain existente (se você já tem)

Se você já tem pasta de Second Brain, o plugin NÃO sobrescreve nada existente. `second-brain-init` é idempotente: só cria pastas e arquivos que faltam. Memórias existentes são preservadas. Skills custom suas em `skills/` ficam intactas.

A única coisa que pode conflitar é se você já tem skill com o mesmo nome de uma do plugin (ex: você já criou `memory-add`). Nesse caso, o plugin avisa antes de instalar e pede que você renomeie a sua ou pule a instalação dessa skill.

## Roadmap de longo prazo (informativo, sem compromisso)

- **v0.2:** auto-deteção de notas candidatas a refator. Skill `consolida-acoes` que agrega action items de reuniões expandidas. Skill `prep-1on1` que gera prep da próxima 1:1 a partir das anteriores.
- **v0.3:** suporte a mais provedores de transcrição (Otter, Granola, Fathom). Conector Linear. Skill de sumário automático de docs longos.
- **v1.0:** estável, com testes automatizados e documentação completa.

Sem prazo. Roadmap vive de feedback dos usuários do v0.
