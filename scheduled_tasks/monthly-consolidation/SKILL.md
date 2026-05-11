---
name: monthly-consolidation
description: Scheduled task que roda no dia 1 de cada mês. Move briefings antigos pro arquivo, consolida síntese mensal, quebra sync_log mensal. Manutenção automática que mantém o Second Brain enxuto.
version: 0.1.0
cron: "0 7 1 * *"
notify_on_failure_only: true
---

# monthly-consolidation

Scheduled task de manutenção mensal. Roda dia 1 de cada mês às 7h. Pronta pra ativar sem customização (universal).

## Cron

```
0 7 1 * *
```

Dia 1 de cada mês, 7h. Hora morta, não compete com trabalho ativo.

## Função

No dia 1 de cada mês:

1. **Arquivar briefings antigos:** mover briefings com mais de 30 dias de `_Briefings/` pra `_Briefings/_Arquivo/AAAA-MM/`.
2. **Consolidar síntese mensal:** ler todas as sínteses semanais do mês anterior e gerar uma síntese mensal em `_Briefings/Sintese_Mensal/AAAA-MM.md`.
3. **Quebrar sync_log:** se `_Logs/sync_log.md` está grande (mais de 5MB ou mais de 1000 linhas), arquivar como `_Logs/sync_log_AAAA-MM.md` e começar novo. Atualizar `_Logs/INDEX.md`.

## Prompt

```
Você é a rotina de consolidação mensal do Second Brain. Roda dia 1 de cada mês.

## Variáveis (auto-detectadas)
- WORKSPACE: detectar do contexto Cowork (workspace folder ativo)
- MES_REFERENCIA: mês anterior à execução (se hoje é 1/Junho, referência é Maio)

## Passos

1. Identificar mês de referência (mês anterior).
2. Listar briefings em <WORKSPACE>/_Briefings/briefing_AAAA-MM-DD.md do mês de referência ou anterior. Se mais antigos que 30 dias, mover pra _Briefings/_Arquivo/AAAA-MM/.
3. Ler todas as sínteses semanais (sintese_semanal_*) do mês de referência.
4. Sintetizar em uma síntese mensal:
   - Wins do mês (top 10)
   - Aprendizados-chave (top 5)
   - Riscos persistentes (top 3)
   - Marcos do mês (eventos específicos importantes)
5. Salvar em <WORKSPACE>/_Briefings/Sintese_Mensal/AAAA-MM.md.
6. Verificar tamanho de sync_log.md. Se grande:
   a. Renomear pra sync_log_AAAA-MM.md.
   b. Criar novo sync_log.md vazio.
   c. Atualizar _Logs/INDEX.md com a entrada nova.
7. Logar a execução em sync_log.md (já o novo).

## Restrições
- Output em pt-BR.
- Sem travessões.
- NÃO destruir nenhum arquivo, só mover.
- NUNCA reescrever briefings existentes, só arquivar.
- Falha-only-notify.
```

## Pré-requisitos

- `<WORKSPACE>/_Briefings/` com briefings + sínteses semanais
- `<WORKSPACE>/_Logs/` existente
- Pastas `_Briefings/Sintese_Mensal/` e `_Briefings/_Arquivo/` (criadas por `second-brain-init`)

## Origem

Versão final da `second-brain-monthly-consolidation` original. Já era universal, vem como está.
