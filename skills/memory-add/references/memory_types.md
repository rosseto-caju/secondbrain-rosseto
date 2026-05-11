# Referência: 4 tipos de memória

Esta referência é consultada pela skill `memory-add` quando o usuário não especifica o tipo da memória ou quando a skill precisa decidir qual tipo aplicar.

## User

**O que cobre:** perfil estável da pessoa dona do Second Brain. Cargo, estilo cognitivo, preferências de comunicação, contexto profissional duradouro.

**Sinais de que é user:**
- Texto sobre quem a pessoa é
- Como ela trabalha
- Preferências de comunicação ou tom
- Estilo cognitivo (CliftonStrengths, DISC, MBTI)

**Quantidade típica:** 1 arquivo por workspace (user_<owner>.md). Raramente muda.

**Quando atualizar:** a cada 3 meses, ou quando o cargo muda.

## Project

**O que cobre:** estado mutável de uma iniciativa em andamento. Decisões, status, pendências, pessoas envolvidas.

**Sinais de que é project:**
- Texto descreve uma iniciativa específica
- Tem datas ISO
- Lista pendências ou decisões tomadas
- Mencão a pessoas e prazos

**Quantidade típica:** 5 a 20 ativos por vez.

**Quando atualizar:** sempre que houver decisão, mudança de status, ou novo bloqueador. Sempre converter datas relativas em absolutas (ISO).

**Quando aposentar:** quando o projeto termina e o histórico tem casa em outro lugar (relatório final, doc Notion).

## Feedback

**O que cobre:** regra de comportamento que a IA deve seguir sempre. Tanto correções (depois que a IA errou) quanto validações (depois que a IA fez escolha não óbvia que foi aceita).

**Sinais de que é feedback:**
- Texto começa com "nunca", "sempre", "evite", "prefira"
- É uma regra geral, não um fato pontual
- Vai aplicar a múltiplas situações futuras

**Quantidade típica:** 5 a 30 ativas. Cresce devagar.

**Estrutura recomendada:**
- Regra (1 frase imperativa)
- Why (de onde a regra veio, qual situação criou)
- How to apply (quando a regra é acionada)

**Quando atualizar:** quando a regra muda ou ganha exceção.

**Quando aposentar:** quando a regra deixa de fazer sentido (mudança de contexto, ferramenta nova).

## Reference

**O que cobre:** ponteiro para recurso externo. URL canônica, ID de conector, doc fundamental, perfil de stakeholder, branding.

**Sinais de que é reference:**
- Texto contém URL, ID, ou caminho de arquivo externo
- É um ponteiro pra fonte da verdade que mora fora do Second Brain
- Skills vão consultar pra saber "onde está X"

**Quantidade típica:** 10 a 50.

**Quando atualizar:** quando o recurso muda de localização, ID, ou conteúdo material.

**Quando aposentar:** quando o recurso é deprecated ou substituído.

## Casos ambíguos

Algumas memórias podem caber em mais de um tipo. Regras de desempate:

- **Algo sobre o usuário que muda raramente** → user
- **Algo sobre o usuário que muda em dias** → project
- **Regra de como tratar o usuário** → feedback
- **Onde encontrar dado externo sobre o usuário** → reference

Se ainda assim ficar ambíguo, perguntar ao usuário qual tipo prefere.
