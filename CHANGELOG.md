# Changelog

Todas as mudanças notáveis deste plugin são documentadas aqui.

O formato segue [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), e as versões seguem [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.4] - 2026-05-12

Patch de segurança no `memory-add`, motivado por smoke test em uso real.

### Fixed

- **`memory-add` agora pede confirmação explícita antes de salvar.** A v0.1.3 criava memórias sem dry-run, violando o princípio "as skills nunca tocam o que você já tem sem permissão". v0.1.4 adiciona Passo 3 obrigatório com plano detalhado (tipo, slug, caminho destino, preview do conteúdo, linha que vai pro índice) e pergunta "s/N". Sem confirmação, parar.

### Notes

- Bug encontrado durante smoke test do Rosseto em 12/05/2026. Skill criou memória sem pedir confirmação, comportamento divergente da `second-brain-init` e `memory-init` que pedem.
- Princípio reforçado: TODAS as skills que escrevem em disco têm dry-run + confirmação como default.

## [0.1.3] - 2026-05-11

Patch de schema-compliance. v0.1.2 ainda falhava na validação por campos não-padrão no plugin.json e estrutura inválida de pastas.

### Fixed

- **`plugin.json` reescrito como mínimo válido:** apenas `name`, `version`, `description`, `author.name`, `license`, `homepage`, `repository`, `keywords`. Removidos campos inválidos: `engines`, `skills` (array enumerado), `scheduledTasks`, `templates`, `docs`, `author.context`. Skills são descobertas automaticamente pelo Cowork pela pasta `skills/`, não precisam enumeração no manifesto.
- **Versão removida do frontmatter raiz dos SKILL.md** das 7 skills. Campo `version:` direto não é válido no schema de skill, deveria estar em `metadata:` se necessário.
- **Pasta `scheduled_tasks/` migrada pra `docs/scheduled-tasks-templates/`:** Cowork só reconhece os componentes oficiais (skills, agents, hooks, MCP, commands). `scheduled_tasks/` quebrava a validação. Os 6 templates de scheduled task seguem disponíveis como documentação consultável.

### Changed

- Sem mudanças funcionais nas skills. Conteúdo idêntico ao v0.1.2.

### Notes

- Versão recomendada de instalação: **v0.1.3 em diante**. Releases anteriores (0.1.0, 0.1.1, 0.1.2) não instalam por validação de schema.
- Origem dos bugs: schema oficial do Cowork descoberto via skill `cowork-plugin-management:create-cowork-plugin` e `references/component-schemas.md`. Schema é mais minimalista do que eu esperava: manifesto pequeno, componentes auto-descobertos.

## [0.1.2] - 2026-05-11

Patch de empacotamento, motivado por falha de instalação no Cowork desktop.

### Fixed

- **Estrutura do plugin agora segue o formato oficial do Cowork:**
  - `plugin.json` movido pra `.claude-plugin/plugin.json` (era na raiz, formato inválido)
  - Pacote distribuído como `.plugin` no formato ZIP (era tar.gz, formato inválido)
- v0.1.1 falhava na instalação com erro "File is not a valid plugin archive". v0.1.2 corrige.

### Changed

- Sem mudanças funcionais nas skills ou scheduled tasks. Conteúdo idêntico ao v0.1.1.

### Notes

- Versão recomendada de instalação: **v0.1.2 em diante**. Releases anteriores (0.1.0, 0.1.1) não instalam no Cowork pela validação de schema do plugin archive.
- Origem do bug: o formato `.plugin` esperado pelo Cowork é ZIP com `.claude-plugin/plugin.json` interno. Skill `cowork-plugin-management:create-cowork-plugin` esclareceu o schema oficial.

## [0.1.1] - 2026-05-11

Patch de segurança motivado por smoke test interno.

### Added

- Documento `docs/safety.md` com as 4 garantias técnicas do plugin (dry-run, detecção de populado, idempotência, confirmação de path).
- Seção "Segurança por design" no `README.md`.

### Changed

- `second-brain-init` (v0.1.0 → v0.1.1):
  - Modo dry-run obrigatório como default. Skill mostra plano antes de qualquer write.
  - Detecção de estado do workspace (vazio / parcial / populado).
  - Confirmação explícita do path do workspace antes de operar.
  - **Em workspace populado: pula criação de memórias placeholder e pula edição do MEMORY.md.**
- `memory-init` (v0.1.0 → v0.1.1):
  - Modo dry-run obrigatório como default.
  - Detecção de `memory/` populado e `MEMORY.md` com entradas curadas. Se detectado, pula tudo.
  - Confirmação explícita do path do workspace antes de operar.

### Fixed

- Bug latente: a v0.1.0 podia criar placeholders (`project_exemplo.md`, `feedback_exemplo.md`, etc) em workspace que já tinha memórias curadas, e poluir o MEMORY.md com entradas placeholder. v0.1.1 detecta e pula.

### Notes

- Princípio reforçado: "as skills nunca tocam o que você já tem".
- Sem mudanças em código de outras skills (`memory-add`, `expand-meeting-generic`, `md-converter`, `living-note-refactor`, `hiring-interview`).



## [0.1.0] - 2026-05-25

Lançamento inicial. Acompanha a Pílula 3 do Cookbook Second Brain.

### Added

- 7 skills:
  - `second-brain-init`: cria estrutura inicial de pastas e arquivos meta
  - `memory-init`: cria estrutura de memória em 4 tipos (user, project, feedback, reference)
  - `memory-add`: adiciona memória nova com frontmatter pronto e atualiza MEMORY.md
  - `expand-meeting-generic`: expande transcrição header-only via subagente isolado
  - `md-converter`: converte PDF, DOCX, Google Doc, HTML em markdown
  - `living-note-refactor`: refatora nota existente para padrão frontmatter + ids estáveis
  - `hiring-interview`: triagem de CV, geração de roteiro, scoring de transcrição. Universal: adapta a qualquer área profissional (tech, vendas, marketing, ops, finanças, CS, produto, design)
- 6 scheduled tasks (4 como template, 2 prontos):
  - `meeting-ingest-template` (template, cron 7h)
  - `morning-briefing-template` (template, cron 8h dias úteis)
  - `daily-sweep-template` (template, cron 22h dias úteis)
  - `weekly-synthesis-template` (template, cron sex 17h)
  - `monthly-consolidation` (pronto, cron dia 1)
  - `quarterly-archive` (pronto, cron jan/abr/jul/out)
- Templates de pastas, MEMORY.md, README.md
- Documentação: setup, architecture, migration, limitations
- Licença MIT

### Notes

- Esta versão pressupõe Cowork ou Claude Code instalado.
- Conectores Slack, Notion, Drive recomendados mas não obrigatórios para todas as skills.
- Achado técnico do limite de 25 mil tokens do Cowork por sessão é o que motivou a arquitetura header-only + expand on-demand das skills de meeting.
