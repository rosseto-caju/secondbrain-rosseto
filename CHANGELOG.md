# Changelog

Todas as mudanças notáveis deste plugin são documentadas aqui.

O formato segue [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), e as versões seguem [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
