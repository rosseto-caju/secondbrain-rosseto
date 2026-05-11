#!/usr/bin/env python3
"""
slugify_h2.py

Gera slug-ids estáveis a partir de títulos H2 de notas vivas.

Uso:
    python slugify_h2.py "Título da Seção"
    # → "titulo-da-secao"

Regras:
- Lowercase
- Acentos removidos (NFD + filtragem)
- Espaços viram hífen
- Caracteres especiais removidos
- Máximo 50 caracteres
- Truncamento corta em palavra completa, não no meio
- Múltiplos hífens consecutivos viram um só
- Hífens nas pontas removidos

Parte do plugin secondbrain-rosseto, skill living-note-refactor.
"""

import re
import sys
import unicodedata


def slugify(text: str, max_length: int = 50) -> str:
    """Converte texto em slug estável."""
    if not text:
        return ""

    # Normalizar unicode (decompõe acentos)
    text = unicodedata.normalize("NFD", text)

    # Filtrar diacríticos (categoria Mn)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")

    # Lowercase
    text = text.lower()

    # Manter só alfanumérico, espaço e hífen
    text = re.sub(r"[^a-z0-9\s\-]", "", text)

    # Espaços e hífens múltiplos viram um só hífen
    text = re.sub(r"[\s\-]+", "-", text)

    # Remover hífens nas pontas
    text = text.strip("-")

    # Truncar em palavra completa
    if len(text) > max_length:
        truncated = text[:max_length]
        last_hyphen = truncated.rfind("-")
        if last_hyphen > max_length - 15:
            text = truncated[:last_hyphen]
        else:
            text = truncated

    return text


def main():
    if len(sys.argv) < 2:
        print("Uso: python slugify_h2.py 'Título da Seção'", file=sys.stderr)
        sys.exit(1)

    title = " ".join(sys.argv[1:])
    print(slugify(title))


if __name__ == "__main__":
    main()
