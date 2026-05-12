# Setup do plugin secondbrain-rosseto v0.1.0

> **Tempo total:** 25 a 30 minutos.
>
> **Funciona em:** macOS, Windows e Linux.
>
> **Pré-requisito:** Cowork desktop ou Claude Code instalado.

Este documento te leva do "instalei o plugin" até "Second Brain rodando" em passos pequenos. Faça uma vez, e use por toda a jornada.

## Passo 1: Cowork instalado e configurado

Antes do plugin, garanta que o Cowork está pronto:

1. **Settings → Geral:** idioma português (pt-BR), modelo Claude Sonnet (Opus pra tarefas pesadas), tema à sua escolha.
2. **Settings → Capabilities:** ativar memória persistente, web search, file system access. Code execution recomendado (opcional).
3. **Settings → Connectors:** instalar pelo menos Slack, Notion, Drive (Google ou OneDrive). Outros (Gmail, Calendar, Jira) opcionais conforme uso.
4. **Settings → Customize:** preencher com seu perfil mínimo (idioma, papel, preferências de comunicação).
5. **Settings → Cowork:** definir workspace folder (recomendado abaixo, escolha conforme seu sistema):

| Sistema | Workspace folder recomendado |
|---|---|
| macOS | `~/Documents/Claude/Projects/Second Brain/` |
| Windows | `C:\Users\<seu-usuario>\Documents\Claude\Projects\Second Brain\` |
| Linux | `~/Documents/Claude/Projects/Second Brain/` |

Autorize leitura e escrita na pasta.

Se faltar alguma dessas, volta nessa etapa antes de continuar.

## Passo 2: Criar o projeto SecondBrain no Claude

Dentro do Claude desktop:

1. Crie um projeto novo chamado `SecondBrain` (ou nome equivalente que faça sentido pro seu contexto).
2. Princípio operacional fundamental: a cada nova ação sobre algo do trabalho (preparar reunião, escrever doc, analisar problema, decidir algo), abra o projeto SecondBrain e inicie um **novo chat dentro dele**. Não use chats avulsos fora do projeto.
3. Quanto mais você usa, mais o SecondBrain te conhece.

## Passo 3: Baixar e instalar o plugin

Você tem 2 caminhos. Escolha o que faz mais sentido pra você.

### Caminho A, sem GitHub (recomendado pra maioria)

Não precisa de conta GitHub, git instalado, nem terminal. Funciona igual no Mac, Windows e Linux.

#### A.1, baixar

Acesse a página de releases do plugin no navegador: https://github.com/rosseto-caju/secondbrain-rosseto/releases/tag/v0.1.0

Clique no asset chamado `secondbrain-rosseto-0.1.0.plugin` na seção "Assets" e baixe o arquivo (40KB).

Ou, alternativamente, baixe o repo inteiro como ZIP:
- Vá pra home do repo em https://github.com/rosseto-caju/secondbrain-rosseto
- Clique no botão verde **Code** no canto direito da listagem de arquivos
- Clique em **Download ZIP**
- Salva o `secondbrain-rosseto-main.zip` (algo em torno de 50KB).

#### A.2, extrair

| Sistema | Como extrair |
|---|---|
| macOS | Duplo clique no `.zip` baixado. Pasta `secondbrain-rosseto-main` aparece ao lado. |
| Windows | Botão direito no `.zip` → "Extrair tudo..." → Confirma. |
| Linux | `unzip secondbrain-rosseto-main.zip` no terminal. |

Se você baixou o `.plugin` (tar.gz), extrai com:

| Sistema | Como extrair o .plugin |
|---|---|
| macOS | Terminal: `tar -xzf secondbrain-rosseto-0.1.0.plugin` |
| Windows | PowerShell: `tar -xzf secondbrain-rosseto-0.1.0.plugin` (Windows 10+ tem `tar` nativo) ou use o app 7-Zip |
| Linux | `tar -xzf secondbrain-rosseto-0.1.0.plugin` |

Em todos os casos, você vai terminar com uma pasta `secondbrain-rosseto/` extraída.

#### A.3, instalar no Cowork

1. Abre o Cowork desktop.
2. Vá em **Settings → Plugins → Install from local**.
3. Navegue até a pasta `secondbrain-rosseto/` que você extraiu.
4. Confirma a instalação.

O plugin aparece na lista de plugins instalados em poucos segundos.

### Caminho B, com git (avançado)

Pra quem é dev e quer acompanhar updates futuros via `git pull`:

| Sistema | Comando |
|---|---|
| macOS / Linux | Terminal: `git clone https://github.com/rosseto-caju/secondbrain-rosseto` |
| Windows | PowerShell: `git clone https://github.com/rosseto-caju/secondbrain-rosseto` |

Depois, mesmo passo A.3 (Settings → Plugins → Install from local, apontando pra pasta clonada).

## Passo 4: Inicializar o Second Brain

Com o plugin instalado, no Cowork desktop ou Claude Code, peça:

```
roda o second-brain-init
```

Você vai ser perguntado:

- Workspace path (default do seu sistema, ver tabela do Passo 1)
- Seu nome (vai pra placeholder das memórias)
- Seu cargo (opcional)

A skill cria toda a estrutura de pastas, arquivos meta, e prepara a primeira memória user.

**O que esperar de output:**

```
✅ Second Brain inicializado em <workspace>

Próximos passos:
1. Abra MEMORY.md e ajuste o índice se quiser.
2. Edite memory/user_<seu_nome>.md com seu perfil real.
3. Rode 'memory-add' pra adicionar suas primeiras memórias project, feedback ou reference.
```

## Passo 5: Editar a memória user inicial

Abra `memory/user_<seu-slug>.md` no editor da sua escolha.

| Sistema | Editores recomendados |
|---|---|
| macOS | TextEdit, VS Code, Cursor, Cowork mesmo |
| Windows | Notepad, Notepad++, VS Code, Cowork mesmo |
| Linux | gedit, nano, VS Code, Cowork mesmo |

A memória vem com placeholders. Edite com:

- Seu cargo, empresa, data de início, quem reporta pra você
- Como você pensa (CliftonStrengths, DISC, MBTI se tiver feito)
- Como trabalhar com você (regras concretas, ex: "sempre traga dados", "não use travessão")
- Estilo de liderança ou de IC
- Contexto recorrente (times, cadências, projetos ativos)

Esta memória é seu perfil estável. Vai ser carregada toda vez que a IA precisar de contexto sobre você.

## Passo 6: Adicionar primeiras memórias project, feedback, reference

```
roda o memory-add
```

A skill vai te perguntar:

- Tipo (user / project / feedback / reference)
- Nome curto
- Descrição em uma linha
- Conteúdo

Sugestão: comece adicionando 1 de cada tipo pra entender como funciona:

- **Project:** um projeto ativo seu agora (com decisões já tomadas, pendências, riscos)
- **Feedback:** uma regra de comportamento que você quer que a IA siga (ex: "nunca usar travessão")
- **Reference:** um ponteiro pra recurso externo (ex: doc canônico de branding da sua empresa)

## Passo 7: Ativar scheduled tasks (opcional, mas recomendado)

O plugin vem com 6 templates de scheduled tasks. Pra ativar:

1. Veja a documentação de cada uma em `scheduled_tasks/*/SKILL.md`.
2. Customize as variáveis (WORKSPACE, SLACK_DM_TO, etc) editando o SKILL.md correspondente.
3. No Cowork desktop, vá em Scheduled e ative as que fazem sentido.

Recomendação inicial: ativar `morning-briefing-template` e `weekly-synthesis-template`. Adicionar as outras conforme você ganha confiança.

## Passo 8: Validar que tudo funciona

Teste rápido:

1. No Cowork, abra o projeto SecondBrain, novo chat.
2. Digite: "leia minha memória user e me diga em 1 frase quem eu sou".
3. Se a IA retornar com seu cargo e contexto corretos, está funcionando.

Se algo falhar, veja `docs/limitations.md` pra problemas conhecidos e workaround.

## Próximos passos

Volte ao [Cookbook Second Brain](https://www.notion.so/35c560483c028119b5fbe0e133829bd5), Pílula 4 em diante. Cada pílula vai te pedir uma camada nova do sistema, e o plugin já tem as skills preparadas.

## Suporte por sistema

Se travar em algum passo específico:

| Sistema | Problemas conhecidos |
|---|---|
| macOS | Gatekeeper pode bloquear scripts não assinados. Solução: System Settings → Privacy & Security → Allow. |
| Windows | PowerShell pode pedir confirmação pra rodar scripts. Solução: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| Linux | Permissões de arquivo: `chmod +x` em scripts se necessário. |

Se nada disso resolver, abra issue no GitHub do repo ou pergunta no canal `#second-brain-claude` (pra galera da CAJU).
