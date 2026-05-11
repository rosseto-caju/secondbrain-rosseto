---
name: hiring-interview
description: Automação completa do processo de entrevista de contratação para qualquer área (tecnologia, vendas, marketing, operações, finanças, customer success, produto, design, etc). Use quando precisar (1) triar candidatos comparando CVs em PDF com uma JD, (2) gerar roteiro de entrevista personalizado direto da JD, (3) avaliar candidatos após a entrevista, ou (4) pontuar transcrição de entrevista contra critérios objetivos. Output sempre em HTML interativo com 3 abas.
version: 0.1.0
---

# hiring-interview

Skill universal de recrutamento. Triagem de CVs, geração de roteiro de entrevista a partir da JD, scoring de respostas. Funciona pra qualquer área profissional, não só tecnologia. Output sempre em HTML interativo com 3 abas (Triagem, Roteiro, Avaliação).

## Quando usar

- Recebeu uma JD e CVs em PDF e precisa triar antes de marcar entrevistas.
- Vai entrevistar um candidato e quer roteiro estruturado direto da JD.
- Já entrevistou e tem transcrição que precisa ser pontuada contra critérios objetivos.
- Quer comparar candidatos finalistas contra a mesma matriz.

Funciona pra entrevistas de qualquer função: engenheiro, vendedor, gerente de marketing, analista financeiro, product manager, designer, customer success, ops, etc.

NÃO usar pra entrevistas comportamentais puras sem componente funcional ou pra panel review (use outras ferramentas mais adequadas pra esses casos).

---

## Passo 1, extrair conteúdo dos PDFs

Use PyMuPDF para ler JD, CVs e transcrições em PDF:

```python
import fitz  # pip install pymupdf --break-system-packages
def extrair_texto(caminho_pdf):
    doc = fitz.open(caminho_pdf)
    return "\n".join(page.get_text() for page in doc)
```

Transcrições também podem chegar como `.txt` ou `.docx`. Adapte conforme.

---

## Passo 2, analisar a JD

Extraia da Job Description, adaptando ao tipo de função:

- **Nome da vaga** (vai pro título do relatório)
- **Core skill obrigatório:** o que a pessoa precisa saber fazer com excelência. Adapta por área:
  - Tecnologia: linguagens, frameworks, bancos, infra
  - Vendas: tipo de ciclo, ICP, ferramentas (CRM, prospecção)
  - Marketing: canais, ferramentas, métricas, criatividade
  - Operações: processos, ferramentas, escala
  - Finanças: modelagem, ferramentas, regulatório
  - Customer Success: gestão de carteira, ferramentas, jornada
  - Produto: discovery, métricas, frameworks
  - Design: ferramentas, sistema, processo
- **Core skill desejável:** plus que diferencia, não obrigatório
- **Nível de senioridade** (júnior / pleno / sênior / staff / lead / head)
- **Competências comportamentais** implícitas (liderança, autonomia, mentoria, criatividade, persistência)
- **Domínio de negócio ou indústria** (fintech, e-commerce, saúde, B2B SaaS, retail, etc)
- **Contexto do time** (tamanho, autonomia, produto, momento)

Esse perfil é usado tanto para avaliar CVs quanto para gerar o roteiro.

---

## Passo 2.5, definir pesos da análise (apenas quando CVs forem fornecidos)

Antes de avaliar qualquer CV, apresente as 4 dimensões ao usuário com explicações claras e peça que distribua **exatamente 100 pontos** entre elas.

### O que cada dimensão avalia

| Dimensão | O que mede |
|---|---|
| **Fit Funcional** | O quanto a capacidade do candidato bate com a JD. Profundidade real em produção (em qualquer área) vale mais do que simples menção no currículo. Pra tech, é stack. Pra vendas, é ciclo. Pra marketing, são canais e métricas. Adapta conforme a função. |
| **Senioridade** | Maturidade na função e autonomia demonstrada pela trajetória. Complexidade dos problemas resolvidos, capacidade de tomada de decisão, escopo gerenciado. Universal. |
| **Impacto** | Resultados concretos e mensuráveis nas experiências anteriores: escala, números, melhoria de KPIs, receita gerada, custo evitado. Universal. |
| **Progressão** | Evolução de carreira ao longo do tempo: crescimento de responsabilidade, promoções, expansão de escopo, curva de aprendizado visível. Universal. |

> **Red Flags** é avaliado separadamente como indicador qualitativo de risco. Não entra na fórmula do score, mas aparece destacado no relatório se houver sinais de alerta.

### Pesos padrão sugeridos

```
Fit Funcional: 35
Senioridade:   25
Impacto:       25
Progressão:    15
─────────────────
Total:        100
```

### Validação

- Os 4 valores devem somar 100. Se não somarem, pedir correção.
- Nenhum valor pode ser 0 (mínimo 5 por dimensão).
- Se o usuário confirmar sem alteração, usar os padrões.

---

## Passo 3, avaliar cada candidato

Para cada CV, produzir objeto:

```json
{
  "nome": "Nome Completo",
  "cargo_atual": "Cargo atual ou mais recente",
  "score": 8.4,
  "dims": {
    "fit_funcional": 9,
    "senioridade": 8,
    "impacto": 8,
    "progressao": 9,
    "red_flags": 8
  },
  "pontos_fortes": ["ponto 1", "ponto 2"],
  "gaps": ["gap 1 em relação à JD", "gap 2"],
  "red_flags": [],
  "recomendacao": "Avançar. Focar na entrevista em: [tópicos-chave]."
}
```

**Fórmula do score:**

```python
score = (
    dims["fit_funcional"] * pesos["fit_funcional"] +
    dims["senioridade"]   * pesos["senioridade"] +
    dims["impacto"]       * pesos["impacto"] +
    dims["progressao"]    * pesos["progressao"]
) / 100
```

**Legenda:** ≥ 7.5 → ✅ Avançar · 6.0 a 7.4 → ⚠️ Avaliar · < 6.0 → ❌ Descartar

---

## Passo 4, gerar Roteiro de Entrevista

O roteiro é gerado especificamente para a vaga. Não use perguntas genéricas, cada pergunta deve mencionar elementos específicos da JD (tecnologias, canais, ferramentas, cenários) relevantes pra função.

### Estrutura padrão

```json
{
  "secoes": [
    {
      "titulo": "Abertura",
      "emoji": "👋",
      "duracao": "5 min",
      "objetivo": "Contextualizar e criar rapport.",
      "perguntas": [
        {
          "texto": "Me conta sobre sua trajetória recente e o que te motivou a se candidatar.",
          "dica": "Observar motivação genuína e clareza na trajetória."
        }
      ]
    },
    {
      "titulo": "Funcional, [core skill da JD]",
      "emoji": "🛠",
      "duracao": "20 min",
      "objetivo": "Validar domínio nas capacidades críticas da vaga.",
      "perguntas": [
        {
          "texto": "[Pergunta específica sobre core skill da JD, adaptada à área. Ex tech: 'me fala da última migração que você liderou de banco de dados'. Ex vendas: 'me conta de uma negociação travada que você destravou'. Ex marketing: 'me explica uma campanha de marca que você liderou e o que aprendeu'.]",
          "dica": "Profundidade do exemplo, decisões tomadas, resultados mensuráveis."
        },
        {
          "texto": "[Pergunta sobre ferramenta/sistema crítico da função]",
          "dica": "Diferenciar quem usa de quem opera."
        },
        {
          "texto": "[Cenário de problema real da função, adaptado à área]",
          "dica": "Processo de raciocínio esperado, não só a resposta."
        }
      ]
    },
    {
      "titulo": "Comportamental (STAR)",
      "emoji": "🧠",
      "duracao": "20 min",
      "objetivo": "Avaliar comportamento em situações reais relevantes.",
      "perguntas": [...]
    },
    {
      "titulo": "Fit de Equipe e Cultura",
      "emoji": "🤝",
      "duracao": "10 min",
      "objetivo": "Verificar alinhamento com o contexto do time.",
      "perguntas": [...]
    },
    {
      "titulo": "Encerramento",
      "emoji": "✅",
      "duracao": "5 min",
      "objetivo": "Abrir espaço pra perguntas e alinhar próximos passos.",
      "perguntas": [
        {
          "texto": "Você tem perguntas sobre a vaga, o time ou como trabalhamos?",
          "dica": "Qualidade das perguntas revela nível de interesse e maturidade."
        }
      ]
    }
  ]
}
```

### Blocos opcionais (configurar no install)

Esta versão do plugin inclui dois blocos opcionais que podem ser ativados via flag `incluir_blocos_opcionais: true`:

**Bloco A: Mentalidade de Dono** (15 min, 3 perguntas fixas):
1. Me conta uma situação em que você entregou algo sem ninguém te cobrar.
2. Quando você termina suas tarefas antes do prazo, o que você faz?
3. Qual foi a última coisa importante que você fez no trabalho que não estava na sua obrigação?

**Bloco B: Valores e Autoconhecimento** (10 min, 2 perguntas fixas):
1. O que mais te incomoda em colegas de trabalho?
2. Se eu ligasse agora pro seu último gestor, o que ele diria que você precisa melhorar?

Esses blocos são opinativos. Se a sua filosofia de entrevista for diferente, deixe `incluir_blocos_opcionais: false` e gere o roteiro só com os blocos personalizáveis pela JD.

### Critérios do scorecard

Gere o scorecard com base nos requisitos críticos da JD. Inclua sempre:

- 2+ critérios funcionais específicos da vaga (ex tech: "Domínio em Go e microsserviços". Ex vendas: "Capacidade de negociação em ciclos longos B2B". Ex marketing: "Gestão de campanhas multicanal com ROI mensurado")
- Resolução de problemas sob pressão
- Comunicação e clareza
- Fit cultural e autonomia
- 1 critério extra relevante para o nível (ex: "Capacidade de mentoria" pra sênior, "Pensamento estratégico" pra liderança)

---

## Passo 5, pontuar transcrição (quando fornecida)

Quando o usuário fornecer uma transcrição, gerar avaliação automática.

### Como pontuar

1. Ler a transcrição completa antes de pontuar qualquer critério.
2. Pra cada critério do scorecard:
   - Buscar trechos que demonstrem (ou ausência) do critério
   - Atribuir nota 1 a 5:
     - **5**: resposta excelente, exemplo concreto, profundidade, impacto claro
     - **4**: boa resposta, com exemplo mas sem profundidade total
     - **3**: razoável, vaga ou sem exemplo concreto
     - **2**: fraca, evasiva, demonstra gap claro
     - **1**: não abordou ou contraindica contratação
   - Extrair citação direta como evidência (máx 2 frases)
   - Escrever observação de 1 linha
3. Definir veredicto:
   - `aprovado`: média ≥ 3.5 e nenhum crítico com nota 1
   - `duvida`: média 2.5 a 3.4 ou crítico com 2
   - `reprovado`: média < 2.5 ou crítico com 1
4. Resumo de 2 a 3 frases com pontos decisivos.

### Estrutura do resultado

```json
{
  "nome": "Nome do Candidato",
  "transcript_source": "nome_do_arquivo.pdf",
  "scores": {
    "Critério 1": {
      "nota": 4,
      "evidencia": "Trecho exato da transcrição.",
      "observacao": "Interpretação em 1 linha."
    }
  },
  "media": 3.8,
  "verdict": "aprovado",
  "resumo": "Domínio funcional sólido. Atenção em comunicação sob pressão."
}
```

---

## Passo 6, montar JSON e salvar

Salvar em dois lugares:

1. `/tmp/dados_processo.json` (uso imediato)
2. `<pasta_processo>/dados_processo.json` (cópia persistente que sobrevive sessão)

```python
import json
from pathlib import Path

dados = {
  "vaga": "Nome da Vaga",
  "area": "Tech | Vendas | Marketing | Ops | Finanças | CS | Produto | Design | Outra",
  "pesos_utilizados": {...},
  "candidatos": [...],
  "roteiro_padrao": {...},
  "scorecard_criterios": [...],
  "avaliacoes_transcript": [...],
  "incluir_blocos_opcionais": False
}

pasta_processo = Path(caminho_jd).parent
with open(pasta_processo / "dados_processo.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
```

---

## Passo 7, gerar relatório HTML

Subprocess pro script `scripts/gerar_relatorio.py` (a ser construído junto com o plugin).

```python
output_html = pasta_processo / f"relatorio_{nome_vaga_slug}.html"

subprocess.run([
    sys.executable,
    f"{skill_dir}/scripts/gerar_relatorio.py",
    "--data",        str(json_persistente),
    "--output",      str(output_html),
], check=True)
```

O relatório HTML tem 3 abas: Triagem, Roteiro Padrão, Avaliação. Visual neutro (não impõe branding, fica universal).

---

## Fluxos de uso

| Usuário fornece | Passos executados |
|---|---|
| JD + CVs | 1, 2, 2.5, 3, 4, 6, 7 |
| JD apenas (quer roteiro) | 1, 2, 4, 6, 7 |
| JD + CVs + transcrição | 1, 2, 2.5, 3, 4, 5, 6, 7 |
| Transcrição + JSON existente | 1, 5, carregar JSON, 6, 7 |

---

## Restrições

- NUNCA usar travessão.
- Output em pt-BR a menos que o usuário pedir outro idioma.
- NUNCA inventar nota sem evidência da transcrição.
- NUNCA expor dados pessoais sensíveis do candidato (CPF, endereço residencial) no relatório final.
- NUNCA fazer julgamento sobre atributos protegidos (idade, gênero, raça, religião, orientação, deficiência, classe social).
- Adaptar perguntas funcionais à área da vaga. Não fazer entrevista de tech pra cargo de marketing nem vice-versa.

## Configuração

No primeiro uso, perguntar ao usuário:
1. Se quer ativar os blocos opcionais (Mentalidade de Dono e Valores).
2. Qual área da vaga (tech / vendas / marketing / ops / finanças / cs / produto / design / outra) pra adaptar o vocabulário das perguntas.

As escolhas são salvas como feedback memory pra futuras execuções não precisarem perguntar de novo.

## Origem

Esta skill foi extraída e generalizada da `tech-interview` original, que era específica pra recrutamento técnico. A versão `hiring-interview` cobre qualquer área profissional adaptando vocabulário e exemplos via input do usuário e leitura da JD.
