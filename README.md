# secondbrain-rosseto

> Plugin Cowork e Claude Code que entrega um Second Brain pronto pra instalar. Memória persistente em 4 tipos, estrutura de pastas tipadas com regras de roteamento, skills locais que executam fluxos repetitivos, e scheduled tasks que mantêm o sistema vivo.

## Segurança por design

**As skills nunca tocam o que você já tem.** É o princípio do plugin, e está implementado em código, não só na intenção:

- **Modo dry-run default.** Skills mostram primeiro o que vão fazer (lista exata de pastas e arquivos a criar). Só executam após confirmação explícita "s" do usuário.
- **Detecção de workspace populado.** Antes de qualquer write, a skill inspeciona se a pasta destino já tem conteúdo. Se tem, pula a criação de placeholders e nunca edita seu MEMORY.md.
- **Idempotência absoluta.** Mesmo no modo apply, se o arquivo já existe, é mantido intacto. Nenhuma skill sobrescreve, deleta, ou move arquivo seu.
- **Path sempre confirmado.** Antes de operar, a skill mostra qual workspace path vai usar e pede confirmação. Sem confirmação, não escreve nada.

Você pode instalar com a tranquilidade de que rodar `second-brain-init` ou `memory-init` num workspace que já tem suas memórias não vai poluir nada. A skill detecta, reporta, e pula.

Detalhes técnicos em [`docs/safety.md`](docs/safety.md).

**Versão:** 0.1.1 (em iteração)
**Autor:** Rafael Rosseto, Head de Tecnologia, Jornada do Operador, CAJU
**Acompanha o [Cookbook Second Brain Rosseto](https://www.notion.so/35c560483c028119b5fbe0e133829bd5)** (Pílulas 3 a 8 referenciam este plugin como `Mão na massa`)

## O que este plugin faz

Quando você instala, ele te dá em 30 minutos:

1. **Estrutura de pastas** com regras de roteamento explícitas (`Conhecimento/`, `_Inbox/`, `_Briefings/`, `Deliverables/`, `Drafts/`, `_Templates/`, `_Logs/`, `skills/`).
2. **Sistema de memória em 4 tipos** (user, project, feedback, reference) com `MEMORY.md` como índice.
3. **7 skills locais** prontas para invocar (second-brain-init, memory-init, memory-add, expand-meeting-generic, md-converter, living-note-refactor, hiring-interview).
4. **6 scheduled tasks** (4 como template, 2 prontas) que mantêm o sistema operando sozinho.
5. **Documentação** completa de setup, arquitetura, migração e limitações.

O resultado é o esqueleto operacional. O conteúdo (suas memórias, suas notas vivas, suas customizações) você constrói usando, ao longo das pílulas do cookbook.

## Setup em 30 minutos

Veja [`docs/setup.md`](docs/setup.md) para passo a passo com prints. Resumo em 2 caminhos:

### Caminho A, sem GitHub (recomendado pra maioria, Mac e Windows)

1. Baixe o ZIP do plugin pela página de releases:
   - Acesse https://github.com/rosseto-caju/secondbrain-rosseto/releases/tag/v0.1.0
   - Baixe o asset `secondbrain-rosseto-0.1.0.plugin` (40KB).
   - Ou clique no botão verde **Code → Download ZIP** na home do repo.
2. Extraia o arquivo no seu computador.
3. Abra o Cowork desktop → Settings → Plugins → **Install from local** → selecione a pasta extraída.
4. Dentro do Cowork, peça: `roda o second-brain-init`.
5. Pronto. Estrutura criada, primeira memória user pronta pra editar.

Não precisa de conta GitHub, git instalado, nem terminal. Funciona igual no Mac e no Windows.

### Caminho B, com git (avançado)

Pra quem é dev e quer acompanhar updates futuros via pull:

```bash
git clone https://github.com/rosseto-caju/secondbrain-rosseto
# Depois: instale via Cowork apontando pra essa pasta, mesmo passo 3 do Caminho A.
```

A primeira coisa que você vai querer fazer depois é editar `MEMORY.md` e a memória user inicial pra refletir quem você é.

## Princípios de design (importam pra você decidir o que customizar)

- **Header-only com expand on-demand:** nunca baixa conteúdo grande pra dentro do contexto da IA antes de precisar.
- **Stack atual + IA antes de ferramenta nova:** o plugin opera sobre o que você já tem (Notion, Slack, Drive), não substitui.
- **Pastas tipadas com regras explícitas:** cada pasta tem dono e ciclo de vida documentados.
- **Frontmatter primeiro, detalhe pontual via id:** notas vivas usam YAML topo + ids estáveis em H2 pra reduzir custo de leitura em 75 a 80%.

Detalhes em [`docs/architecture.md`](docs/architecture.md).

## O que este plugin NÃO faz

Não substitui Notion, Obsidian, Confluence ou Drive. Opera por cima deles.
Não tem conector Gmail nativo (use o conector Cowork oficial separado).
Não vem com integrações específicas de empresa (filtros Gmail, projetos Jira, etc). Esses são casos a customizar você mesmo.
Não cuida de segurança ou privacidade dos seus dados além das permissões que o Cowork já configura. Você é responsável pelo que salva e onde.
Não funciona sem Claude Code ou Cowork instalado.

Detalhes em [`docs/limitations.md`](docs/limitations.md).

## Como contribuir

Issue tracker e PRs aceitos. Padrão de commit: imperativo, em pt-BR ou en. Padrão de skill nova: SKILL.md no formato Anthropic, sem refs a contexto privado, com exemplo de uso.

## Licença

MIT. Veja [`LICENSE`](LICENSE).

## Origem

Este plugin foi extraído do Second Brain pessoal de Rafael Rosseto, construído em 2 meses como Head de Tecnologia na CAJU. As skills aqui foram despersonalizadas: removidas referências a CAJU, JOCA, projetos Jira específicos, e contexto privado. As versões CAJU-específicas (report-squad, report-head-jocca, digest-email-joca) ficaram fora do plugin e aparecem como cases ilustrativos no cookbook.

Se algo do plugin parece ainda específico demais, abra issue. A meta é universalidade.
