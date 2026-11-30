# Desenvolvimento

O projeto usa ferramentas simples para que qualquer colaborador consiga validar os materiais sem instalar um conjunto grande de dependências.

## Verificar materiais

```bash
python scripts/validate_materials.py
```

## Gerar arquivos derivados

```bash
python scripts/build_catalog.py
python scripts/export_flashcards.py
```

## Executar testes

```bash
python -m unittest discover -s tests -p 'test_*.py'
```

Os testes usam apenas a biblioteca padrão do Python. Eles verificam se os materiais são aceitos pelo validador, se o catálogo pode ser gerado e se os cartões podem ser exportados para CSV.

Antes de abrir um pull request, execute os três comandos e confira se os arquivos derivados foram atualizados quando necessário.
