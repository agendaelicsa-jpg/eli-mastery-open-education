# Desenvolvimento

O projeto usa ferramentas simples para que qualquer colaborador consiga validar os materiais sem instalar um conjunto grande de dependências.

## Verificar materiais

```bash
python scripts/validate_materials.py
```

## Gerar arquivos derivados

```bash
python scripts/build_catalog.py
python scripts/build_app_data.py
python scripts/export_flashcards.py
```

## Executar testes

```bash
python -m unittest discover -s tests -p 'test_*.py'
```

Os testes usam apenas a biblioteca padrão do Python. Eles verificam se os materiais são aceitos pelo validador, se o catálogo e o índice da interface podem ser gerados e se os cartões podem ser exportados para CSV.

Antes de abrir um pull request, execute os comandos de validação e confira se `CATALOG.md`, `flashcards.csv` e `app/materials.json` foram atualizados quando necessário.
