# Limitations do plugin secondbrain-rosseto v0.1.0

Este doc é deliberadamente honesto sobre o que o plugin NÃO faz e onde ele falha. Lê antes de instalar pra evitar frustração.

## Limitações arquiteturais

### Limite de 25 mil tokens por sessão Cowork

**O problema:** tools MCP que retornam mais de 25K tokens cospem o resultado em arquivo temporário que a sessão principal não consegue acessar. Significa que você não pode pedir pro Claude "lê esse PDF de 80 páginas" diretamente.

**Workaround do plugin:** padrão header-only com expand on-demand. Skills como `expand-meeting-generic` usam subagente isolado pra processar conteúdo grande sem estourar contexto.

**Não resolvido:** se o seu workflow exige análise sintática de 200KB de texto em sessão única, o plugin não te ajuda. Use ferramenta especializada.

### Persistência depende do Cowork

**O problema:** memórias e arquivos vivem no seu workspace folder local. Se você troca de máquina sem sincronizar, perde tudo.

**Workaround:** sincronize seu workspace folder via iCloud, Dropbox, OneDrive ou similar. Ou commit periódico em git privado.

**Não resolvido:** sincronização real-time entre máquinas. O plugin não tem servidor próprio nem cloud sync.

### Conectores são externos

**O problema:** o plugin depende de conectores Cowork (Slack, Notion, Drive, etc) que não fazem parte deste plugin. Se um conector desligar ou mudar API, skills que dependem dele falham.

**Workaround:** falha-only-notify nas scheduled tasks alerta você. Ler `_Logs/sync_log.md` pra ver erros.

**Não resolvido:** estabilidade dos conectores. Isso é responsabilidade do Cowork.

## Limitações de escopo

### Não substitui Notion, Obsidian, Drive, Slack

O plugin opera EM CIMA dessas ferramentas. Não importa nem exporta pra elas (exceto via skills específicas). Se você quer um knowledge management que substitui tudo, este não é o caminho.

### Não tem interface visual rica

O plugin é skills, scheduled tasks e markdown. Não tem dashboard nativo, não tem timeline visual, não tem grafo de notas conectadas. Quem precisa disso pode complementar com Obsidian ou Notion como front, mantendo o plugin como motor.

### Não fala outros idiomas além de pt-BR por padrão

Skills e templates são em pt-BR. Customize seu Settings → Customize com idioma desejado e edite os SKILL.md pra adaptar tom (mas o esqueleto continua em pt-BR pelo plugin v0.1.0).

### Não vem com integrações específicas de empresa

Filtros Gmail, projetos Jira específicos, tags de Slack, OKRs, etc. Esses são configuração que cada um faz. Plugin é universal por design.

### Não tem GUI de instalação

Setup é via terminal ou Cowork desktop. Quem espera installer com next-next-finish, não vai gostar.

## Limitações de qualidade

### v0.1.0 é primeira versão

Bugs esperados. SKILL.md podem ter ambiguidade. Templates podem precisar ajuste. Scheduled tasks podem precisar tunning.

**Como reportar:** issue no GitHub, ou DM pro Rosseto via canal `#second-brain-claude` se você é parte da turma do cookbook.

### Testes automatizados ainda não existem

Cada skill foi validada manualmente. Não tem suite de testes que garante regressão. Para v1.0 isso entra.

### Documentação ainda incompleta

Docs em `docs/` cobrem o essencial mas não tudo. Edge cases descobertos por usuários alimentam a próxima versão.

## Limitações de privacidade e segurança

### O plugin não criptografa nada

Conteúdo do seu workspace folder é texto puro. Se alguém tem acesso à sua máquina, tem acesso à sua memória persistente. Ative file system encryption no OS se você lida com dados sensíveis.

### Você é responsável pelo que salva

O plugin tem regra de "nunca salvar PII" nas skills, mas é guideline, não enforcement automático. Se você forçar memória com CPF, ele vai aceitar.

### Memórias podem vazar pra outras pessoas

Se você compartilha o workspace folder, ou compartilha tela em conferência, o conteúdo das memórias fica visível. Cuidado com perfis de stakeholder, contexto sensível, decisões em curso.

### Conectores têm escopos próprios

O conector Slack tem permissões definidas pelo admin Slack. O Drive idem. O plugin opera dentro desses escopos, não os expande.

## O que o plugin NÃO faz

Lista resumida do que NÃO esperar:

- ❌ Substituir Notion, Obsidian, Drive, Slack
- ❌ Sincronizar entre máquinas em real-time
- ❌ Criptografar conteúdo
- ❌ Ter dashboard visual
- ❌ Detectar PII automaticamente
- ❌ Funcionar offline
- ❌ Funcionar sem Cowork ou Claude Code
- ❌ Falar outros idiomas além de pt-BR no v0.1.0
- ❌ Vir com integrações específicas de empresa pré-configuradas
- ❌ Ter testes automatizados (v0.1.0)
- ❌ Substituir teu cérebro

## Quando NÃO usar este plugin

Não vale instalar se:

- Seu trabalho é linear, contexto estável, baixa complexidade.
- Você não usa IA pra trabalho persistente (só pra tarefas one-off).
- Você não tem 25 a 30 minutos pra fazer setup inicial direito.
- Você espera plug-and-play sem customização.
- Sua empresa proíbe armazenar contexto profissional fora de sistemas corporativos.

Se mesmo lendo isso você quer instalar, ótimo. A documentação do `setup.md` te leva do zero ao "rodando".

## Como vamos evoluir

Cada versão do plugin vai endereçar 2 a 3 limitations por release. Não vai virar "tudo pra todos". A meta é manter o esqueleto enxuto e deixar o usuário customizar onde precisar.

Roadmap em `docs/architecture.md` no fim.
