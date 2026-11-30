# Pipeline de conteúdo estruturado

Além dos materiais em Markdown, o projeto pode usar JSON para representar conteúdos que futuramente serão exibidos em uma planilha, aplicativo ou plataforma web.

## Fluxo

1. Criar um arquivo em `materiais/estruturados/`.
2. Preencher os campos conforme `especificacao/material.schema.json`.
3. Definir um nível e um objetivo observável.
4. Registrar apoios, atividade, verificação, adaptação, fontes e revisão.
5. Executar `python scripts/validate_materials.py`.
6. Revisar o conteúdo e a privacidade por uma pessoa.
7. Publicar somente quando o material estiver pronto para o status escolhido.

O validador atual não substitui uma revisão pedagógica. Ele verifica consistência estrutural e impede que um material seja considerado seguro quando `privacy_checked` não estiver marcado como `true`.

## Evolução planejada

A próxima camada poderá verificar links, gerar índices, exportar cartões de revisão e integrar os mesmos conteúdos a diferentes interfaces. Essas funções só devem ser adicionadas depois que o formato básico for testado com materiais reais.
