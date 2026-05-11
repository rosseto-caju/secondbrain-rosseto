# Setup do plugin secondbrain-rosseto v0.1.0

> **Tempo total:** 25 a 30 minutos.
>
> **Pré-requisito:** Cowork desktop ou Claude Code instalado.

Este documento te leva do "instalei o plugin" até "Second Brain rodando" em passos pequenos. Faça uma vez, e use por toda a jornada.

## Passo 1: Cowork instalado e configurado

Antes do plugin, garanta que o Cowork está pronto:

1. **Settings → Geral:** idioma português (pt-BR), modelo Claude Sonnet (Opus pra tarefas pesadas), tema à sua escolha.
2. **Settings → Capabilities:** ativar memória persistente, web search, file system access. Code execution recomendado (opcional).
3. **Settings → Connectors:** instalar pelo menos Slack, Notion, Drive (Google ou OneDrive). Outros (Gmail, Calendar, Jira) opcionais conforme uso.
4. **Settings → Customize:** preencher com seu perfil mínimo (idioma, papel, preferências de comunicação).
5. **Settings → Cowork:** definir workspace folder (recomendado `~/Documents/Claude/Projects/Second Brain/`). Autorizar leitura e escrita.

Se faltar alguma dessas, volta nessa etapa antes de continuar.

## Passo 2: Criar o projeto SecondBrain no Claude

Dentro do Claude desktop:

1. Crie um projeto novo chamado `SecondBrain` (ou nome equivalente que faça sentido pro seu contexto).
2. Princípio operacional fundamental: a cada nova ação sobre algo do trabalho (preparar reunião, escrever doc, analisar problema, decidir algo), abra o projeto SecondBrain e inicie um **novo chat dentro dele**. Não use chats avulsos fora do projeto.
3. Quanto mais você usa, mais o SecondBrain te conhece.

## Passo 3: Instalar o plugin

### Via Claude Code

```bash
# Clone o repo
git clone https://github.com/rosseto-caju/secondbrain-rosseto
cd secondbrain-rosseto

# Instale como plugin
claude plugin install .
```

### Via Cowork desktop

1. Settings → Plugins → Install from local
2. Navegue até a pasta clonada do repo
3. Confirme

## Passo 4: Inicializar o Second Brain

Com o plugin instalado, no Cowork desktop ou Claude Code:

```
roda o second-brain-init
```

Você vai ser perguntado:

- Workspace path (default: `~/Documents/Claude/Projects/Second Brain/`)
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

Abra `memory/user_<seu-slug>.md` no editor da sua escolha (Cowork mesmo, VS Code, qualquer um).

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
