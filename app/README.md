# Interface local de estudo

Esta interface é uma camada estática opcional do projeto. Ela carrega os materiais estruturados, filtra por nível, mostra atividades e permite revisar cartões.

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
