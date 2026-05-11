---
name: md-converter
description: Converte PDF, DOCX, Google Doc e HTML em markdown limpo antes de qualquer tarefa de leitura, análise ou processamento. Use proativamente sempre que o usuário fizer upload ou referenciar documento que não seja .md e que vai ser lido pela IA. Triggers em "converte para markdown", "transforma em md", "lê esse PDF/DOCX", "processa esse Google Doc", ou sempre que arquivo de origem pesado entra no fluxo e eficiência de tokens importa.
version: 0.1.0
---

# md-converter

Skill que converte arquivos de fontes pesadas (PDF, DOCX, Google Doc, HTML) em markdown limpo e econômico em tokens. Faz parte do princípio "frontmatter primeiro, detalhe pontual via id" do Second Brain: você não quer que a IA leia 200KB de PDF formatado quando 30KB de markdown puro entregam o mesmo conteúdo.

## Quando usar

- Recebeu um PDF longo e vai pedir pra IA resumir ou analisar.
- Vai trabalhar com um DOCX, mas quer que a IA leia versão limpa em markdown.
- Tem um Google Doc colaborativo que precisa virar input de outra skill.
- Recebeu HTML e quer só o conteúdo essencial sem tags.

NÃO usar quando o arquivo é pequeno e cabe no contexto sem otimização (ex: PDF de 1 página). O custo da conversão não compensa.

## Inputs

A skill aceita um dos seguintes:

1. **Caminho de arquivo local** (PDF, DOCX, HTML).
2. **URL de Google Doc** (no formato compartilhável).
3. **Texto colado pelo usuário** (caso já tenha o conteúdo extraído).

## Output

Markdown limpo seguindo as convenções:

- Heading 1 (`#`) só pra título do doc original.
- Heading 2 a 6 (`##`, `###`, ...) pra hierarquia interna preservada.
- Listas em `-`.
- Tabelas em formato GFM (markdown padrão).
- Links em `[texto](url)`.
- Imagens em `![alt](url)` (URL do CDN ou path local).
- Sem HTML residual.
- Sem CSS ou estilos.
- Sem cabeçalho/rodapé de paginação automática (PDFs de relatório).
- Sem índice/sumário gerado automaticamente.

O output é salvo em `<workspace>/_Inbox/<nome_original>.md` por padrão, ou no caminho que o usuário pedir.

## Fluxo de execução

### Para PDF

1. Usar PyMuPDF ou pdfplumber via Python (`pip install pymupdf --break-system-packages` se não tiver).
2. Extrair texto preservando estrutura de heading quando o PDF tiver semântica.
3. Identificar tabelas e converter pra markdown.
4. Remover headers e footers repetitivos (padrão de relatório).

### Para DOCX

1. Usar `python-docx` ou pandoc.
2. Pandoc é preferível porque preserva estrutura semântica:

```bash
pandoc input.docx -o output.md --wrap=none
```

3. Limpar artefatos de exportação (estilos custom, comentários, tracked changes).

### Para Google Doc

1. Se o conector Drive estiver ativo, usar `download_file_content` com format `text/markdown` direto. Cuidado com o limite de tokens.
2. Se passar do limite, usar subagente isolado (ver skill `expand-meeting-generic` pra padrão).

### Para HTML

1. Usar BeautifulSoup ou markdownify:

```bash
pip install markdownify --break-system-packages
```

2. Converter, limpar tags residuais.

## Restrições

- NUNCA usar travessão no markdown gerado.
- NUNCA reescrever conteúdo, só converter formato.
- NUNCA inventar estrutura de heading que não está no original.
- NUNCA acrescentar sumário ou TOC.
- Se a fonte tem PII (CPF, RG, conta), avisar o usuário e perguntar se deve mascarar antes de salvar.

## Como invocar

Comandos típicos:

- "Converte esse PDF pra markdown"
- "md-converter no <caminho.docx>"
- "Pega esse Google Doc e me dá em md"
- "Lê esse PDF" (a skill é acionada proativamente quando aparecer arquivo não-markdown no fluxo)

## Output ao usuário

```
✅ Convertido pra markdown
   Origem: <caminho/URL original>
   Destino: <caminho do md gerado>
   Tamanho original: <X KB>
   Tamanho markdown: <Y KB> (redução de Z%)
   
Próximos passos sugeridos: rodar análise, refatorar pro padrão de nota viva, etc.
```

## Dependências

Pode precisar instalar conforme o tipo de arquivo:

- **PDF:** `pymupdf` ou `pdfplumber`
- **DOCX:** `python-docx` (ou pandoc no sistema)
- **HTML:** `markdownify` ou `beautifulsoup4`
- **Pandoc:** ferramenta de linha de comando, ideal pra DOCX

A skill detecta o que está disponível e usa o melhor caminho.
