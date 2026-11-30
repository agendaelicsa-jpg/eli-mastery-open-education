# Interface local de estudo

Esta interface é uma camada estática opcional do projeto. Ela carrega os materiais estruturados, filtra por nível, mostra atividades e permite revisar cartões.

O arquivo `materials.json` é gerado automaticamente por `python3 scripts/build_app_data.py`. A demonstração atual cobre os níveis Inicial, Básico, Intermediário, Avançado e Desafio. Para incluir um novo material, adicione o JSON em `materiais/estruturados/` e regenere os arquivos derivados.

O progresso é salvo somente no `localStorage` do navegador. Não há login, banco de dados, API ou envio de dados.

## Executar localmente

Na raiz do repositório, execute:

```bash
python3 -m http.server 8000
```

Depois abra:

```text
http://localhost:8000/app/
```

A interface usa caminhos relativos e funciona como uma página estática quando os arquivos do repositório são servidos juntos.
