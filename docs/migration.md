# Migration: trazer seu setup atual pro padrão do plugin

Você provavelmente já usa Notion, Obsidian, Roam, Drive ou alguma combinação. Este doc te ajuda a migrar o que faz sentido sem precisar começar do zero.

## Princípio geral

Não migre tudo. Migrar conteúdo morto vira ruído. A regra que funciona:

- **Conteúdo que você usa toda semana:** migra primeiro.
- **Conteúdo que você usa esporadicamente:** deixa onde está, cria reference no Second Brain apontando.
- **Conteúdo que você não tocou em 3 meses:** ignora ou arquiva.

## Migração de Notion

Cenário comum: você tem páginas Notion organizadas em hierarquia, com algumas páginas críticas e várias soltas.

### O que vai pra memória persistente

- **Páginas de perfil de stakeholder importante** → memória `reference` apontando pra URL Notion.
- **Páginas de projetos ativos com decisões e pendências** → memória `project` (resumo + ponteiro pra Notion).
- **Páginas com regras de comportamento que você definiu pro time ou pra você** → memória `feedback`.

### O que NÃO migra

- Docs colaborativos (atas de reunião, propostas em revisão): ficam no Notion. O plugin só referencia.
- Bases de conhecimento que outros usam (wiki de time): ficam no Notion. Não duplicar.

### Como migrar uma página Notion específica

1. Abra a página Notion.
2. Identifique se é candidato a project, feedback ou reference (ver `docs/architecture.md`).
3. Rode `memory-add` no Cowork passando:
   - Tipo (project / feedback / reference)
   - Nome curto da memória
   - Descrição em uma linha
   - Conteúdo: pode ser resumo + URL da página Notion, ou conteúdo extraído via `md-converter`.

## Migração de Obsidian

Você tem vault local com markdown e notas conectadas por links.

### Vantagem da Obsidian

Já tá em markdown. Migração é principalmente reorganização, não conversão.

### Estratégia

1. Identifique notas vivas grandes (5+ subseções) que merecem refator pro padrão Onda 2.
2. Copie pra `<workspace>/Conhecimento/` e rode `living-note-refactor` em cada uma.
3. Notas pequenas: deixe na Obsidian se você prefere editar lá. Ou migre pra `_Inbox/Processados/` se quiser tudo num lugar.
4. Backlinks da Obsidian: o plugin não preserva. Você vai precisar reconstruir as conexões via memórias `reference` ou via menções diretas no corpo.

## Migração de Roam Research

Estrutura de blocos do Roam não migra direto. Estratégia:

1. Exporte pages do Roam como markdown.
2. Identifique notas vivas (com várias outliner blocks) e converta pra notas H2-based no padrão Onda 2.
3. Use `md-converter` se o export ficou bagunçado.
4. Daily notes do Roam: viram briefings em `_Briefings/`.

## Migração de Drive (PDFs, DOCXs soltos)

Provavelmente o caso mais comum.

### Triagem

1. Liste os arquivos no Drive que você usa toda semana. Lista provavelmente é curta (5 a 20).
2. Pra cada um, decida:
   - **Ainda em iteração:** mantém no Drive, cria reference no Second Brain.
   - **Versão final:** baixa, converte com `md-converter`, salva em `Deliverables/` ou `Conhecimento/` conforme o tipo.
   - **Histórico que você consulta às vezes:** mantém no Drive, sem memória.
3. Demais arquivos do Drive: ignora. Eles ficam onde estão.

## Migração de e-mail / Gmail / Outlook

E-mail não vai pra Second Brain. O Second Brain pode TER skill que processa e-mail (digest matinal, triagem), mas não armazena e-mail.

Se você tem e-mails importantes que viraram referência (decisões, contratos, comunicação com stakeholder específico), arquive como reference apontando pra ID do e-mail no provedor, ou exporte como PDF e converta.

## Migração de tools de tarefa (Todoist, Things, TickTick)

Tasks do dia-a-dia ficam onde estão. O Second Brain trabalha em camada acima: ele referencia, prioriza, gera briefing, mas não substitui o gerenciador de tarefas.

Se você quer que o briefing matinal liste tasks atrasadas, customize `morning-briefing-template` pra puxar do conector da sua ferramenta (se o Cowork tiver suporte).

## Plano de migração realista

Sugestão de cronograma pro primeiro mês com o plugin:

- **Semana 1:** instalar plugin, rodar `second-brain-init`, editar memória user, criar 3 memórias (1 project, 1 feedback, 1 reference). Não migrar nada ainda.
- **Semana 2:** identificar 3 notas vivas candidatas a refator. Rodar `living-note-refactor` em cada uma. Criar reference apontando pras 5 fontes externas mais consultadas.
- **Semana 3:** ativar 2 scheduled tasks (`morning-briefing`, `weekly-synthesis`). Customizar variáveis. Observar resultados.
- **Semana 4:** ativar mais 2 scheduled tasks (`daily-sweep`, `meeting-ingest` se tiver Drive). Refinar memórias com base no que faltou.

Depois disso, a migração vira contínua: quando algo do passado virar relevante de novo, traz. Quando algo do passado deixar de ser relevante, arquiva.

## O que NÃO fazer

- **Migrar tudo de uma vez:** demora semanas, gera frustração, e quase nada do migrado vai ser usado.
- **Reescrever notas no formato novo antes de testar:** padrão Onda 2 é otimização. Vale a pena pra notas vivas que crescem. Não vale pra notas pequenas e estáveis.
- **Apagar fonte original:** o Second Brain coexiste com Notion, Drive, Obsidian. Não substitui. Apagar fonte cria risco de perda.
- **Tentar reproduzir 100% do Second Brain do Rosseto:** o cookbook explicita: cada um constrói o seu. O plugin entrega esqueleto, conteúdo é seu.
